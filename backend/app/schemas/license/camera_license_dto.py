from pydantic import BaseModel


class CreateLicenseDTO(BaseModel):
    tariff_id: int
