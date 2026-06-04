from app.repositories.camera_repository import CameraRepository
from app.schemas.camera.camera_update_dto import CameraUpdateDTO
from app.utils.activity_logger import log_activity


class UpdateCameraUseCase:
    @staticmethod
    def execute(camera_id: int, dto: CameraUpdateDTO):
        data = dto.model_dump(exclude_unset=True)
        response = CameraRepository.update(
            camera_id=camera_id,
            **data
        )
        log_activity(f"Камера {dto.name} обновлена", details="-")
        return response
