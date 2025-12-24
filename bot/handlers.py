from aiogram.types import Message
from aiogram.fsm.context import FSMContext
import asyncio
import tempfile

from bot.api_client import (
    get_kbzhu,
    get_motivation,
    get_workout_plan,
    analyze_video
)
from bot.states import ProfileStates


# -------- KBZHU FSM --------

async def handle_kbzhu(message: Message, state: FSMContext):
    await message.answer("⚖️ Введите ваш вес (кг):")
    await state.set_state(ProfileStates.weight)


async def kbzhu_weight(message: Message, state: FSMContext):
    await state.update_data(weight=float(message.text))
    await message.answer("📏 Введите рост (см):")
    await state.set_state(ProfileStates.height)


async def kbzhu_height(message: Message, state: FSMContext):
    await state.update_data(height=int(message.text))
    await message.answer("🎂 Введите возраст:")
    await state.set_state(ProfileStates.age)


async def kbzhu_age(message: Message, state: FSMContext):
    await state.update_data(age=int(message.text))
    await message.answer("🚻 Пол (male / female):")
    await state.set_state(ProfileStates.sex)


async def kbzhu_sex(message: Message, state: FSMContext):
    data = await state.update_data(sex=message.text)

    result = get_kbzhu({
        **data,
        "activity_level": "medium",
        "goal": "поддержание формы"
    })

    await message.answer(
        f"🍎 Твой персональный КБЖУ:\n\n"
        f"🔥 Калории: {result['calories']}\n"
        f"🥩 Белки: {result['protein']} г\n"
        f"🥑 Жиры: {result['fat']} г\n"
        f"🍞 Углеводы: {result['carbs']} г"
    )

    await state.clear()


# -------- Motivation --------

async def handle_motivation(message: Message):
    data = get_motivation("поддержание формы", 3)
    await message.answer(
        f"{data['goal_message']}\n"
        f"{data['streak_message']}\n"
        f"{data['general_message']}"
    )


# -------- Workouts --------

async def handle_workout(message: Message):
    await message.answer(
        "🏋️ Выбери программу:\n"
        "1️⃣ Full Body\n"
        "2️⃣ Upper / Lower\n"
        "3️⃣ Push / Pull"
    )


async def handle_workout_choice(message: Message):
    mapping = {
        "1": "fullbody",
        "2": "upper_lower",
        "3": "push_pull"
    }

    key = mapping.get(message.text)
    if not key:
        await message.answer("Выбери 1, 2 или 3")
        return

    plan = get_workout_plan(key)

    text = f"🏋️ {plan['title']}\n\n"

    for i, day in enumerate(plan["days"], 1):
        text += f"🔥 Тренировка {i}:\n"
        for ex in day:
            text += f" • {ex}\n"
        text += "\n"

    await message.answer(text)



# -------- Video (AI / CV) --------

async def handle_video(message: Message):
    await message.answer("🎥 Видео получено. Анализирую (≈5 сек)...")

    bot = message.bot
    file_id = message.video.file_id

    # получить файл
    file = await bot.get_file(file_id)

    # скачать во временный файл
    with tempfile.NamedTemporaryFile(suffix=".mp4", delete=False) as tmp:
        await bot.download_file(file.file_path, destination=tmp)
        tmp_path = tmp.name

    # читать байты
    with open(tmp_path, "rb") as f:
        video_bytes = f.read()

    # CPU → отдельный поток
    result = await asyncio.to_thread(analyze_video, video_bytes)

    await message.answer(
    f"✅ Анализ завершён\n\n"
    f"🔢 Повторы: {result['reps']}\n"
    f"🎞 Кадров обработано: {result['frames_processed']}"
)

