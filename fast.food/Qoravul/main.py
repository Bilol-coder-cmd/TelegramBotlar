import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

TOKEN = "8238265509:AAGgUHKOwJWQB58CFdws7dLbx_beW6R2K-0"
CHANNEL_USERNAME = "@fayztalim_uz"
CHANNEL_USERNAME2 = "@bilol_avliyo"

bot = Bot(token=TOKEN)
dp = Dispatcher()

def subscribe_keyboard():
    a = InlineKeyboardBuilder()
    a.row(
        InlineKeyboardButton(
            text="📢 Telegram kanal",
            url=f"https://t.me/{CHANNEL_USERNAME.strip('@')}"
        )
    )
    a.row(
        InlineKeyboardButton(
            text="📱 Telegram kanal",
            url=f"https://t.me/{CHANNEL_USERNAME2.strip('@')}"
        )
    )
    a.row(
        InlineKeyboardButton(
            text="🖥 YouTube",
            url="https://www.youtube.com/@fayztalim"
        )
    )
    a.row(
        InlineKeyboardButton(
            text="📱 Instagram",
            url="https://www.instagram.com/fayz_talim/"
        )
    )
    a.row(
        InlineKeyboardButton(
            text="✅ Tekshiruv",
            callback_data="tekshiruv"
        )
    )
    return a.as_markup()

async def check_subscription(bot: Bot, user_id: int):
    try:
        member = await bot.get_chat_member(
            chat_id=CHANNEL_USERNAME,
            user_id=user_id
        )
        return member.status in ["member", "administrator", "creator"]
    except:
        return False

@dp.message(CommandStart())
async def start_handler(message: Message):
    user_id = message.from_user.id
    is_subscribed = await check_subscription(bot, user_id)

    if is_subscribed:
        await message.answer("✅ Botdan foydalanishingiz mumkin!")
    else:
        await message.answer(
            "❌ Botdan foydalanish uchun avval kanalga obuna bo'ling",
            reply_markup=subscribe_keyboard()
        )


@dp.message(Command("help"))
async def help_handler(message: Message):
    await message.answer("Yordam kerakmi?")

@dp.callback_query(F.data == "tekshiruv")
async def check_callback(callback: CallbackQuery):
    user_id = callback.from_user.id
    is_subscribed = await check_subscription(callback.bot, user_id)

    if is_subscribed:
        await callback.message.edit_text("✅ Obuna tasdiqlandi!")
    else:
        await callback.answer(
            "❌ Siz hali obuna bo'lmadingiz",
            show_alert=True
        )

bad_words = ["ahmoq", "jinni", "mol"]

@dp.message(lambda msg: msg.text and any(w in msg.text.lower() for w in bad_words))
async def bad_word_handler(message: Message):
    await message.delete()
    await message.answer(
        f"{message.from_user.mention_html()} ❗ so'kinmang",
        parse_mode="HTML"
    )

links = ["https://", "t.me/"]

@dp.message(lambda msg: msg.text and any(w in msg.text.lower() for w in links))
async def link_handler(message: Message):
    await message.delete()
    await message.answer(
        f"{message.from_user.mention_html()} ❗ havola tashlamang",
        parse_mode="HTML"
    )

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())
