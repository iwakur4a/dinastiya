from aiogram.fsm.state import State, StatesGroup


class Form(StatesGroup):
    name = State()
    tmdb_type = State()
    id = State()


class Movie(StatesGroup):
    tmdb_id = State()
    title_name = State()
    tmdb_type = State()
    year = State()
    first_air_date = State()
    last_air_date = State()
    number_of_episodes = State()
    number_of_seasons = State()
    overview = State()
    vote_average = State()
    poster_url = State()
