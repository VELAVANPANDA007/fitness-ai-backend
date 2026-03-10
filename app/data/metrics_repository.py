from sqlalchemy.orm import Session
from app.data.models import UserMetrics

def save_metrics(db: Session, user_id: int, bmi: float, bmr: float, tdee: float):
    metrics = UserMetrics(
        user_id=user_id,
        bmi=bmi,
        bmr=bmr,
        tdee=tdee
    )

    db.add(metrics)
    db.commit()
    db.refresh(metrics)

    return metrics
