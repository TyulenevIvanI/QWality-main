from app.repositories.client_repository import ClientRepository
from app.schemas.client.change_client_nn_sensivity import ChangeClientNnSensivity
from app.utils.auth import get_current_client
from app.utils.activity_logger import log_activity


class ChangeClientNnSensivityUseCase:
    @staticmethod
    def execute(dto: ChangeClientNnSensivity):
        if dto.sensivity > 1 or dto.sensivity < 0:
            raise ValueError("Sensivity must be between 0 and 1")

        client = get_current_client()
        if not client:
            raise Exception("You aren't authorized")

        ClientRepository.update_conf_threshold(
            client_id=client.id,
            new_threshold=dto.sensivity
        )

        log_activity(f"Точность нейросети изменена на {dto.sensivity}", details="-")
