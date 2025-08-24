from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import database, crud, schemas, auth

router = APIRouter()

from datetime import datetime
import pytz

IST = pytz.timezone("Asia/Kolkata")
def convert_to_ist(dt: datetime):
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=pytz.utc)
    return dt.astimezone(IST)

@router.post("/bookings/", response_model=schemas.BookingOut)
def book_class(booking_in: schemas.BookingCreate, db: Session = Depends(database.get_db),
               current_user=Depends(auth.get_current_user)):

    fitness_class = crud.get_class_by_id(db, booking_in.class_id)
    if not fitness_class:
        raise HTTPException(status_code=404, detail="Class not found")
    if fitness_class.availableSlots <= 0:
        raise HTTPException(status_code=400, detail="No available slots")

    booking = crud.create_booking(db, user_id=current_user.id, class_id=booking_in.class_id)
    fitness_class.availableSlots -= 1
    db.commit()
    db.refresh(booking)
    booking.booked_at = convert_to_ist(booking.booked_at)
    return booking

@router.get("/bookings/", response_model=list[schemas.BookingOut])
def get_bookings(db: Session = Depends(database.get_db),
                 current_user=Depends(auth.get_current_user)):
    bookings = crud.get_user_bookings(db, current_user.id)
    for b in bookings:
        b.booked_at = convert_to_ist(b.booked_at)
    return bookings
