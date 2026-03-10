from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.data.database import get_db
from app.data.plan_repository import save_plan
from app.domain.calorie_service import generate_calorie_plan

router = APIRouter(prefix="/plans", tags=["Plans"])


@router.post("/generate")
def generate_plan(
    user_id: int,
    tdee: float,
    db: Session = Depends(get_db)
):
    plan = generate_calorie_plan(tdee)

    # Save plan to DB
    save_plan(
        db,
        user_id,
        plan["maintenance_calories"],
        plan["target_calories"],
        plan["deficit"]
    )

    return {
        "message": "Plan generated and saved",
        **plan
    }
