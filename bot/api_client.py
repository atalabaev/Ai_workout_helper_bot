import requests
import os

BASE_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:8000")

# =========================
# Nutrition / KBZHU
# =========================

def get_kbzhu(payload: dict):
    """
    Запрос к backend для расчёта КБЖУ
    """
    response = requests.post(
        f"{BASE_URL}/nutrition/kbzhu",
        params=payload
    )
    return response.json()

# =========================
# Motivation
# =========================

def get_motivation(goal: str, streak: int):
    response = requests.get(
        f"{BASE_URL}/motivation/daily",
        params={
            "goal": goal,
            "streak": streak
        }
    )
    return response.json()

# =========================
# Workouts
# =========================

def get_workout_plan(plan_type: str):
    response = requests.get(
        f"{BASE_URL}/workout/{plan_type}"
    )
    return response.json()

# =========================
# ML / Video analysis
# =========================

def analyze_video(video_bytes: bytes):
    response = requests.post(
        f"{BASE_URL}/ml/analyze",
        files={"file": ("video.mp4", video_bytes)}
    )
    return response.json()
