from backend.models.workout_model import WorkoutPlan, WorkoutExercise
from backend.db import SessionLocal


# ---------- DATA ----------

PROGRAMS = {
    "fullbody": {
        "title": "Full Body (3 тренировки)",
        "days": [
            ["Приседания", "Отжимания", "Планка", "Тяга гантелей", "Скручивания"],
            ["Выпады", "Жим гантелей лёжа", "Подтягивания", "Подъёмы ног"],
            ["Приседания с прыжком", "Отжимания узким хватом", "Тяга в наклоне", "Русские скручивания"]
        ]
    },
    "upper_lower": {
        "title": "Верх / Низ (3 тренировки)",
        "days": [
            ["Жим лёжа", "Разведения гантелей", "Подъёмы на бицепс", "Французский жим"],
            ["Присед", "Выпады", "Ягодичный мост", "Подъёмы на носки"],
            ["Тяга верхнего блока", "Тяга гантелей", "Подъёмы ног", "Планка"]
        ]
    },
    "push_pull": {
        "title": "Push / Pull / Legs",
        "days": [
            ["Жим лёжа", "Жим гантелей", "Отжимания", "Французский жим"],
            ["Подтягивания", "Тяга гантелей", "Сгибания рук", "Молотки"],
            ["Приседания", "Выпады", "Ягодичный мост", "Икры"]
        ]
    }
}


# ---------- SERVICES ----------

def get_available_plans():
    return list(PROGRAMS.keys())


def get_plan(key: str):
    return PROGRAMS.get(key)


def recommend_plan(goal: str):
    if "похуд" in goal:
        return PROGRAMS["fullbody"]
    if "мас" in goal:
        return PROGRAMS["push_pull"]
    return PROGRAMS["upper_lower"]
