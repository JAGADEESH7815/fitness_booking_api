from pydantic import BaseModel, EmailStr
from datetime import datetime


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    name: str
    email: EmailStr

    class Config:
        orm_mode = True


class ClassCreate(BaseModel):
    name: str
    instructor: str
    dateTime: datetime
    availableSlots: int

class ClassOut(BaseModel):
    id: int
    name: str
    instructor: str
    dateTime: datetime
    availableSlots: int

    class Config:
        orm_mode = True


class BookingCreate(BaseModel):
    class_id: int

class BookingOut(BaseModel):
    id: int
    user_id: int
    class_id: int
    booked_at: datetime

    class Config:
        orm_mode = True
