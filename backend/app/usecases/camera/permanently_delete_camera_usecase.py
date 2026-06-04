from app.extensions import db
from app.repositories.camera_repository import CameraRepository
from app.utils.auth import get_current_user
from app.utils.activity_logger import log_activity


class PermanentlyDeleteCameraUseCase:
    @staticmethod
    def execute(camera_id: int):
        camera = CameraRepository.get_by_id(camera_id)
        if not camera:
            raise ValueError("Camera not found")

        if camera.status != "deleted":
            raise ValueError("Camera is not in the trash. Soft delete it first.")

        # Дополнительные проверки прав, если нужны
        current_user = get_current_user()
        if camera.client_id != current_user.client_id or current_user.role not in ["owner", "admin", "moderator"]:
            raise PermissionError("You do not have permission to permanently delete this camera")

        # Благодаря cascade="all, delete-orphan" в моделях, связанные Product, Inspection, Defect удалятся
        db.session.delete(camera)
        db.session.commit()

        log_activity(f"Камера {camera.name} перманентно удалена", details="-")

        return f"Camera {camera_id} and all its related data have been permanently deleted."
