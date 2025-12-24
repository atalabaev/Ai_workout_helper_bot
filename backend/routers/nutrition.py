from fastapi import APIRouter
from backend.services.kbzhu_service import calculate_kbzhu

router = APIRouter(
    prefix="/nutrition",
    tags=["Nutrition"]
)

@router.post("/kbzhu")
def kbzhu(
    weight: float,
    height: int,
    age: int,
    sex: str,
    activity_level: str = "medium",
    goal: str = "поддержание формы"
):
    return calculate_kbzhu(
        weight=weight,
        height=height,
        age=age,
        sex=sex,
        activity_level=activity_level,
        goal=goal
    )
