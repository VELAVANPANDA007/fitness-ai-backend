from fastapi import APIRouter
from app.ai.chat_engine import chat_with_coach

router = APIRouter(prefix="/ai", tags=["AI Chat Coach"])

@router.post("/chat")
def chat(message: str):
    reply = chat_with_coach(message)
    return {"reply": reply}