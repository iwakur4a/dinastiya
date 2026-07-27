from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder


def build_search_movie(tmdb_type, data):
    builder = InlineKeyboardBuilder()

    for movie in data["results"]:
        if tmdb_type == "movie":
            builder.button(text=f"{movie['title']}({movie['release_date']})", callback_data=f"selected_id:{movie['id']}")
        else:
            builder.button(text=f"{movie['name']}({movie['first_air_date']})", callback_data=f"selected_id:{movie['id']}")

    builder.adjust(1)

    return builder.as_markup()


def build_movie_button(movie_db, is_watched):
    builder = InlineKeyboardBuilder()

    for movie in movie_db:
        if movie.is_watched == is_watched:
            builder.button(text=f"{movie.title_name}", callback_data=f"id:{movie.id}")

    builder.adjust(1)

    return builder.as_markup()


def add_to_watched():
    button = [
        [InlineKeyboardButton(text="добавить в просмотренно", callback_data="watched")]
    ]
    keyboard = InlineKeyboardMarkup(inline_keyboard=button)
    return keyboard


def what_search_button():
    buttons = [
        [InlineKeyboardButton(text="фильмы/анимефильмы/мультфильмы", callback_data="movie")],
        [InlineKeyboardButton(text="сериалы/аниме/мультсериалы", callback_data="tv")],
    ]
    keyboard = InlineKeyboardMarkup(inline_keyboard=buttons)
    return keyboard


menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text='поиск')],
        [KeyboardButton(text='в планах')], [KeyboardButton(text='просмотренно')]
    ],
    resize_keyboard=True
)
