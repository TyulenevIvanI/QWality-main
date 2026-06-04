from app.repositories.camera_repository import CameraRepository
from app.utils.auth import get_current_client  # Для получения ID текущего клиента


class GetTrashedCamerasUseCase:
    @staticmethod
    def execute() -> list[dict]:
        client = get_current_client()
        if not client:
            raise ValueError("Client not found for the current user.")

        cameras = CameraRepository.get_all_deleted_by_client_id(client_id=client.id)

        trashed_cameras_data = []
        for cam in cameras:
            trashed_cameras_data.append({
                "id": cam.id,
                "name": cam.name,
                "camera_url": cam.camera_url,
                "status": cam.status,
                "created_at": cam.created_at.isoformat() if cam.created_at else None,
                "deleted_at": cam.deleted_at.isoformat() if cam.deleted_at else None
            })
        return trashed_cameras_data
