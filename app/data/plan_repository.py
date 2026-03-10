from sqlalchemy.orm import Session
from app.data.models import CaloriePlan

def save_plan(db: Session, user_id: int, maintenance: int, target: int, deficit: int):
    plan = CaloriePlan(
        user_id=user_id,
        maintenance_calories=maintenance,
        target_calories=target,
        deficit=deficit
    )

    db.add(plan)
    db.commit()
    db.refresh(plan)

    return plan
