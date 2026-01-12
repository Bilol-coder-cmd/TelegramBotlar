import requests
import asyncio
import logging
import os
import sys
import aiohttp
import ssl
import certifi

ssl_context = ssl.create_default_context(cafile=certifi.where())

from aiogram import Dispatcher, Bot, types, F
from aiogram.filters import Command
from aiogram.types import Message
from google import genai
from aiogram.types import Message, FSInputFile, ReplyKeyboardMarkup, KeyboardButton
from dotenv import load_dotenv
load_dotenv()

API = os.getenv("API")
TOKEN = os.getenv("TOKEN")
PIXAZO_API = os.getenv("PIXAZO_API")

client = genai.Client(api_key=API)
bot = Bot(token=TOKEN)
dp = Dispatcher()

url = "https://gateway.pixazo.ai/flux-1-schnell/v1/getData"

a = ReplyKeyboardMarkup(
    keyboard = [
        [KeyboardButton(text = "Rasm yasash")],
        [KeyboardButton(text = "Savol-Javob qilish")],
    ]
)

@dp.message(Command("start"))
async def start(message: Message):
    await message.answer("Assalomu alekum men AI botman", reply_markup=a)

@dp.message(F.text=="Rasm yasash")
async def first_lesson(message: Message):
    await message.answer("Inglizcha matn yozing va men sizga rasm yasab beraman")

    @dp.message()
    async def start(message: Message):
        headers = {
        "Content-Type": "application/json",
        "Cache-Control": "no-cache",
        "Ocp-Apim-Subscription-Key": "21ecf90696794d9c9e700449d1768910"
        }

        user_text=message.text

        data = {
        "prompt": user_text,
        "num_steps": 4,
        "seed": 15,
        "height": 512,
        "width": 512
        }

        async with aiohttp.ClientSession() as session:
            async with session.post(url, json=data, headers=headers, ssl=ssl_context) as resp:
                result = await resp.json()

        image_url = result.get("output")
        await message.answer_photo(photo=image_url)

@dp.message(F.text=="Savol-Javob qilish")
async def first_lesson(message: Message):
    await message.answer("Siz savol bering men javob beraman")

    @dp.message()
    async def start(message: Message):
        user_text=message.text.split()
        response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_text
    )
        await message.answer(response.text)

async def main():
    try:
        await dp.start_polling(bot)
    except Exception as e:
        logging.error(f"Polling failed: {e}")

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())