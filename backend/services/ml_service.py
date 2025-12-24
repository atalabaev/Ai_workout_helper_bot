import cv2
import numpy as np
import tempfile
from typing import Dict


def analyze_video(video_bytes: bytes) -> Dict:
    with tempfile.NamedTemporaryFile(suffix=".mp4") as tmp:
        tmp.write(video_bytes)
        cap = cv2.VideoCapture(tmp.name)

        fps = cap.get(cv2.CAP_PROP_FPS) or 30
        max_frames = int(fps * 6)

        y_vals = []
        frame_count = 0

        while cap.isOpened() and frame_count < max_frames:
            ret, frame = cap.read()
            if not ret:
                break
            frame_count += 1

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            gray = cv2.GaussianBlur(gray, (21, 21), 0)

            _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
            thresh = cv2.bitwise_not(thresh)

            cnts, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            if not cnts:
                continue

            c = max(cnts, key=cv2.contourArea)
            if cv2.contourArea(c) < 6000:
                continue

            _, y, _, h = cv2.boundingRect(c)
            y_vals.append(y + h // 2)

        cap.release()

    if len(y_vals) < 20:
        return {"reps": 0, "frames_processed": len(y_vals), "analysis": "not enough data"}

    # сглаживание
    y_vals = np.convolve(y_vals, np.ones(7) / 7, mode='valid')

    low = np.min(y_vals)
    high = np.max(y_vals)
    amplitude = high - low

    if amplitude < 40:
        return {"reps": 0, "frames_processed": len(y_vals), "analysis": "movement too small"}

    # динамические пороги
    bottom = low + amplitude * 0.65
    top = low + amplitude * 0.35

    reps = 0
    state = "up"

    for y in y_vals:
        if state == "up" and y > bottom:
            state = "down"
        elif state == "down" and y < top:
            reps += 1
            state = "up"

    return {
        "exercise": "squat",
        "reps": reps,
        "frames_processed": len(y_vals),
        "analysis": "adaptive filtered CV motion"
    }


def classify_goal(text: str) -> str:
    text = text.lower()
    if "похуд" in text:
        return "похудение"
    if "мас" in text:
        return "набор массы"
    return "поддержание формы"


def generate_report(goal: str, reps: int, quality: float) -> str:
    return (
        f"Тренировка завершена 💪\n"
        f"Цель: {goal}\n"
        f"Повторы: {reps}\n"
        f"Анализ движения выполнен"
    )
