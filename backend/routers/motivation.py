from fastapi import APIRouter
from backend.services.motivation_service import get_daily_motivation

router = APIRouter(
    prefix="/motivation",
    tags=["Motivation"]
)

@router.get("/daily")
def daily(goal: str = "поддержание формы", streak: int = 1):
    return get_daily_motivation(goal, streak)
