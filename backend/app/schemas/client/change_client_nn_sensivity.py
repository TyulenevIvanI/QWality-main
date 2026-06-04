from pydantic import BaseModel, EmailStr, constr


class ChangeClientNnSensivity(BaseModel):
    sensivity: float
