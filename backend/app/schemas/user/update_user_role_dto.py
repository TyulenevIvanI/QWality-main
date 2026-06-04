from typing import Literal

from pydantic import BaseModel, constr


class UpdateUserDTO(BaseModel):
    login: str = None
    password: constr(min_length=6) = None
    role: Literal["user", "moderator", "admin"] = None  # Owner тут нет потому что его нельзя назначить запросом
    color_theme: Literal["dark", "light"] = None
    font_size: Literal["large", "medium", "small"] = None
