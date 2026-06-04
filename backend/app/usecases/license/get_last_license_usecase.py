from app.models import License
from app.repositories.license_repository import LicenseRepository
from app.utils.auth import get_current_client


class GetLastLicenseUseCase:
    @staticmethod
    def execute() -> License:
        client = get_current_client()
        return LicenseRepository.get_latest_by_client(client_id=client.id)
