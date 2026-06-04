from app.repositories.defect_repository import DefectRepository
from app.utils.auth import get_current_client
from app.utils.activity_logger import log_activity


class PermanentlyDeleteAllDefectsInTrashUseCase:
    @staticmethod
    def execute():
        client = get_current_client()

        if not client:
            raise ValueError("User isn't logged")

        defects = DefectRepository.get_all_deleted_by_client_id(client_id=client.id)

        for defect in defects:
            DefectRepository.delete(defect_id=defect.id)

        log_activity(f"Все дефекты в корзине удалены", details="-")
