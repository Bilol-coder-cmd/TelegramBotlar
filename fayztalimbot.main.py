import asyncio
import logging
import sys


from aiogram import Dispatcher, Bot, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, FSInputFile, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder


TOKEN = "8071676624:AAHDzNdzrqa7JKpJnkkIYcgsKkzN-gAuHD4"
bot = Bot(TOKEN)
dp = Dispatcher()

Oqituvchilar = InlineKeyboardBuilder()
Oqituvchilar.row(InlineKeyboardButton(text = "Oqituvchilar", url = "https://www.google.com/imgres?q=safaraliyev%20sardor&imgurl=https%3A%2F%2Fmedia.licdn.com%2Fdms%2Fimage%2Fv2%2FD4D03AQHH_X6sG0t20g%2Fprofile-displayphoto-shrink_200_200%2FB4DZZHnNdtH4Ak-%2F0%2F1744958184785%3Fe%3D2147483647%26v%3Dbeta%26t%3D_8z-9vjNTygPivl_0S4jn9k47e6k3VoO63vNBz6crvo&imgrefurl=https%3A%2F%2Fuz.linkedin.com%2Fin%2Fsardor-safaraliyev&docid=7G705UQDQ58eFM&tbnid=TjaZA_7BHIE0dM&vet=12ahUKEwipkOqau5qRAxV-FBAIHY2ZF4kQM3oECBUQAA..i&w=200&h=200&hcb=2&ved=2ahUKEwipkOqau5qRAxV-FBAIHY2ZF4kQM3oECBUQAA"))

Kurslar = InlineKeyboardBuilder()
Kurslar.row(InlineKeyboardButton(text = "IT"))

Instagram = InlineKeyboardBuilder()
Instagram.row(InlineKeyboardButton(text = "Instagram", url = "https://www.instagram.com/fayz_talim?igsh=dHFvamN2MzR0ZHpp"))

Admin = InlineKeyboardBuilder()
Admin.row(InlineKeyboardButton(text = "Admin", url = "https://t.me/@Fayz_talim_3"))


a = ReplyKeyboardMarkup(
    keyboard = [
        [KeyboardButton(text = "Oqituvchilar"), KeyboardButton(text = "Kurslar"), KeyboardButton(text = "Instagram"), KeyboardButton(text = "Admin")]
    ]
)
b = ReplyKeyboardMarkup(
    keyboard = [
        [KeyboardButton(text = "IT")],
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