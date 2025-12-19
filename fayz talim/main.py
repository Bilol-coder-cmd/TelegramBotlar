import asyncio
import logging
import os
import sys


from aiogram import Dispatcher, Bot, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, FSInputFile, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from dotenv import load_dotenv

load_dotenv()
from keyboards import *

TOKEN = os.getenv("TOKEN")
bot = Bot(token = TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def hello(message: Message):
    await message.answer(text = f"Assalomu alekum!", reply_markup=a)

@dp.message(F.text == "Kurslar")
async def first_lesson(message: Message):
    await message.answer("Kurslar bo'limi",reply_markup=b)

@dp.message(F.text == "Back")
async def back_handler(message: Message):
    await message.answer("Bosh menyuga qaytdingiz!", reply_markup=a)

@dp.message(F.text == "Oqituvchilar")
async def first_lesson(message: Message):
    photo = FSInputFile("Ustoz.jpg")
    await message.answer_photo(photo=photo)

@dp.message(F.text == "IT")
async def first_lesson(message: Message):
    await message.answer("Kurslar bo'limi", reply_markup=c)

@dp.message(F.text == "Fronted")
async def first_lesson(message: Message):
    await message.answer("Fronted kursi\n6 oy o'qiladi\nbu kursda HTML, CSS, JavaScript, Figma, Github o'rgatiladi\nUstoz nomeri(90)999-99-99 tel qvurila baribir o'chu beradi")

@dp.message(F.text == "Bekkend")
async def first_lesson(message: Message):
    await message.answer("Bekkend kursi\n6 oy o'qiladi\nbu kursda Python, Json, Telegram bot o'rgatiladi\nUstoz nomeri(90)999-99-99 tel qvurila baribir o'chu beradi")

@dp.message(F.text == "Instagram")
async def first_lesson(message: Message):
    photo = FSInputFile("fayz talim.jpeg")
    await message.answer_photo(photo=photo,reply_markup=Instagram.as_markup())

@dp.message(F.text == "Admin")
async def first_lesson(message: Message):
    photo = FSInputFile("fayz talim.jpeg")
    await message.answer_photo(photo=photo,reply_markup=Admin.as_markup())

async def main():
    try:
        await dp.start_polling(bot)
    except Exception as e:
        logging.error(f"Polling failed: {e}")


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())