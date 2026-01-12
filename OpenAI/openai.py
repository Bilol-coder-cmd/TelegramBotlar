import asyncio
import logging
import os
import sys
from aiogram import Dispatcher, Bot, types
from aiogram.filters import Command
from aiogram.types import Message
from dotenv import load_dotenv
from google import genai

load_dotenv()

TOKEN = os.getenv("TOKEN")
API = os.getenv("API")

client = genai.Client(api_key=API)
bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(Command("start"))
async def start(message: Message):
    await message.answer("Assalomu alekum men AI botman")

@dp.message()
async def start(message: Message):
    user_text=message.text.split()
    response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=user_text
)
    await message.answer(response.text)

@dp.message()
async def start(message: Message):
    myfile = client.files.upload(file="path/to/sample.mp4")
    response = client.models.generate_content(
    model="gemini-2.5-flash", 
    contents=myfile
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
