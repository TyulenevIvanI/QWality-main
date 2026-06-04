from datetime import datetime

from app.repositories.camera_repository import CameraRepository
from app.utils.auth import get_current_user
from app.utils.activity_logger import log_activity


class RestoreCameraUseCase:
    @staticmethod
    def execute(camera_id: int):
        camera = CameraRepository.get_by_id(camera_id)
        if not camera:
            raise ValueError("Camera not found")

        if camera.status != "deleted":
            raise ValueError("Camera is not in the trash.")

        current_user = get_current_user()
        if camera.client_id != current_user.client_id or current_user.role not in ["owner", "admin", "moderator"]:
            raise PermissionError("You do not have permission to restore this camera")

        CameraRepository.update(
            camera_id=camera_id,
            status="active",
            deleted_at=None
        )

        log_activity(f"Камера {camera.name} восстановлена", details="-")

        return f"Camera {camera_id} has been restored."
