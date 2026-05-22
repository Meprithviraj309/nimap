from pydantic import BaseModel


class RoleCreate(BaseModel):
    name: str
    description: str | None = None


class RoleAssign(BaseModel):
    user_id: int
    role_name: str


class UserRoleResponse(BaseModel):
    id: int
    name: str
    description: str | None

    class Config:
        from_attributes = True
