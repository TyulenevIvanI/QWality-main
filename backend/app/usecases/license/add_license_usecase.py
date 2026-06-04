from app.repositories.license_repository import LicenseRepository
from app.schemas.license.camera_license_dto import CreateLicenseDTO
from app.utils.auth import get_current_client


class CreateLicenseUseCase:
    @staticmethod
    def execute(dto: CreateLicenseDTO):
        client = get_current_client()
        LicenseRepository.create(
            client_id=client.id,
            tariff_id=dto.tariff_id,
            status="active"
        )
