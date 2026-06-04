from app.extensions import db
from app.models.activity_log import ActivityLog
from app.utils.auth import get_current_user


def log_activity(action: str, details: str):
    user = get_current_user()
    # Логируем только для moderator+ и если пользователь определен
    if user and user.role in ("moderator", "admin", "owner"):
        log_entry = ActivityLog(
            user_id=user.id,
            user_login=user.login,
            action=action,
            details=details
        )

        # if target_entity_type:
        #     log_entry.target_entity = target_entity_type
        #     # Пытаемся извлечь ID сущности из аргументов пути
        #     target_id = kwargs.get('id') or kwargs.get(f'{target_entity_type}_id')
        #     if target_id:
        #         log_entry.target_entity_id = target_id

        # Пример добавления деталей (можно расширить)
        # if request.args:
        #    log_entry.details = str(request.args)
        # elif request.data:
        #    try:
        #        log_entry.details = request.get_data(as_text=True)
        #    except: # noqa E722
        #        log_entry.details = "Could not parse request data as text"

        db.session.add(log_entry)
        db.session.commit()
