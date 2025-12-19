import asyncio
import logging
import sys


from aiogram import Dispatcher, Bot, types, F
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, FSInputFile, ReplyKeyboardMarkup, KeyboardButton
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.fsm.state import State, StatesGroup

TOKEN = "8507769321:AAF-feV6hoTjfsbkXtHLkC48y33NFJ_7D5g"
bot = Bot(TOKEN)
dp = Dispatcher()

class UserState(StatesGroup):
    ism = State()
    nomer = State()
    addres = State()
    buyurtma = State()
    shikoyat = State()

a = ReplyKeyboardMarkup(
    keyboard = [
        [KeyboardButton(text = "About")],
        [KeyboardButton(text = "Menu")],
        [KeyboardButton(text = "Location")],
        [KeyboardButton(text = "Shikoyat")]
    ]
)

b = ReplyKeyboardMarkup(
    keyboard = [
        [KeyboardButton(text = "Lavash")],
        [KeyboardButton(text = "Hot-dog")],
        [KeyboardButton(text = "Burger")],
        [KeyboardButton(text = "Back")]
    ]
)

burger = [
    FSInputFile("Burger1.jpeg"),
    FSInputFile("Burger2.jpeg"),
    FSInputFile("Burger3.jpeg")
]

lavash = [
    FSInputFile("lavash1.png"),
    FSInputFile("lavash2.png"),
    FSInputFile("lavash3.png")
]

hotdog = [
    FSInputFile("hotdog1.png"),
    FSInputFile("hotdog2.png"),
    FSInputFile("hotdog3.png")
]

@dp.message(Command("Shikoyat"))
async def hello(message: Message):
    await message.answer("Salom")

@dp.message(F.text == ("Shikoyat"))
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
    await state.update_data(nomer = message.text)
    await state.set_state(UserState.buyurtma)
    await message.answer("adress?")

@dp.message(UserState.buyurtma)
async def get_name(message: Message, state: FSMContext):
    await state.update_data(addres = message.text)
    await state.set_state(UserState.shikoyat)
    await message.answer("shikoyat?")

@dp.message(UserState.shikoyat)
async def get_name(message: Message, state: FSMContext):
    await state.update_data(shikoyat = message.text)
    await message.answer("raxmat")

    data = await state.get_data()
    ism = data.get("ism")
    nomer = data.get("nomer")
    addres = data.get("addres")
    buyurtma = data.get("buyurtma")
    shikoyat= data.get("shikoyat")

    await message.answer(f"Ismingiz: {ism}\n"
                         f"Nomeringiz: {nomer}\n"
                         f"Addresingiz: {addres}\n"
                         f"Buyurtmangiz: {buyurtma}\n"
                         f"Shikoyatingiz: {shikoyat}")
    
def nav_keyboard(index: int, total: int):
    buttons = []

    if index > 0:
        buttons.append(InlineKeyboardButton(text="⬅️ Oldingi", callback_data=f"prev_{index}"))
    if index < total - 1:
        buttons.append(InlineKeyboardButton(text="Keyingi ➡️", callback_data=f"next_{index}"))

    return InlineKeyboardMarkup(inline_keyboard=[buttons])


@dp.message(F.text == "Burger")
async def start_cmd(message: types.Message):
    index = 0
    await message.answer_photo(
        photo=burger[index],
        caption=f"Rasm {index + 1}/{len(burger)}",
        reply_markup=nav_keyboard(index, len(burger))
    )

@dp.message(F.text == "Lavash")
async def start_cmd(message: types.Message):
    index = 0
    await message.answer_photo(
        photo=lavash[index],
        caption=f"Rasm {index + 1}/{len(lavash)}",
        reply_markup=nav_keyboard(index, len(lavash))
    )

@dp.message(F.text == "Hot-dog")
async def start_cmd(message: types.Message):
    index = 0
    await message.answer_photo(
        photo=hotdog[index],
        caption=f"Rasm {index + 1}/{len(hotdog)}",
        reply_markup=nav_keyboard(index, len(hotdog))
    )

@dp.message(F.text == "Location")
async def location(message: Message):
    await message.answer_location(
        latitude=41.297718,
        longitude=69.17483
    )

@dp.message(F.text == "About")
async def first_lesson(message: Message):
    await message.answer("Bu bot 2025-yilda ochilgan va bu bot Fast-Food buyurtma berishingiz uchun tayyorlangan")

@dp.callback_query()
async def paginate(callback: types.CallbackQuery):
    data = callback.data

    if data.startswith("next_"):
        index = int(data.split("_")[1]) + 1
    elif data.startswith("prev_"):
        index = int(data.split("_")[1]) - 1
    else:
        return await callback.answer()

    await callback.message.edit_media(
        types.InputMediaPhoto(
            media=burger[index],
            caption=f"Rasm {index + 1}/{len(burger)}"
        ),
        reply_markup=nav_keyboard(index, len(burger))
    )

    await callback.answer()

@dp.callback_query()
async def paginate(callback: types.CallbackQuery):
    data = callback.data

    if data.startswith("next_"):
        index = int(data.split("_")[1]) + 1
    elif data.startswith("prev_"):
        index = int(data.split("_")[1]) - 1
    else:
        return await callback.answer()

    await callback.message.edit_media(
        types.InputMediaPhoto(
            media=lavash[index],
            caption=f"Rasm {index + 1}/{len(lavash)}"
        ),
        reply_markup=nav_keyboard(index, len(lavash))
    )

    await callback.answer()

@dp.callback_query()
async def paginate(callback: types.CallbackQuery):
    data = callback.data

    if data.startswith("next_"):
        index = int(data.split("_")[1]) + 1
    elif data.startswith("prev_"):
        index = int(data.split("_")[1]) - 1
    else:
        return await callback.answer()

    await callback.message.edit_media(
        types.InputMediaPhoto(
            media=hotdog[index],
            caption=f"Rasm {index + 1}/{len(hotdog)}"
        ),
        reply_markup=nav_keyboard(index, len(hotdog))
    )

    await callback.answer()

@dp.message(CommandStart())
async def first_lesson(message: Message):
    await message.answer("Assalomu alekum", reply_markup=a)

@dp.message(F.text == "Menu")
async def first_lesson(message: Message):
    await message.answer("Ma'lumot:",reply_markup=b)

@dp.message(F.text == "Back")
async def back_handler(message: Message):
    await message.answer("Bosh menyuga qaytdingiz!", reply_markup=a)

async def main():
    try:
        await dp.start_polling(bot)
    except Exception as e:
        logging.error(f"Polling failed: {e}")
        
if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())