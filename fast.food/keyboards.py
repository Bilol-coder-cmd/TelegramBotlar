import asyncio
import logging
import os
import sys


from aiogram import Dispatcher, Bot, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, FSInputFile, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from dotenv import load_dotenv

load_dotenv()
from keyboards import *

TOKEN = os.getenv("TOKEN")
bot = Bot(token = TOKEN)
dp = Dispatcher()