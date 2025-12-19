import asyncio
import logging
import sys


from aiogram import Dispatcher, Bot, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, FSInputFile, ReplyKeyboardMarkup, KeyboardButton

TOKEN = "8508282166:AAH1Xkv6tzPYDp9zTXtjkToFWyIHGh1NwvM"
bot = Bot(TOKEN)
dp = Dispatcher()

a = ReplyKeyboardMarkup(
    keyboard = [
        [KeyboardButton(text = "Info")]
    ]
)

b = ReplyKeyboardMarkup(
    keyboard = [
        [KeyboardButton(text = "O'qituvchilar")],
        [KeyboardButton(text = "Kurslar")],
        [KeyboardButton(text = "Back")]
    ]
)

c = ReplyKeyboardMarkup(
    keyboard = [
        [KeyboardButton(text = "Bekkend")],
        [KeyboardButton(text="Fronted")],
        [KeyboardButton(text = "Back")]
    ]
)

@dp.message(CommandStart())
async def first_lesson(message: Message):
    await message.answer("Assalomu alekum", reply_markup=a)

@dp.message(F.text == "Info")
async def first_lesson(message: Message):
    await message.answer("Ma'lumot:",reply_markup=b)

@dp.message(F.text == "Back")
async def back_handler(message: Message):
    await message.answer("Bosh menyuga qaytdingiz!", reply_markup=a)

@dp.message(F.text == "O'qituvchilar")
async def first_lesson(message: Message):
    photo = FSInputFile("Ustoz.jpg")
    await message.answer_photo(photo=photo)

@dp.message(F.text == "Kurslar")
async def first_lesson(message: Message):
    await message.answer("Kurslar:",reply_markup=c)

@dp.message(F.text == "Fronted")
async def first_lesson(message: Message):
    await message.answer("Fronted kursi\n6 oy o'qiladi\nbu kursda HTML, CSS, JavaScript, Figma, Github o'rgatiladi\nUstoz nomeri(90)999-99-99 tel qvurila baribir o'chu beradi")

@dp.message(F.text == "Bekkend")
async def first_lesson(message: Message):
    await message.answer("Bekkend kursi\n6 oy o'qiladi\nbu kursda Python, Json, Telegram bot o'rgatiladi\nUstoz nomeri(90)999-99-99 tel qvurila baribir o'chu beradi")

async def main():
    try:
        await dp.start_polling(bot)
    except Exception as e:
        logging.error(f"Polling failed: {e}")
        
if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())