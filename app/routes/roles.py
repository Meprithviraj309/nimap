from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.role import RoleCreate, UserRoleResponse
from app.services.role_service import create_role
from app.utils.dependencies import require_roles

router = APIRouter()

@router.post("/create", response_model=UserRoleResponse)
def create_role_endpoint(
    payload: RoleCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin")),
):
    try:
        role = create_role(db, payload)
        return role
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc))
