from fastapi import FastAPI

from backend.routers import (
    users,
    nutrition,
    workout,
    motivation,
    ml
)

app = FastAPI(
    title="AI Fitness Coach",
    description="Telegram AI Fitness Coach with CV, NLP, RL",
    version="1.0.0"
)


@app.get("/status")
def status():
    return {"status": "backend online"}


app.include_router(users.router)
app.include_router(nutrition.router)
app.include_router(workout.router)
app.include_router(motivation.router)
app.include_router(ml.router)
