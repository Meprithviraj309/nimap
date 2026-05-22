from pydantic import BaseModel, EmailStr
from typing import List


class RoleResponse(BaseModel):
    id: int
    name: str
    description: str | None

    class Config:
        from_attributes = True


class UserResponse(BaseModel):
    id: int
    email: EmailStr
    is_active: bool
    roles: List[RoleResponse] = []

    class Config:
        from_attributes = True
