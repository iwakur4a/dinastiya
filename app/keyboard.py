from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder
import external.movies as mv


def build_search_movie(data):
    builder = InlineKeyboardBuilder()

    for movie in data["results"]:
        builder.button(text=f"{movie['title']}({movie['release_date']})", callback_data=f"selected_id:{movie['id']}")

    builder.adjust(1)

    return builder.as_markup()


def build_movie_button(movie_db):
    builder = InlineKeyboardBuilder()

    for title_name, movie_id in movie_db:
        builder.button(text=f"{title_name}", callback_data=f"id:{movie_id}")

    builder.adjust(1)

    return builder.as_markup()
