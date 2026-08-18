from pydantic import BaseModel, EmailStr, ConfigDict

from .role import RoleResponse


class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    role: RoleResponse

    model_config = ConfigDict(from_attributes=True)
