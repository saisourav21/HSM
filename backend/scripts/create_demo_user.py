"""Create one fictional hospital and a supervisor/nurse login for local demos."""
import argparse

from sqlalchemy import select

from app.core.database import SessionLocal
from app.models import Hospital, HospitalMembership, User
from app.security.passwords import hash_password


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--email", required=True)
    parser.add_argument("--name", required=True)
    parser.add_argument("--password", required=True)
    parser.add_argument("--role", required=True, choices=("supervisor", "nurse"))
    parser.add_argument("--hospital", default="Demo District Hospital")
    args = parser.parse_args()

    with SessionLocal.begin() as db:
        if db.scalar(select(User).where(User.email == args.email.lower())):
            parser.error("A user with this email already exists")
        hospital = db.scalar(select(Hospital).where(Hospital.name == args.hospital))
        if hospital is None:
            hospital = Hospital(name=args.hospital)
            db.add(hospital)
            db.flush()
        user = User(email=args.email.lower(), full_name=args.name, password_hash=hash_password(args.password))
        db.add(user)
        db.flush()
        db.add(HospitalMembership(user_id=user.id, hospital_id=hospital.id, role=args.role))
    print(f"Created {args.role} account {args.email} at {args.hospital}.")


if __name__ == "__main__":
    main()
