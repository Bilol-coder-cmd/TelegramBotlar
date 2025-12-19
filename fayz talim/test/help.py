from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

help_router = Router()

@help_router.message(Command("help"))
async def hello(message: Message):
    await message.answer(f"Qanday yordam bera olaman")