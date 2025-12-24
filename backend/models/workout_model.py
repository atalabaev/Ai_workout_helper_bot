from typing import List, Dict

# =========================
# Хранилище тренировочных планов
# =========================

WORKOUT_PLANS = {
    "fullbody": {
        "title": "Full Body",
        "description": "Тренировка всего тела 3 раза в неделю",
        "days": [
            [
                "Приседания — 3×12",
                "Жим гантелей — 3×10",
                "Тяга верхнего блока — 3×12",
                "Планка — 3×30 сек",
            ]
        ]
    },
    "upper_lower": {
        "title": "Upper / Lower",
        "description": "Разделение на верх и низ тела",
        "days": [
            [
                "Жим лёжа — 4×8",
                "Тяга штанги — 4×8",
                "Жим плеч — 3×10",
                "Сгибания рук — 3×12",
            ],
            [
                "Приседания — 4×8",
                "Румынская тяга — 3×10",
                "Выпады — 3×12",
                "Подъёмы на икры — 4×15",
            ]
        ]
    },
    "push_pull": {
        "title": "Push / Pull",
        "description": "Жимовые и тяговые тренировки",
        "days": [
            [
                "Жим лёжа — 4×8",
                "Жим плеч — 3×10",
                "Разгибания рук — 3×12",
            ],
            [
                "Тяга верхнего блока — 4×10",
                "Тяга гантелей — 3×10",
                "Сгибания рук — 3×12",
            ]
        ]
    }
}

# =========================
# PUBLIC API (ВАЖНО)
# =========================

def get_available_plans() -> List[str]:
    """
    Список доступных программ тренировок
    """
    return list(WORKOUT_PLANS.keys())


def get_plan(plan_type: str) -> Dict:
    """
    Получить конкретный план тренировок
    """
    return WORKOUT_PLANS.get(plan_type, {})


def recommend_plan(goal: str, experience: str) -> str:
    """
    Рекомендация плана на основе цели и опыта
    """
    if experience == "beginner":
        return "fullbody"
    if goal == "набор массы":
        return "push_pull"
    return "upper_lower"
