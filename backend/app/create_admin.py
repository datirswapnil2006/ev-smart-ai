"""Create or promote an Administrator account in the configured SQL database."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND_DIR))

from app.database import SessionLocal
from app.db_init import init_database
from app.models import User
from app.utils.security import hash_password


def create_admin(email: str, password: str, full_name: str = "EV Support Admin") -> None:
    init_database()
    db = SessionLocal()
    try:
        user = db.query(User).filter(User.email == email.lower().strip()).first()
        if user:
            user.role = "admin"
            user.password_hash = hash_password(password)
            user.is_active = True
            db.commit()
            print(f"Updated existing user '{user.email}' to role='admin'.")
        else:
            user = User(
                full_name=full_name.strip(),
                email=email.lower().strip(),
                password_hash=hash_password(password),
                role="admin",
                preferred_language="English",
            )
            db.add(user)
            db.commit()
            print(f"Created admin account '{user.email}'.")
    finally:
        db.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Create an EV Smart AI admin account.")
    parser.add_argument("--email", required=True, help="Admin email address")
    parser.add_argument("--password", required=True, help="Admin password (min 6 chars)")
    parser.add_argument("--name", default="EV Support Admin", help="Admin full name")
    args = parser.parse_args()
    create_admin(args.email, args.password, args.name)
