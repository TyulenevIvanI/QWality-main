from app.extensions import cache
from app.repositories.client_repository import ClientRepository
from app.repositories.user_repository import UserRepository
from app.schemas.client.confirm_client_update_dto import PatchClientConfirmDTO
from app.utils.auth import get_current_client, get_current_user


class PatchClientConfirmUseCase:
    @staticmethod
    def execute(dto: PatchClientConfirmDTO):
        user = get_current_user()
        if not user:
            raise Exception("Bad authorization")

        if not user.role == "owner":
            raise PermissionError("You don't have a permission to edit owner data")

        client = get_current_client()
        if not client:
            raise Exception("Client not found")

        if not client.email:
            raise Exception("Email isn't correct")

        expected_code = cache.get(f"patch_code:{client.email}")

        if int(expected_code) != int(dto.code):
            raise ValueError("Неверный код")

        if dto.email:
            ClientRepository.update_email(client_id=client.id, new_email=dto.email)
            UserRepository.update_login(
                user_id=user.id,
                login=dto.email
            )

        if dto.tin:
            ClientRepository.update_tin(client_id=client.id, new_tin=dto.tin)
