from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.data.database import get_db
from app.data.user_repository import create_user

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/")
def add_user(age: int, height_cm: float, diet_preference: str, db: Session = Depends(get_db)):
    user = create_user(db, age, height_cm, diet_preference)
    return {"id": user.id, "message": "User created"}
