from aiogram.fsm.state import State, StatesGroup

class VideoState(StatesGroup):
    waiting_for_link = State()

class WeatherState(StatesGroup):
    waiting_for_city = State()