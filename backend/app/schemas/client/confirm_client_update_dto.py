from pydantic import BaseModel, constr, EmailStr


class PatchClientConfirmDTO(BaseModel):
    email: EmailStr = None
    tin: str = None
    code: constr(min_length=6, max_length=6)
