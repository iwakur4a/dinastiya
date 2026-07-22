from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder
import external.tmdb_api as mv


def build_search_movie(data):
    builder = InlineKeyboardBuilder()

    for movie in data["results"]:
        builder.button(text=f"{movie['title']}({movie['release_date']})", callback_data=f"movie_id:{movie['id']}")

    builder.adjust(1)

    return builder.as_markup()


def build_movie_button(movie_db):
    builder = InlineKeyboardBuilder()

    for title_name, movie_id in movie_db:
        builder.button(text=f"{title_name}", callback_data=f"id:{movie_id}")

    builder.adjust(1)

    return builder.as_markup()


def build_search_tvshow(data):
    builder = InlineKeyboardBuilder()

    for tvshow in data["results"]:
        builder.button(text=f"{tvshow['name']}({tvshow['first_air_date']})", callback_data=f"tvshow_id:{tvshow['id']}")

    builder.adjust(1)

    return builder.as_markup()


def build_tvshow_button(tvshow_db):
    builder = InlineKeyboardBuilder()

    for name, tvshow_id in tvshow_db:
        builder.button(text=f"{name}", callback_data=f"tvid:{tvshow_id}")

    builder.adjust(1)

    return builder.as_markup()