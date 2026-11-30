from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.models.membership import HospitalMembership
from app.models.user import User


def get_user_by_email(db: Session, email: str) -> User | None:
    normalized_email = email.strip().lower()
    if normalized_email == "admin":
        normalized_email = "admin@local.test"
    return db.scalar(
        select(User)
        .where(User.email == normalized_email)
        .options(joinedload(User.memberships).joinedload(HospitalMembership.hospital))
    )


def get_user_by_id(db: Session, user_id) -> User | None:
    return db.scalar(
        select(User)
        .where(User.id == user_id)
        .options(joinedload(User.memberships).joinedload(HospitalMembership.hospital))
    )
