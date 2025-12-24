import os
import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.fsm.storage.memory import MemoryStorage

from bot.keyboards import main_menu
from bot.handlers import (
    handle_kbzhu,
    kbzhu_weight,
    kbzhu_height,
    kbzhu_age,
    kbzhu_sex,
    handle_motivation,
    handle_workout,
    handle_workout_choice,
    handle_video
)
from bot.states import ProfileStates

BOT_TOKEN = os.getenv("BOT_TOKEN")


async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher(storage=MemoryStorage())

    @dp.message(CommandStart())
    async def start(message: Message):
        await message.answer(
            "🤖 AI Fitness Coach\nПерсональный тренер 💪",
            reply_markup=main_menu
        )

    # KBZHU FSM
    dp.message.register(handle_kbzhu, F.text == "🍎 КБЖУ")
    dp.message.register(kbzhu_weight, ProfileStates.weight)
    dp.message.register(kbzhu_height, ProfileStates.height)
    dp.message.register(kbzhu_age, ProfileStates.age)
    dp.message.register(kbzhu_sex, ProfileStates.sex)

    # Other
    dp.message.register(handle_motivation, F.text == "🔥 Мотивация")
    dp.message.register(handle_workout, F.text == "🏋️ Тренировки")
    dp.message.register(handle_workout_choice, F.text.in_(["1", "2", "3"]))
    dp.message.register(handle_video, F.video)

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
