from aiogram.fsm.state import State, StatesGroup


# Хранит основные состояния для процесса поиска и выбора элемента.
class Form(StatesGroup):
    name = State()
    tmdb_type = State()
    id = State()
    is_watched = State()
    playlist_name = State()


# Хранит данные о фильме или сериале в процессе работы с состоянием.
class Movie(StatesGroup):
    tmdb_id = State()
    title_name = State()
    tmdb_type = State()
    year = State()
    first_air_date = State()
    last_air_date = State()
    number_of_episodes = State()
    number_of_seasons = State()
    runtime = State()
    genres = State()
    overview = State()
    vote_average = State()
    poster_url = State()
