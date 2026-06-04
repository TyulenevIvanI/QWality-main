from datetime import datetime

from flask import jsonify

from app.repositories.defect_repository import DefectRepository
from app.utils.auth import get_current_user
from app.utils.activity_logger import log_activity


class SoftDeleteDefectUseCase:
    @staticmethod
    def execute(defect_id: int):
        defect = DefectRepository.get_by_id(defect_id)
        if not defect:
            raise ValueError("Defect not found")

        if defect.status == "deleted":
            raise ValueError("Defect is already in the trash")

        current_user = get_current_user()
        inspection = defect.inspection
        product = inspection.product
        if product.camera.client_id != current_user.client_id:
            raise PermissionError("You do not have permission to delete this defect")

        DefectRepository.update(
            defect_id=defect_id,
            status="deleted",
            deleted_at=datetime.utcnow()
        )

        log_activity(f"Дефект {defect_id} удален в корзину", details="-")

        return jsonify({
            "message": f"Defect {defect_id} has been moved to trash.",
            "deleted_at": defect.deleted_at.isoformat()
        })
