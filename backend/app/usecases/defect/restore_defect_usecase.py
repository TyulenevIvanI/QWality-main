from app.repositories.defect_repository import DefectRepository
from app.utils.auth import get_current_user
from app.utils.activity_logger import log_activity


class RestoreDefectUseCase:
    @staticmethod
    def execute(defect_id: int):
        defect = DefectRepository.get_by_id(defect_id)
        if not defect:
            raise ValueError("Defect not found")

        if defect.status != "deleted":
            raise ValueError("Defect is not in the trash.")

        # Дополнительные проверки прав, если нужны
        current_user = get_current_user()
        inspection = defect.inspection
        product = inspection.product
        if product.camera.client_id != current_user.client_id or current_user.role not in ["owner", "admin",
                                                                                           "moderator"]:
            raise PermissionError("You do not have permission to restore this defect")

        DefectRepository.update(
            defect_id=defect_id,
            status="active",
            deleted_at=None
        )

        log_activity(f"Дефект {defect_id} восстановлен", details="-")

        return f"Defect {defect_id} has been restored."
