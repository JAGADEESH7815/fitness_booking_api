from sqlalchemy.orm import Session
from app import models, schemas, crud
from app.database import SessionLocal, engine, Base
from app.utils import get_password_hash
from datetime import datetime, timedelta

def seed():
    Base.metadata.create_all(bind=engine)
    db: Session = SessionLocal()

    # ✅ Seed test user
    email = "jagadeeshmalla0123@gmail.com"
    if crud.get_user_by_email(db, email):
        print("ℹ️ Test user already exists")
        user = crud.get_user_by_email(db, email)
    else:
        user = models.User(
            username="jagadeesh",
            email=email,
            hashed_password=get_password_hash("jagadeesh"),
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        print("✅ Test user created")

    # ✅ Seed fitness class
    if not db.query(models.FitnessClass).first():
        fitness_class = models.FitnessClass(
            title="Morning Yoga",
            description="A refreshing yoga class to start your day",
            start_time=datetime.utcnow() + timedelta(hours=1),
            end_time=datetime.utcnow() + timedelta(hours=2),
            capacity=10,
        )
        db.add(fitness_class)
        db.commit()
        db.refresh(fitness_class)
        print("✅ Test fitness class created")
    else:
        fitness_class = db.query(models.FitnessClass).first()
        print("ℹ️ Fitness class already exists")

    # ✅ Seed booking
    if not db.query(models.Booking).filter_by(user_id=user.id, class_id=fitness_class.id).first():
        booking = models.Booking(user_id=user.id, class_id=fitness_class.id)
        db.add(booking)
        db.commit()
        print("✅ Test booking created")
    else:
        print("ℹ️ Test booking already exists")

    db.close()


if __name__ == "__main__":
    seed()
