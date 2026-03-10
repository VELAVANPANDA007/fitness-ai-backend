from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.data.database import get_db
from app.data.user_repository import create_user
from app.data.metrics_repository import save_metrics
from app.data.plan_repository import save_plan

from app.domain.metrics_service import (
    calculate_bmi,
    calculate_bmr,
    calculate_tdee,
)

from app.domain.calorie_service import generate_calorie_plan
from app.ai.rag_engine import generate_ai_explanation

router = APIRouter(prefix="/fitness", tags=["Full Fitness Analysis"])


@router.post("/full-analysis")
def full_fitness_analysis(
    age: int,
    height_cm: float,
    weight_kg: float,
    activity_level: str,
    diet_preference: str,
    db: Session = Depends(get_db)
):
    # 1️⃣ Create user
    user = create_user(db, age, height_cm, diet_preference)

    # 2️⃣ Calculate metrics
    bmi = calculate_bmi(weight_kg, height_cm)
    bmr = calculate_bmr(weight_kg, height_cm, age)
    tdee = calculate_tdee(bmr, activity_level)

    # 3️⃣ Save metrics
    save_metrics(db, user.id, bmi, bmr, tdee)

    # 4️⃣ Generate calorie plan
    plan = generate_calorie_plan(tdee)

    # 5️⃣ Save plan
    save_plan(
        db,
        user.id,
        plan["maintenance_calories"],
        plan["target_calories"],
        plan["deficit"]
    )

    # 6️⃣ Generate AI explanation using Groq
    ai_text = generate_ai_explanation({
        "bmi": bmi,
        "tdee": tdee,
        "target_calories": plan["target_calories"]
    })

    # 7️⃣ Return everything
    return {
        "user_id": user.id,
        "BMI": bmi,
        "BMR": bmr,
        "TDEE": tdee,
        "calorie_plan": plan,
        "ai_explanation": ai_text
    }