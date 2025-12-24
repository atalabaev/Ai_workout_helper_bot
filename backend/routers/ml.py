from fastapi import APIRouter, UploadFile
from backend.services.ml_service import (
    analyze_video,
    classify_goal,
    generate_report
)

router = APIRouter(
    prefix="/ml",
    tags=["AI"]
)


@router.post("/analyze")
async def analyze(file: UploadFile):
    """
    Анализ видео упражнения (YOLO / CV заглушка)
    """
    data = await file.read()
    return analyze_video(data)


@router.post("/goal")
def goal(text: str):
    """
    NLP-классификация цели пользователя
    """
    return {"goal": classify_goal(text)}


@router.post("/report")
def report(goal: str, reps: int, quality: float):
    """
    Генерация текстового отчёта (Transformer)
    """
    return {"report": generate_report(goal, reps, quality)}
