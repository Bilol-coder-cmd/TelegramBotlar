from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

info_router = Router()

@info_router.message(Command("info"))
async def hello(message: Message):
    await message.answer(f"Nma gapee")

