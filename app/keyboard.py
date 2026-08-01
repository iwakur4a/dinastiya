from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder


# Создаёт основное меню с кнопками поиска, списка в планах и просмотренных.
def build_menu_button():
    buttons = [
        [InlineKeyboardButton(text="поиск🔎", callback_data="search")],
        [InlineKeyboardButton(text="в планах🗓", callback_data="planned")],
        [InlineKeyboardButton(text="просмотренно👀", callback_data="watched")]
    ]
    keyboard = InlineKeyboardMarkup(inline_keyboard=buttons)
    return keyboard


# Формирует список найденных фильмов или сериалов для выбора пользователем.
def build_search_movie(tmdb_type, data):
    builder = InlineKeyboardBuilder()

    for movie in data["results"]:
        if tmdb_type == "movie":
            builder.button(text=f"{movie['title']}({movie['release_date']})",
                           callback_data=f"selected_id:{movie['id']}")
        else:
            builder.button(text=f"{movie['name']}({movie['first_air_date']})",
                           callback_data=f"selected_id:{movie['id']}")

    builder.button(text="назад🔙", callback_data="back_to_what")

    builder.adjust(1)

    return builder.as_markup()


# Создаёт кнопки действий для карточки выбранного элемента.
def movie_details():
    button = [
        [InlineKeyboardButton(text="добавить в списак✅", callback_data="add_to_list", style="success")],
        [InlineKeyboardButton(text="назад🔙", callback_data="back")]
    ]
    keyboard = InlineKeyboardMarkup(inline_keyboard=button)
    return keyboard


# Формирует список элементов из базы в зависимости от статуса просмотра.
def build_movie_button(movie_db, is_watched):
    builder = InlineKeyboardBuilder()

    for movie in movie_db:
        if movie.is_watched == is_watched:
            builder.button(text=f"{movie.title_name}", callback_data=f"id:{movie.id}")

    builder.button(text="меню📑", callback_data="menu")

    builder.adjust(1)

    return builder.as_markup()


# Создаёт кнопки для работы с элементом из списка: отметить как просмотренный или удалить.
def add_to_watched(is_watched):
    button = []

    if is_watched is True:
        button = [
                [InlineKeyboardButton(text="удалить❌", callback_data="delete", style="danger")],
                [InlineKeyboardButton(text="назад🔙", callback_data="back")]
            ]
    else:
        button = [
                [InlineKeyboardButton(text="добавить в просмотренно✅", callback_data="add_to_watched", style="success")],
                [InlineKeyboardButton(text="удалить❌", callback_data="delete", style="danger")],
                [InlineKeyboardButton(text="назад🔙", callback_data="back")]
            ]

    keyboard = InlineKeyboardMarkup(inline_keyboard=button)
    return keyboard


# Создаёт выбор между фильмами и сериалами для поиска.
def what_search_button():
    buttons = [
        [InlineKeyboardButton(text="фильмы/анимефильмы/мультфильмы🎥", callback_data="movie")],
        [InlineKeyboardButton(text="сериалы/аниме/мультсериалы📺", callback_data="tv")],
        [InlineKeyboardButton(text="меню📑", callback_data="menu")]
    ]
    keyboard = InlineKeyboardMarkup(inline_keyboard=buttons)
    return keyboard


# Базовая клавиатура с кнопкой меню для быстрого доступа.
menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text='меню')]
    ],
    resize_keyboard=True,
    one_time_keyboard=False
)
