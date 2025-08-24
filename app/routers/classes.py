from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import database, crud, schemas, auth

router = APIRouter()


@router.post("/classes/", response_model=schemas.ClassOut)
def create_class(class_in: schemas.ClassCreate, db: Session = Depends(database.get_db),
                 current_user=Depends(auth.get_current_user)):
    return crud.create_class(db, class_in)


@router.get("/classes/", response_model=list[schemas.ClassOut])
def get_classes(db: Session = Depends(database.get_db)):
    return crud.get_all_classes(db)
