from app.repositories.defect_repository import DefectRepository
from app.schemas.defect.permanently_delete_defects_in_range import PermanentlyDeleteDefectsInRangeDTO
from app.utils.activity_logger import log_activity


class PermanentlyDeleteDefectsInRangeUseCase:
    @staticmethod
    def execute(dto: PermanentlyDeleteDefectsInRangeDTO):
        if dto.start_date > dto.end_date:
            raise ValueError("strat_date must be less than end_date")

        ids = DefectRepository.delete_in_range(
            start_date=dto.start_date,
            end_date=dto.end_date
        )

        log_activity(f"Дефекты с {dto.start_date} до {dto.end_date} перманентно удалены", details="-")

        return ids
