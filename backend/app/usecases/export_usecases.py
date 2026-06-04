import csv
from datetime import datetime
from io import BytesIO, StringIO
from fpdf import FPDF, FPDFException
from app.extensions import db
from app.models.activity_log import ActivityLog
from app.models.user import User
from app.utils.auth import get_current_user


class ExportUseCases:

    def _configure_pdf(self, pdf):
        pdf.add_page()
        try:
            # Добавляем шрифт с поддержкой кириллицы
            pdf.add_font('DejaVu', '', 'DejaVuSans.ttf', uni=True)
            pdf.set_font('DejaVu', '', 10)  # Уменьшаем размер шрифта для лучшего переноса
        except (FPDFException, RuntimeError):
            pdf.set_font('Arial', '', 10)  # Fallback с уменьшенным размером
        return pdf

    def _format_timestamp(self, timestamp):
        """Форматируем timestamp без микросекунд"""
        return timestamp.strftime('%Y-%m-%d %H:%M:%S')

    def _write_pdf_content(self, pdf, logs, include_details=False):
        """Запись содержимого в PDF с автоматическим переносом строк"""
        for log in logs:
            # Форматируем timestamp
            timestamp_str = self._format_timestamp(log.timestamp)

            # Формируем базовую строку
            base_line = f"[{timestamp_str}][{log.user_login}] {log.action}"

            # Добавляем детали если нужно
            full_line = base_line
            if include_details and log.details:
                full_line += f" | Детали: {log.details}"

            # Используем multi_cell для автоматического переноса
            pdf.multi_cell(0, 6, txt=full_line)  # 6 - высота строки

            # Добавляем небольшой отступ между записями
            pdf.ln(2)
        return pdf

    def _generate_csv(self, logs):
        """Генерация CSV с форматированием timestamp"""
        csv_output = StringIO()
        csv_output.write('\ufeff')  # BOM для UTF-8
        writer = csv.writer(csv_output, delimiter=',', quotechar='"', quoting=csv.QUOTE_MINIMAL)

        writer.writerow(['Логин', 'Действие', 'Время', 'Детали'])

        for log in logs:
            # Форматируем timestamp для CSV
            timestamp_str = self._format_timestamp(log.timestamp)
            writer.writerow([log.user_login, log.action, timestamp_str, log.details])

        return BytesIO(csv_output.getvalue().encode('utf-8'))

    def export_log(self, start_date: datetime, end_date: datetime, type: str):
        user = get_current_user()
        client_id = user.client_id

        user_ids = db.session.query(User.id).filter(User.client_id == client_id).all()
        user_ids = [uid[0] for uid in user_ids]

        logs = db.session.query(
            ActivityLog.user_login,
            ActivityLog.action,
            ActivityLog.timestamp,
            ActivityLog.details
        ).filter(
            ActivityLog.user_id.in_(user_ids),
            ActivityLog.timestamp >= start_date,
            ActivityLog.timestamp <= end_date
        ).order_by(
            ActivityLog.timestamp.desc()
        ).all()

        if type == 'pdf':
            pdf = FPDF()
            pdf = self._configure_pdf(pdf)
            pdf = self._write_pdf_content(pdf, logs)

            pdf_output = BytesIO()
            pdf.output(pdf_output)
            pdf_output.seek(0)
            return pdf_output

        elif type == 'csv':
            return self._generate_csv(logs)

        else:
            raise ValueError("Неподдерживаемый формат экспорта. Используйте 'pdf' или 'csv'.")

    def export_report(self, start_date: datetime, end_date: datetime, type: str):
        user = get_current_user()
        client_id = user.client_id

        user_ids = db.session.query(User.id).filter(User.client_id == client_id).all()
        user_ids = [uid[0] for uid in user_ids]

        logs = db.session.query(
            ActivityLog.user_login,
            ActivityLog.action,
            ActivityLog.timestamp,
            ActivityLog.details
        ).filter(
            ActivityLog.user_id.in_(user_ids),
            ActivityLog.timestamp >= start_date,
            ActivityLog.timestamp <= end_date,
            ActivityLog.details != "-"
        ).order_by(
            ActivityLog.timestamp.desc()
        ).all()

        if type == 'pdf':
            pdf = FPDF()
            pdf = self._configure_pdf(pdf)
            pdf = self._write_pdf_content(pdf, logs, include_details=True)

            pdf_output = BytesIO()
            pdf.output(pdf_output)
            pdf_output.seek(0)
            return pdf_output

        elif type == 'csv':
            return self._generate_csv(logs)

        else:
            raise ValueError("Неподдерживаемый формат экспорта. Используйте 'pdf' или 'csv'.")

    def delete_logs(self, client_id: str, start_date: datetime, end_date: datetime) -> int:
        user_ids = db.session.query(User.id) \
            .filter(User.client_id == client_id) \
            .all()
        user_ids = [uid[0] for uid in user_ids]

        if not user_ids:
            return 0

        delete_query = db.session.query(ActivityLog) \
            .filter(
            ActivityLog.user_id.in_(user_ids),
            ActivityLog.timestamp >= start_date,
            ActivityLog.timestamp <= end_date
        ) \
            .delete(synchronize_session=False)

        db.session.commit()

        return delete_query
