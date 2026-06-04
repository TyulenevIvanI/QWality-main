from app.repositories.defect_repository import DefectRepository
from app.utils.auth import get_current_client
from app.utils.serialize_defect import serialize_defect_with_product_and_inspection # Используем существующий сериализатор

class GetTrashedDefectsUseCase:
    @staticmethod
    def execute() -> list[dict]:
        client = get_current_client()
        if not client:
            raise ValueError("Client not found for the current user.")

        defects = DefectRepository.get_all_deleted_by_client_id(client_id=client.id)
        
        # Сериализуем дефекты
        # Можно использовать существующий serialize_defect_with_product_and_inspection
        # или создать новый/адаптировать, если для корзины нужен другой формат
        trashed_defects_data = [serialize_defect_with_product_and_inspection(d) for d in defects]
        
        return trashed_defects_data 