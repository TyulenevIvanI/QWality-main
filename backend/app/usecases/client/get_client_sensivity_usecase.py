from app.repositories.client_repository import ClientRepository
from app.schemas.client.change_client_nn_sensivity import ChangeClientNnSensivity
from app.utils.auth import get_current_client


class GetClientNnSensivityUseCase:
    @staticmethod
    def execute():
        client = get_current_client()
        if not client:
            raise Exception("You aren't authorized")

        if client.conf_threshold > 1 or client.conf_threshold < 0:
            raise ValueError("Sensivity must be between 0 and 1")

        return client.conf_threshold
