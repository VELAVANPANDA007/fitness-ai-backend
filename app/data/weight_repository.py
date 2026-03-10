from sqlalchemy.orm import Session
from app.data.models import WeightLog


def log_weight(db: Session, user_id: int, weight_kg: float):
    entry = WeightLog(
        user_id=user_id,
        weight_kg=weight_kg
    )

    db.add(entry)
    db.commit()
    db.refresh(entry)

    return entry


def get_weight_history(db: Session, user_id: int):
    return db.query(WeightLog).filter(
        WeightLog.user_id == user_id
    ).order_by(WeightLog.created_at.asc()).all()
