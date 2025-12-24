from typing import Dict

# =========================
# BMR / TDEE
# =========================

def calculate_bmr(weight: float, height: int, age: int, sex: str) -> float:
    if sex == "male":
        return 10 * weight + 6.25 * height - 5 * age + 5
    return 10 * weight + 6.25 * height - 5 * age - 161


def calculate_tdee(bmr: float, activity_level: str) -> float:
    activity = {
        "low": 1.2,
        "medium": 1.4,
        "high": 1.7
    }
    return bmr * activity.get(activity_level, 1.4)


def calculate_macros(tdee: float, goal: str) -> Dict[str, int]:
    if goal == "похудение":
        calories = tdee * 0.85
        protein_ratio = 0.35
        fat_ratio = 0.25
    elif goal == "набор массы":
        calories = tdee * 1.15
        protein_ratio = 0.30
        fat_ratio = 0.25
    else:
        calories = tdee
        protein_ratio = 0.30
        fat_ratio = 0.30

    protein = (calories * protein_ratio) / 4
    fat = (calories * fat_ratio) / 9
    carbs = (calories - protein * 4 - fat * 9) / 4

    return {
        "calories": round(calories),
        "protein": round(protein),
        "fat": round(fat),
        "carbs": round(carbs)
    }

# =========================
# PUBLIC API (ВАЖНО)
# =========================

def calculate_kbzhu(
    weight: float,
    height: int,
    age: int,
    sex: str,
    activity_level: str,
    goal: str
) -> Dict[str, int]:
    """
    Главная функция, которую импортируют роутеры
    """
    bmr = calculate_bmr(weight, height, age, sex)
    tdee = calculate_tdee(bmr, activity_level)
    return calculate_macros(tdee, goal)
