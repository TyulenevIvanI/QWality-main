from app.repositories.camera_repository import CameraRepository
from app.utils.auth import get_current_client
from app.utils.activity_logger import log_activity


class PermanentlyDeleteAllCamerasInTrashUseCase:
    @staticmethod
    def execute():
        client = get_current_client()

        if not client:
            raise ValueError("User isn't logged")

        cameras = CameraRepository.get_all_deleted_by_client_id(client_id=client.id)

        for camera in cameras:
            CameraRepository.delete(camera_id=camera.id)

        log_activity(f"Все камеры в корзине удалены", details="-")
