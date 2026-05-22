from sqlalchemy.orm import Session
from app.models.role import Role
from app.models.user import User
from app.schemas.role import RoleCreate
from app.utils.permissions import ROLE_PERMISSIONS, get_permissions_for_roles


def create_role(db: Session, payload: RoleCreate) -> Role:
    existing = db.query(Role).filter(Role.name == payload.name).first()
    if existing:
        raise ValueError("Role already exists")
    role = Role(name=payload.name, description=payload.description)
    db.add(role)
    db.commit()
    db.refresh(role)
    return role


def assign_role(db: Session, user_id: int, role_name: str) -> User:
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise ValueError("User not found")
    role = db.query(Role).filter(Role.name == role_name).first()
    if not role:
        raise ValueError("Role not found")
    if role not in user.roles:
        user.roles.append(role)
    db.commit()
    db.refresh(user)
    return user


def get_user_roles(db: Session, user_id: int) -> list[Role]:
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise ValueError("User not found")
    return user.roles


def get_user_permissions(db: Session, user_id: int) -> list[str]:
    role_names = [role.name for role in get_user_roles(db, user_id)]
    return get_permissions_for_roles(role_names)


def get_default_roles() -> list[str]:
    return list(ROLE_PERMISSIONS.keys())
