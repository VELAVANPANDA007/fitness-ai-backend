from fastapi import APIRouter
from app.ai.rag_engine import generate_ai_explanation

router = APIRouter(prefix="/ai", tags=["AI"])


@router.post("/explain")
def explain_plan(bmi: float, tdee: float, target_calories: int):
    """
    Generate AI explanation for user fitness plan using RAG + Ollama
    """

    result = generate_ai_explanation({
        "bmi": bmi,
        "tdee": tdee,
        "target_calories": target_calories
    })

    return {
        "ai_explanation": result
    }
