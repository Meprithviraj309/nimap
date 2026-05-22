from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.role import RoleAssign, UserRoleResponse
from app.schemas.user import UserResponse
from app.services.role_service import assign_role, get_user_roles, get_user_permissions
from app.utils.dependencies import require_roles

router = APIRouter()

@router.post("/assign-role", response_model=UserResponse)
def assign_role_endpoint(
    payload: RoleAssign,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin")),
):
    try:
        user = assign_role(db, payload.user_id, payload.role_name)
        return user
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc))

@router.get("/{user_id}/roles", response_model=list[UserRoleResponse])
def list_user_roles(
    user_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin")),
):
    return get_user_roles(db, user_id)

@router.get("/{user_id}/permissions", response_model=list[str])
def list_user_permissions(
    user_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin")),
):
    return get_user_permissions(db, user_id)
