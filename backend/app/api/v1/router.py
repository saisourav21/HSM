import logging
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_current_identity
from app.core.database import get_db
from app.repositories.users import get_user_by_id
from app.schemas.auth import AuthResponse, LoginRequest, RefreshRequest, TokenPair, UserProfile
from app.schemas.common import SuccessEnvelope
from app.security.tokens import decode_token, issue_token_pair
from app.services.auth import authenticate

logger = logging.getLogger(__name__)
router = APIRouter()


def profile_for(user, membership) -> UserProfile:
    return UserProfile(
        id=user.id,
        email=user.email,
        full_name=user.full_name,
        role=membership.role,
        hospital_id=membership.hospital_id,
        hospital_name=membership.hospital.name,
    )


@router.post("/auth/login", response_model=SuccessEnvelope[AuthResponse], summary="Log in")
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    user, profile = authenticate(db, payload.email, payload.password)
    return {"data": {"user": profile, "tokens": issue_token_pair(user.id)}}


@router.post("/auth/refresh", response_model=SuccessEnvelope[TokenPair], summary="Refresh tokens")
def refresh(payload: RefreshRequest, db: Session = Depends(get_db)):
    try:
        user_id = decode_token(payload.refresh_token, "refresh")
    except ValueError as exc:
        raise HTTPException(status_code=401, detail="Invalid or expired refresh token") from exc
    user = get_user_by_id(db, user_id)
    if not user or not user.is_active or len(user.memberships) != 1:
        raise HTTPException(status_code=401, detail="Account is unavailable")
    return {"data": issue_token_pair(UUID(str(user.id)))}


@router.get("/auth/me", response_model=SuccessEnvelope[UserProfile], summary="Get current user")
def me(identity=Depends(get_current_identity)):
    user, membership = identity
    return {"data": profile_for(user, membership)}
