from app.repositories.camera_repository import CameraRepository
from app.schemas.camera.permanently_delete_camera_in_range import PermanentlyDeleteCameraInRangeDTO
from app.utils.activity_logger import log_activity


class PermanentlyDeleteCameraInRangeUseCase:
    @staticmethod
    def execute(dto: PermanentlyDeleteCameraInRangeDTO):
        camera_ids = CameraRepository.delete_in_range(
            dto.start_date,
            dto.end_date
        )

        log_activity(f"Камеры с {dto.start_date} до {dto.end_date} удалены", details="-")

        return camera_ids
