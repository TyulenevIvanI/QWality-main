from app.extensions import cache
from app.repositories.client_repository import ClientRepository
from app.schemas.client.delete_client_confirm_dto import DeleteClientConfirmDTO
from app.utils.auth import get_current_client


class DeleteClientConfirmUseCase:
    @staticmethod
    def execute(dto: DeleteClientConfirmDTO):
        client = get_current_client()
        if not client:
            raise Exception("Client not found")

        if not client.email:
            raise Exception("Email isn't correct")

        expected_code = cache.get(f"delete_code:{client.email}")

        if int(expected_code) != int(dto.code):
            raise ValueError("Неверный код")

        ClientRepository.drop_by_client(client_id=client.id)
