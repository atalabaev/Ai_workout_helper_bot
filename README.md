#  AI Workout Helper Bot

Telegram-бот с backend-архитектурой, который выступает в роли персонального AI-тренера:
считает КБЖУ, формирует программы тренировок, мотивирует пользователя и
выполняет реальный анализ видео упражнений с помощью Computer Vision.

---

##  Возможности

- Персональный расчёт КБЖУ (калории, белки, жиры, углеводы)
- Тренировочные программы:
  - Full Body (3 разные тренировки)
  - Upper / Lower (3 разные тренировки)
  - Push / Pull / Legs (3 разные тренировки)
- Генерация мотивационных сообщений
- Анализ видео упражнений:
  - детекция движения человека
  - подсчёт повторений
  - CV-алгоритмы обработки видеопотока

---

## Где используется ИИ

| Компонент | Что используется |
|----------|---------------|
| Анализ видео | Computer Vision (OpenCV, NumPy) |
| Подсчёт повторений | Временные ряды, сглаживание, адаптивные пороги |
| Мотивация | NLP-логика генерации текста |
| КБЖУ | Персонализированные формулы и логика рекомендаций |
| Архитектура | ML-модуль вынесен в отдельный сервис FastAPI |




## Архитектура
Telegram Bot (aiogram)
↓
FastAPI Backend
↓
ML / CV Inference Layer
↓
SQLite Database

---

##  Технологии

- Python 3.9
- aiogram 3.x
- FastAPI
- OpenCV
- NumPy
- SQLite
- SQLAlchemy
- Uvicorn

---

##  Установка

```bash
git clone https://github.com/atalabaev/Ai_workout_helper_bot.git
cd Ai_workout_helper_bot

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

Backend
uvicorn backend.main:app --reload
http://127.0.0.1:8000/status

