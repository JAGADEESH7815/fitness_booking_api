from sqlalchemy.orm import Session
from datetime import datetime
from app import models
import pytz

IST = pytz.timezone("Asia/Kolkata")

# --- Users ---
def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, user, hashed_password=None):
    if not hashed_password:
        hashed_password = user.password
    db_user = models.User(
        name=user.name,
        email=user.email,
        hashed_password=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def create_class(db: Session, class_in):
    db_class = models.FitnessClass(
        name=class_in.name,
        instructor=class_in.instructor,
        dateTime=class_in.dateTime.astimezone(IST),  
        availableSlots=class_in.availableSlots
    )
    db.add(db_class)
    db.commit()
    db.refresh(db_class)
    return db_class

def get_all_classes(db: Session):
    return db.query(models.FitnessClass).all()

def get_class_by_id(db: Session, class_id: int):
    return db.query(models.FitnessClass).filter(models.FitnessClass.id == class_id).first()


def create_booking(db: Session, user_id: int, class_id: int):
    booking = models.Booking(
        user_id=user_id,
        class_id=class_id,
        booked_at=datetime.now(IST)
    )
    db.add(booking)
    db.commit()
    db.refresh(booking)
    return booking

def get_user_bookings(db: Session, user_id: int):
    return db.query(models.Booking).filter(models.Booking.user_id == user_id).all()
