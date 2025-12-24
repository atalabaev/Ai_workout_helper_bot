from fastapi import APIRouter
from backend.services.workout_service import (
    get_available_plans,
    get_plan,
    recommend_plan
)

router = APIRouter(
    prefix="/workout",
    tags=["Workout"]
)


@router.get("/available")
def available_plans():
    """
    Список доступных программ тренировок
    """
    return {"plans": get_available_plans()}


@router.get("/{plan_type}")
def get_workout_plan(plan_type: str):
    """
    Получить конкретный план тренировок
    """
    plan = get_plan(plan_type)
    if not plan:
        return {"error": "Workout plan not found"}
    return plan


@router.get("/recommend/")
def recommend(goal: str, experience: str):
    """
    Рекомендация плана на основе цели и опыта
    """
    return {
        "recommended_plan": recommend_plan(goal, experience)
    }
