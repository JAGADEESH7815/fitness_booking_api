from app.database import SessionLocal
from app import models

db = SessionLocal()

user = db.query(models.User).filter(models.User.email == "jagadeeshmalla0123@gmail.com").first()

if user:
    print("✅ User found in DB")
    print("ID:", user.id)
    print("Username:", user.username)
    print("Email:", user.email)
    print("Hashed Password:", user.hashed_password)
else:
    print("❌ User not found")
