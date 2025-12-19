import asyncio
import logging
import os
import sys


from aiogram import Dispatcher, Bot, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, FSInputFile, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from dotenv import load_dotenv
from help import help_router
from info import info_router

load_dotenv()

TOKEN = os.getenv("TOKEN")
bot = Bot(token = TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def main(message: Message):
    await message.answer(f"Hello {message.from_user.first_name}!")


async def main():
    try:
        await dp.start_polling(bot)
    except Exception as e:
        logging.error(f"Polling failed: {e}")


if __name__ == '__main__':
    dp.include_router(info_router)
    dp.include_router(help_router)
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())