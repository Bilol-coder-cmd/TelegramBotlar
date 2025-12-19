import asyncio
import logging
import sys


from aiogram import Dispatcher, Bot, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, FSInputFile, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, CallbackQuery, InlineKeyboardMarkup, message
from aiogram.utils.keyboard import InlineKeyboardBuilder
from googletrans import Translator

TOKEN = "8071676624:AAHDzNdzrqa7JKpJnkkIYcgsKkzN-gAuHD4"
bot = Bot(TOKEN)
dp = Dispatcher()

def about_menu_line():
    button = InlineKeyboardButton(text = "Full name", callback_data = "full name")
    button2 = InlineKeyboardButton(text = "Job", callback_data = "job")
    button3 = InlineKeyboardButton(text = "Photo", callback_data = "photo")
    bilol = InlineKeyboardMarkup(
        inline_keyboard = [
            [button],
            [button2],
            [button3]
        ]
    )
    return bilol

def photo_inline():
    button = InlineKeyboardButton(text = "👍 Like", callback_data = "like")
    button2 = InlineKeyboardButton(text = "👎 Dislike", callback_data = "dislike")
    button3 = InlineKeyboardButton(text = "back", callback_data = "back")

    bilol = InlineKeyboardMarkup(
        inline_keyboard = [
            [button, button2],
            [button3]
        ]
    )
    return bilol

@dp.message(CommandStart())
async def hello(message: Message):
    await message.answer(text = f"Assalomu alekum", reply_markup = about_menu_line())

@dp.callback_query()
async def callback(query: CallbackQuery):
    if query.data == "full name":
        await query.message.answer("Safaraliyev Sardor")
    elif query.data == "job":
        await query.message.answer("Python mentor")
    elif query.data == "photo":
        image = FSInputFile("Ustoz.jpg")
        await query.message.answer_photo(image, reply_markup = photo_inline())
    elif query.data == "back":
        await query.message.answer("Orqaga qaytdingiz", reply_markup=about_menu_line())

@dp.message()
async def translate(message: Message):
    a = message.text
    translate = await Translator.translate(a, src='uz', dest='en')
    await message.answer(translate.text)

async def main():
    try:
        await dp.start_polling(bot)
    except Exception as e:
        logging.error(f"Polling failed: {e}")


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())