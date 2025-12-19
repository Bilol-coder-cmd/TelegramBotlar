import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher
from aiogram.types import Message
from googletrans import Translator

TOKEN = "8071676624:AAETz5zk5SA39ltId3oRs2Zirk-61Oo4bIU"
bot = Bot(token=TOKEN)
dp = Dispatcher()
translator = Translator()


@dp.message()
async def translate(message: Message):
    a = message.text
    translate = await translator.translate(a, src='ar', dest='uz')
    await message.answer(translate.text)


async def main():
    try:
        await dp.start_polling(bot)
    except Exception as e:
        logging.error(e)


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())