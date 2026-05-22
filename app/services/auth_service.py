from datetime import timedelta, datetime
from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.auth import UserRegister
from app.utils.security import hash_password, verify_password, create_access_token


def register_user(db: Session, user_data: UserRegister) -> User:
    existing = db.query(User).filter(User.email == user_data.email).first()
    if existing:
        raise ValueError("Email already registered")

    user = User(
        email=user_data.email,
        hashed_password=hash_password(user_data.password),
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def authenticate_user(db: Session, email: str, password: str) -> User | None:
    user = db.query(User).filter(User.email == email).first()
    if not user or not verify_password(password, user.hashed_password):
        return None
    return user


def create_token(user_id: int) -> dict:
    expire_time = datetime.utcnow() + timedelta(minutes=60 * 24)
    token = create_access_token(subject=user_id, expires_delta=expire_time - datetime.utcnow())
    return {
        "access_token": token,
        "token_type": "bearer",
        "expires_at": expire_time,
    }
