from aiogram.fsm.state import State, StatesGroup


class Form(StatesGroup):
    name = State()
    tmdb_type = State()
    id = State()