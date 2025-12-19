import asyncio
import logging
import sys


from aiogram import Dispatcher, Bot, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, FSInputFile, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder


TOKEN = "8508282166:AAH1Xkv6tzPYDp9zTXtjkToFWyIHGh1NwvM"
bot = Bot(TOKEN)
dp = Dispatcher()

e_kurtka = InlineKeyboardBuilder()
e_kurtka.row(InlineKeyboardButton(text = "Kurtka", url = "https://images.uzum.uz/d3fb2oq1146soq7cof70/original.jpg"))

e_etik = InlineKeyboardBuilder()
e_etik.row(InlineKeyboardButton(text = "Etik", url = "https://images.uzum.uz/csib87b4nkdv7h9illng/original.jpg"))

a_kurtka = InlineKeyboardBuilder()
a_kurtka.row(InlineKeyboardButton(text = "a_Kurtka", url = "https://images.uzum.uz/d4actjtv2sjo4rvi2eug/original.jpg"))

a_etik = InlineKeyboardBuilder()
a_etik.row(InlineKeyboardButton(text = "e_Etik", url = "https://images.uzum.uz/d428hd5sp2tj49o7rlc0/original.jpg"))


a = ReplyKeyboardMarkup(
    keyboard = [
        [KeyboardButton(text = "Erkak"), KeyboardButton(text = "Ayol")]
    ]
)
b = ReplyKeyboardMarkup(
    keyboard = [
        [KeyboardButton(text = "Kurtka")],
        [KeyboardButton(text="Etik")],
        [KeyboardButton(text = "Ortga")]
    ]
)

c = ReplyKeyboardMarkup(
    keyboard = [
        [KeyboardButton(text = "a_Kurtka")],
        [KeyboardButton(text="a_Etik")],
        [KeyboardButton(text = "Ortga")]
    ]
)

@dp.message(CommandStart())
async def hello(message: Message):
    await message.answer(text = f"Hello!", reply_markup=a)

@dp.message(F.text == "Erkak")
async def first_lesson(message: Message):
    await message.answer("Erkaklar bo'limi",reply_markup=b)

@dp.message(F.text == "Ayol")
async def first_lesson(message: Message):
    await message.answer("Ayollar bo'limi",reply_markup=c)

@dp.message(F.text == "Ortga")
async def back_handler(message: Message):
    await message.answer("Bosh menyuga qaytdingiz!", reply_markup=a)

@dp.message(F.text == "Kurtka")
async def first_lesson(message: Message):
    photo = FSInputFile("image copy 2.png")
    await message.answer_photo(photo=photo, reply_markup=e_kurtka.as_markup())

@dp.message(F.text == "Etik")
async def first_lesson(message: Message):
    photo = FSInputFile("image copy 2.png")
    await message.answer_photo(photo=photo, reply_markup=e_etik.as_markup())

@dp.message(F.text == "a_Kurtka")
async def first_lesson(message: Message):
    photo = FSInputFile("image copy 2.png")
    await message.answer_photo(photo=photo, reply_markup=a_kurtka.as_markup())

@dp.message(F.text == "a_Etik")
async def first_lesson(message: Message):
    photo = FSInputFile("image copy 2.png")
    await message.answer_photo(photo=photo, reply_markup=a_etik.as_markup())



async def main():
    try:
        await dp.start_polling(bot)
    except Exception as e:
        logging.error(f"Polling failed: {e}")


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())