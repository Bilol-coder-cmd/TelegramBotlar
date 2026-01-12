import asyncio
import logging
import qrcode
from io import BytesIO

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import  Message, CallbackQuery, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, BufferedInputFile

from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

from ob_havo import weather_router      
from downloader import router            

TOKEN = "8484360300:AAG0PN_phjfe6CT-74sx3JUQTwZzQYv6j0M"
CHANNEL_USERNAME = "@bilol_avliyo"

bot = Bot(TOKEN)
dp = Dispatcher()


def subscribe_keyboard():
    kb = InlineKeyboardBuilder()
    kb.button(text="📢 Kanal", url=f"https://t.me/{CHANNEL_USERNAME.strip('@')}")
    kb.button(text="✅ Tekshiruv", callback_data="check")
    kb.adjust(1)
    return kb.as_markup()

async def check_sub(bot, user_id):
    try:
        member = await bot.get_chat_member(CHANNEL_USERNAME, user_id)
        return member.status in ["member", "administrator", "creator"]
    except:
        return False


main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Ob-havo")],
        [KeyboardButton(text="Video yuklash")],
        [KeyboardButton(text="QR Code")]
    ],
    resize_keyboard=True
)

@dp.message(CommandStart())
async def start(message: Message):
    if await check_sub(bot, message.from_user.id):
        await message.answer("Assalomu alekum", reply_markup=main_menu)
    else:
        await message.answer(
            "❌ Botdan foydalanish uchun kanalga obuna bo'ling",
            reply_markup=subscribe_keyboard()
        )

@dp.callback_query(F.data == "check")
async def check(callback: CallbackQuery):
    if await check_sub(bot, callback.from_user.id):
        await callback.message.answer("✅ Obuna tasdiqlandi", reply_markup=main_menu)
        await callback.answer()
    else:
        await callback.answer("Obuna yo'q ❌", show_alert=True)


class QRState(StatesGroup):
    text = State()

@dp.message(F.text == "QR Code")
async def qr_start(message: Message, state: FSMContext):
    await message.answer("Matn yoki havola jonating")
    await state.set_state(QRState.text)

@dp.message(QRState.text)
async def qr_make(message: Message, state: FSMContext):
    img = qrcode.make(message.text)
    bio = BytesIO()
    img.save(bio, format="PNG")
    bio.seek(0)

    await message.answer_photo(
        BufferedInputFile(bio.read(), "qr.png"),
        caption="✅ Qr Code tayyor"
    )
    await state.clear()

async def main():
    logging.basicConfig(level=logging.INFO)
    dp.include_router(weather_router)
    dp.include_router(router)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())