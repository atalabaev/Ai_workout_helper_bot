from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="🍎 КБЖУ"),
            KeyboardButton(text="🔥 Мотивация")
        ],
        [
            KeyboardButton(text="🏋️ Тренировки"),
            KeyboardButton(text="🎥 Анализ видео")
        ]
    ],
    resize_keyboard=True
)
