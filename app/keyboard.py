from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder


def build_menu_button():
    buttons = [
        [InlineKeyboardButton(text="поиск", callback_data="search")],
        [InlineKeyboardButton(text="в планах", callback_data="planned")],
        [InlineKeyboardButton(text="просмотренно", callback_data="watched")]
    ]
    keyboard = InlineKeyboardMarkup(inline_keyboard=buttons)
    return keyboard


def build_search_movie(tmdb_type, data):
    builder = InlineKeyboardBuilder()

    for movie in data["results"]:
        if tmdb_type == "movie":
            builder.button(text=f"{movie['title']}({movie['release_date']})",
                           callback_data=f"selected_id:{movie['id']}")
        else:
            builder.button(text=f"{movie['name']}({movie['first_air_date']})",
                           callback_data=f"selected_id:{movie['id']}")

    builder.button(text="👀в меню", callback_data="menu")

    builder.adjust(1)

    return builder.as_markup()


def movie_details():
    button = [
        [InlineKeyboardButton(text="добавить в списак", callback_data="add_to_list")],
        [InlineKeyboardButton(text="назад", callback_data="back")]
    ]
    keyboard = InlineKeyboardMarkup(inline_keyboard=button)
    return keyboard


def build_movie_button(movie_db, is_watched):
    builder = InlineKeyboardBuilder()

    for movie in movie_db:
        if movie.is_watched == is_watched:
            builder.button(text=f"{movie.title_name}", callback_data=f"id:{movie.id}")

    builder.adjust(1)

    return builder.as_markup()


def add_to_watched():
    button = [
        [InlineKeyboardButton(text="добавить в просмотренно", callback_data="add_to_watched")],
        [InlineKeyboardButton(text="удалить", callback_data="delete")]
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
        [KeyboardButton(text='меню')]
    ],
    resize_keyboard=True,
    one_time_keyboard=False
)
