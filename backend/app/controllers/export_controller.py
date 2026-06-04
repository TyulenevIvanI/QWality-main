from flask import Blueprint, request, send_file, jsonify
from flask_jwt_extended import jwt_required
from pydantic import ValidationError

from app.schemas.export_schemas import ExportRequestDTO, LogExportRequestDTO, DeleteLogsRequestDTO
from app.usecases.export_usecases import ExportUseCases
from app.utils.role_required import role_required
from app.utils.auth import get_current_user

export_bp = Blueprint('export_bp', __name__, url_prefix='/export')
export_usecases = ExportUseCases()


@export_bp.route('/report', methods=['POST'])
@jwt_required()
@role_required('owner', 'admin')
def export_report_controller():
    try:
        json_data = request.get_json()
        if not json_data:
            return jsonify({"error": "Request body must be JSON"}), 400

        dto = ExportRequestDTO(**json_data)
    except ValidationError as e:
        return jsonify({"error": "Invalid input data", "details": e.errors()}), 400
    except Exception as e:
        return jsonify({"error": f"Error parsing request: {str(e)}"}), 400

    try:
        file_data = export_usecases.export_report(
            dto.start_date,
            dto.end_date,
            dto.format.lower()
        )

        filename = f"report_{dto.start_date.strftime('%Y%m%d')}_{dto.end_date.strftime('%Y%m%d')}.{dto.format.lower()}"
        mimetype = 'application/pdf' if dto.format.lower() == 'pdf' else 'text/csv'

        return send_file(
            file_data,
            mimetype=mimetype,
            as_attachment=True,
            download_name=filename
        )
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": f"Failed to generate report: {str(e)}"}), 500


@export_bp.route('/logs', methods=['POST'])
@jwt_required()
@role_required('owner', 'admin')
def export_logs_controller():
    try:
        json_data = request.get_json()
        if not json_data:
            return jsonify({"error": "Request body must be JSON"}), 400

        dto = LogExportRequestDTO(**json_data)
    except ValidationError as e:
        return jsonify({"error": "Invalid input data", "details": e.errors()}), 400
    except Exception as e:
        return jsonify({"error": f"Error parsing request: {str(e)}"}), 400

    try:
        file_data = export_usecases.export_log(
            dto.start_date,
            dto.end_date,
            dto.format.lower()
        )

        filename = f"activity_logs_{dto.start_date.strftime('%Y%m%d')}_{dto.end_date.strftime('%Y%m%d')}.{dto.format.lower()}"
        mimetype = 'application/pdf' if dto.format.lower() == 'pdf' else 'text/csv'

        return send_file(
            file_data,
            mimetype=mimetype,
            as_attachment=True,
            download_name=filename
        )
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": f"Failed to generate logs: {str(e)}"}), 500


@export_bp.route('/logs', methods=['DELETE'])
@jwt_required()
@role_required('owner', 'admin')
def delete_logs():
    try:
        json_data = request.get_json()
        if not json_data:
            return jsonify({"error": "Request body must be JSON"}), 400

        dto = DeleteLogsRequestDTO(**json_data)
        user = get_current_user()

        # Удаляем логи
        deleted_count = export_usecases.delete_logs(
            user.client_id,
            dto.start_date,
            dto.end_date
        )

        return jsonify({
            "message": f"Successfully  deleted {deleted_count} logs",
            "deleted_count": deleted_count
        }), 200

    except ValidationError as e:
        return jsonify({"error": "Invalid input data", "details": e.errors()}), 400
    except Exception as e:
        return jsonify({"error": f"Failed to delete logs: {str(e)}"}), 500