import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

API_TOKEN = "8274334970:AAHS7CQkPv95l0mt0xEkaV9XEeC7oCfHX_A"

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# Храним состояние пользователей (очень простая версия)
users = {}

# Клавиатура с вариантами ответов
def get_keyboard(options):
    keyboard = ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=opt)] for opt in options],
        resize_keyboard=True
    )
    return keyboard


@dp.message(Command("start"))
async def start(message: types.Message):
    users[message.from_user.id] = {"step": 1, "score": 0}

    await message.answer(
        "Привет! Начинаем тест.\n\nВопрос 1:\nСколько будет 2 + 2?",
        reply_markup=get_keyboard(["3", "4", "5"])
    )


@dp.message()
async def handle_answer(message: types.Message):
    user_id = message.from_user.id

    if user_id not in users:
        await message.answer("Напиши /start чтобы начать тест.")
        return

    step = users[user_id]["step"]

    # Вопрос 1
    if step == 1:
        if message.text == "4":
            users[user_id]["score"] += 1
            await message.answer("Верно!")
        else:
            await message.answer("Неверно. Правильный ответ: 4")

        users[user_id]["step"] = 2

        await message.answer(
            "\nВопрос 2:\nСтолица Франции?",
            reply_markup=get_keyboard(["Берлин", "Мадрид", "Париж"])
        )

    # Вопрос 2
    elif step == 2:
        if message.text == "Париж":
            users[user_id]["score"] += 1
            await message.answer("Верно!")
        else:
            await message.answer("Неверно. Правильный ответ: Париж")

        score = users[user_id]["score"]

        await message.answer(
            f"\nТест завершён!\nВаш результат: {score} из 2",
            reply_markup=types.ReplyKeyboardRemove()
        )

        del users[user_id]


if __name__ == "__main__":
    asyncio.run(dp.start_polling(bot))