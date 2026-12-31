from app.database.connection import SessionLocal
from app.models.user import User
from pwdlib import PasswordHash
from sqlalchemy import select

password_hasher = PasswordHash.recommended()

def create_or_update_user(db, email, password):
    user = db.execute(
        select(User).where(User.email == email)
    ).scalar_one_or_none()

    hashed_password = password_hasher.hash(password)

    if user:
        user.hashed_password = hashed_password
        user.is_active = True
        print(f"Updated user: {email}")
    else:
        user = User(
            email=email,
            hashed_password=hashed_password,
            is_active=True
        )
        db.add(user)
        print(f"Created user: {email}")


db = SessionLocal()

try:
    create_or_update_user(db, "analyst_a@finpilot.com", "AnalystA@123")
    create_or_update_user(db, "analyst_b@finpilot.com", "AnalystB@123")

    db.commit()
except Exception:
    db.rollback()
    raise
finally:
    db.close()