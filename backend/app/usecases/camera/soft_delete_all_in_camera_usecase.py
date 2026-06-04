from app.repositories.defect_repository import DefectRepository
from app.usecases.defect.soft_delete_defect_usecase import SoftDeleteDefectUseCase
from app.utils.activity_logger import log_activity


class SoftDeleteAllInCameraUseCase:
    @staticmethod
    def execute(camera_id: int):
        defects = DefectRepository.get_all_undeleted_by_camera(camera_id=camera_id)

        ids = []
        for defect in defects:
            ids.append(defect.id)
            SoftDeleteDefectUseCase.execute(defect.id)

        log_activity(f"Все дефекты с камеры ID {camera_id} были удалены в корзину", details="-")

        return ids
