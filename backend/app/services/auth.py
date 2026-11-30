from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.user import User
from app.repositories.users import get_user_by_email
from app.schemas.auth import UserProfile
from app.security.passwords import verify_password


def authenticate(db: Session, email: str, password: str) -> tuple[User, UserProfile]:
    user = get_user_by_email(db, email)
    if not user or not user.is_active or not verify_password(password, user.password_hash):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")
    if len(user.memberships) != 1:
        raise HTTPException(status_code=403, detail="Account has no hospital membership")
    membership = user.memberships[0]
    if membership.role not in {"supervisor", "nurse"}:
        raise HTTPException(status_code=403, detail="Account role is not supported")
    profile = UserProfile(
        id=user.id,
        email=user.email,
        full_name=user.full_name,
        role=membership.role,
        hospital_id=membership.hospital_id,
        hospital_name=membership.hospital.name,
    )
    return user, profile
