from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.data.database import get_db
from app.data.metrics_repository import save_metrics
from app.domain.metrics_service import (
    calculate_bmi,
    calculate_bmr,
    calculate_tdee,
)

router = APIRouter(prefix="/metrics", tags=["Metrics"])


@router.post("/calculate")
def calculate_metrics(
    user_id: int,
    weight_kg: float,
    height_cm: float,
    age: int,
    activity_level: str,
    db: Session = Depends(get_db)
):
    # Calculate metrics
    bmi = calculate_bmi(weight_kg, height_cm)
    bmr = calculate_bmr(weight_kg, height_cm, age)
    tdee = calculate_tdee(bmr, activity_level)

    # Save metrics to DB
    save_metrics(db, user_id, bmi, bmr, tdee)

    return {
        "message": "Metrics calculated and saved",
        "BMI": bmi,
        "BMR": bmr,
        "TDEE": tdee
    }
