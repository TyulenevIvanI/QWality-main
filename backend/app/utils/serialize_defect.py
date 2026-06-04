from datetime import datetime

from app.repositories.inspection_repository import InspectionRepository


def serialize_defect_with_product_and_inspection(defect):
    inspection = defect.inspection
    product = inspection.product

    return {
        "defect_id": defect.id,
        "inspection_id": inspection.id,
        "product_id": product.id,

        "label": defect.label,
        "confidence": round(defect.confidence, 2),
        "timestamp": inspection.inspected_at.strftime("%H:%M:%S %d.%m.%Y"),
        "download_image_url": f"{product.image_url}?download",  # ссылка с принудительным скачиванием
        "status": defect.status,
        "deleted_at": defect.deleted_at.isoformat() if defect.deleted_at else defect.deleted_at,
    }
