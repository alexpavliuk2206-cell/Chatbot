import os
import requests
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import CommandStart
from dotenv import load_dotenv

# 🔥 завантажуємо змінні
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
API_KEY = os.getenv("API_KEY")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# 🎛️ кнопки
keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🎮 Ідея гри")],
        [KeyboardButton(text="💼 Бізнес ідея")],
        [KeyboardButton(text="📱 Ідея для контенту")]
    ],
    resize_keyboard=True
)

# 🧠 функція генерації
def generate_idea(prompt):
    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "openai/gpt-4o-mini",
        "messages": [
            {"role": "system", "content": "Ти креативний генератор ідей. Відповідаєш коротко, цікаво і нестандартно."},
            {"role": "user", "content": prompt}
        ]
    }

    response = requests.post(url, headers=headers, json=data)

    return response.json()["choices"][0]["message"]["content"]


# 🚀 старт
@dp.message(CommandStart())
async def start(message: types.Message):
    await message.answer("Привіт 😎 Обери, що генеруємо:", reply_markup=keyboard)


# 🎮 гра
@dp.message(lambda msg: msg.text == "🎮 Ідея гри")
async def game_idea(message: types.Message):
    idea = generate_idea("Придумай круту ідею гри для Roblox")
    await message.answer(idea)


# 💼 бізнес
@dp.message(lambda msg: msg.text == "💼 Бізнес ідея")
async def business_idea(message: types.Message):
    idea = generate_idea("Придумай сучасну бізнес ідею для підлітка або студента")
    await message.answer(idea)


# 📱 контент
@dp.message(lambda msg: msg.text == "📱 Ідея для контенту")
async def content_idea(message: types.Message):
    idea = generate_idea("Придумай вірусну ідею для TikTok або YouTube")
    await message.answer(idea)


# ▶️ запуск
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())