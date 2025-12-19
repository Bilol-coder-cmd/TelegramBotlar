import asyncio

from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

API_TOKEN = "8071676624:AAHDzNdzrqa7JKpJnkkIYcgsKkzN-gAuHD4"
bot = Bot(API_TOKEN)
dp = Dispatcher()

images = [
    "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTFYqoKTu_o3Zns2yExbst2Co84Gpc2Q1RJbA&s",
    "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQ1zwhySGCEBxRRFYIcQgvOLOpRGqrT3d7Qng&s",
    "https://letsenhance.io/static/73136da51c245e80edc6ccfe44888a99/396e9/MainBefore.jpg"
]


def nav_keyboard(index: int, total: int):
    buttons = []

    if index > 0:
        buttons.append(InlineKeyboardButton(text="⬅️ Oldingi", callback_data=f"prev_{index}"))
    if index < total - 1:
        buttons.append(InlineKeyboardButton(text="Keyingi ➡️", callback_data=f"next_{index}"))

    return InlineKeyboardMarkup(inline_keyboard=[buttons])


@dp.message(Command("start"))
async def start_cmd(message: types.Message):
    index = 0
    await message.answer_photo(
        photo=images[index],
        caption=f"Rasm {index + 1}/{len(images)}",
        reply_markup=nav_keyboard(index, len(images))
    )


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
            media=images[index],
            caption=f"Rasm {index + 1}/{len(images)}"
        ),
        reply_markup=nav_keyboard(index, len(images))
    )

    await callback.answer()


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())