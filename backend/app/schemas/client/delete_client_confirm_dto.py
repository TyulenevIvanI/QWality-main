from pydantic import BaseModel


class DeleteClientConfirmDTO(BaseModel):
    code: int
