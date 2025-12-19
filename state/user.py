import asyncio
import logging
import sys


from aiogram import Dispatcher, Bot
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from aiogram.fsm.state import State, StatesGroup

TOKEN = "8302940749:AAHXYD87MLqPWdk-LqMbHTFjrOxLt0p4BR8"
bot = Bot(TOKEN)
dp = Dispatcher()

class UserState(StatesGroup):
    ism = State()
    nomer = State()
    addres = State()
    muammo = State()

@dp.message(Command("start"))
async def hello(message: Message, state: FSMContext):
    await state.set_state(UserState.ism)
    await message.answer("Ism?")

@dp.message(UserState.ism)
async def get_name(message: Message, state: FSMContext):
    await state.update_data(ism = message.text)
    await state.set_state(UserState.nomer)
    await message.answer("nomer?")

@dp.message(UserState.nomer)
async def get_name(message: Message, state: FSMContext):
    await state.update_data(nomer = message.text)
    await state.set_state(UserState.addres)
    await message.answer("adress?")

@dp.message(UserState.addres)
async def get_name(message: Message, state: FSMContext):
    await state.update_data(addres = message.text)
    await state.set_state(UserState.muammo)
    await message.answer("muammo?")

@dp.message(UserState.muammo)
async def get_name(message: Message, state: FSMContext):
    await state.update_data(muammo = message.text)
    await message.answer("raxmat")

    data = await state.get_data()
    ism = data.get("ism")
    nomer = data.get("nomer")
    addres = data.get("addres")
    muammo = data.get("muammo")

    await message.answer(f"Ismingiz: {ism}\n"
                         f"Nomeringiz: {nomer}\n"
                         f"Addresingiz: {addres}\n"
                         f"Muammoyingiz: {muammo}")

async def main():
    try:
        await dp.start_polling(bot)
    except Exception as e:
        logging.error(f"Polling failed: {e}")


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())

