from datetime import datetime

from app.repositories.camera_repository import CameraRepository
from app.utils.activity_logger import log_activity


class DeleteCameraUseCase:
    @staticmethod
    def execute(camera_id: int):
        camera = CameraRepository.get_by_id(camera_id)
        if not camera:
            raise ValueError("Camera not found")

        if camera.status == "deleted":
            raise ValueError("Camera is already in the trash")

        CameraRepository.update(
            camera_id=camera_id,
            status="deleted",
            deleted_at=datetime.utcnow()
        )
        log_activity(f"Камера {camera.name} удалена", details="-")
        return camera
