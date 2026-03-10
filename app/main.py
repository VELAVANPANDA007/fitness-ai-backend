from fastapi import FastAPI
from app.api.users import router as users_router
from app.api.metrics import router as metrics_router
from app.api.plans import router as plans_router
from app.api.ai import router as ai_router
from app.api.fitness import router as fitness_router
from app.api.chat import router as chat_router
from fastapi.middleware.cors import CORSMiddleware



app = FastAPI(title="Fitness AI API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users_router)
app.include_router(metrics_router)
app.include_router(plans_router)

@app.get("/")
def root():
    return {"message": "Fitness AI backend running"}

from app.api.weight import router as weight_router

app.include_router(weight_router)


app.include_router(ai_router)
app.include_router(fitness_router)
app.include_router(chat_router)