from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.data.database import get_db
from app.data.weight_repository import log_weight, get_weight_history

router = APIRouter(prefix="/weight", tags=["Weight"])


@router.post("/log")
def add_weight(user_id: int, weight_kg: float, db: Session = Depends(get_db)):
    entry = log_weight(db, user_id, weight_kg)
    return {"message": "Weight logged", "id": entry.id}


@router.get("/history")
def weight_history(user_id: int, db: Session = Depends(get_db)):
    history = get_weight_history(db, user_id)

    return [
        {"date": h.created_at, "weight": h.weight_kg}
        for h in history
    ]
