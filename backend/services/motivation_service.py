import random
from typing import Dict

# =========================
# Мотивационные фразы
# =========================

MOTIVATION_BY_GOAL = {
    "похудение": [
        "Каждый шаг приближает тебя к лучшей версии себя 🔥",
        "Жир уходит не сразу, но он уходит — продолжай 💪",
        "Сегодня ты сделал выбор в пользу здоровья",
    ],
    "набор массы": [
        "Рост начинается там, где заканчивается комфорт 💥",
        "Каждая тренировка — сигнал телу расти",
        "Ты строишь силу шаг за шагом",
    ],
    "поддержание формы": [
        "Стабильность — это тоже прогресс ⚖️",
        "Ты уже на правильном пути",
        "Форма — это привычка",
    ],
}

GENERAL_MOTIVATION = [
    "Даже 20 минут лучше, чем ничего",
    "Сегодняшняя тренировка — подарок будущему себе",
    "Регулярность побеждает мотивацию",
    "Ты сильнее, чем был вчера",
]

# =========================
# PUBLIC API (ВАЖНО)
# =========================

def get_goal_motivation(goal: str) -> str:
    return random.choice(
        MOTIVATION_BY_GOAL.get(goal, GENERAL_MOTIVATION)
    )


def get_streak_motivation(streak: int) -> str:
    if streak <= 1:
        return "Отличное начало! Самое сложное — начать 💪"
    if streak < 5:
        return f"{streak} дня подряд — формируется привычка 🔥"
    if streak < 14:
        return f"{streak} дней подряд — это уже дисциплина 🧠"
    return f"{streak} дней подряд — ты реально крут 🚀"


def get_daily_motivation(goal: str, streak: int) -> Dict[str, str]:
    """
    🔥 ГЛАВНАЯ функция, которую импортирует router
    """
    return {
        "goal_message": get_goal_motivation(goal),
        "streak_message": get_streak_motivation(streak),
        "general_message": random.choice(GENERAL_MOTIVATION),
    }
