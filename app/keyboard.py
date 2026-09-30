from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder


# Создаёт основное меню с кнопками поиска, списка в планах и просмотренных.
def build_menu_button():
    buttons = [
        [InlineKeyboardButton(text="поиск🔎", callback_data="search"),
         InlineKeyboardButton(text="рандом🎲", callback_data="random")],
        [InlineKeyboardButton(text="в планах🗓", callback_data="planned"),
         InlineKeyboardButton(text="просмотренно👀", callback_data="watched")],
        [InlineKeyboardButton(text="плейлисты📋", callback_data="playlist")]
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

    seen_collections = set()

    for movie in movie_db:
        collection = movie.belongs_to_collection
        if movie.is_watched == is_watched:
            if collection is None:
                builder.button(text=f"{movie.title_name}", callback_data=f"id:{movie.id}")
            else:
                key = collection.get('id')
                if key in seen_collections:
                    continue

                seen_collections.add(key)
                label = collection.get('name')
                builder.button(
                    text=label,
                    callback_data=f"collection:{key}"
                )

    builder.button(text="меню📑", callback_data="menu")

    builder.adjust(1)

    return builder.as_markup()


def build_collection_items_button(items, is_watched):
    builder = InlineKeyboardBuilder()

    for movie in items:
        if movie.is_watched == is_watched:
            builder.button(
                text=movie.title_name,
                callback_data=f"id:{movie.id}"
            )
    builder.button(text="назад🔙", callback_data="back_to_list")
    builder.adjust(1)

    return builder.as_markup()


# Создаёт кнопки для работы с элементом из списка: отметить как просмотренный или удалить.
def add_to_watched(is_watched, in_playlist):
    button = []

    if is_watched is True:
        if in_playlist is False:
            button = [
                    [InlineKeyboardButton(text="удалить❌", callback_data="delete", style="danger")],
                    [InlineKeyboardButton(text="добавить в плейлист", callback_data="add_to_playlist", style="success")],
                    [InlineKeyboardButton(text="назад🔙", callback_data="back")]
                ]
        else:
            button = [
                    [InlineKeyboardButton(text="удалить❌", callback_data="delete", style="danger")],
                    [InlineKeyboardButton(text="удалить из плейлиста", callback_data="delete_from_playlist", style="danger")],
                    [InlineKeyboardButton(text="назад🔙", callback_data="back")]
                ]
    else:
        if in_playlist is False:
            button = [
                    [InlineKeyboardButton(text="добавить в просмотренно✅", callback_data="add_to_watched", style="success")],
                    [InlineKeyboardButton(text="добавить в плейлист", callback_data="add_to_playlist", style="success")],
                    [InlineKeyboardButton(text="удалить❌", callback_data="delete", style="danger")],
                    [InlineKeyboardButton(text="назад🔙", callback_data="back")]
                ]
        else:
            button = [
                    [InlineKeyboardButton(text="добавить в просмотренно✅", callback_data="add_to_watched", style="success")],
                    [InlineKeyboardButton(text="удалить из плейлиста", callback_data="delete_from_playlist", style="danger")],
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
        [InlineKeyboardButton(text="меню📑", callback_data="menu_from_search")]
    ]
    keyboard = InlineKeyboardMarkup(inline_keyboard=buttons)
    return keyboard


def what_random_button():
    buttons = [
        [InlineKeyboardButton(text="фильмы/анимефильмы/мультфильмы🎥", callback_data="random_movie")],
        [InlineKeyboardButton(text="сериалы/аниме/мультсериалы📺", callback_data="random_tv")],
        [InlineKeyboardButton(text="меню📑", callback_data="menu_from_search")]
    ]
    keyboard = InlineKeyboardMarkup(inline_keyboard=buttons)
    return keyboard


def what_genre_for_random(data):
    builder = InlineKeyboardBuilder()

    for g in data['genres']:
        genre_id = g["id"]
        genre_name = g["name"]
        builder.button(text=genre_name, callback_data=f"genre_id: {genre_id}")

    builder.adjust(2)

    builder.button(text="назад🔙", callback_data="random")

    return builder.as_markup()


def build_playlists_buttons(data):
    builder = InlineKeyboardBuilder()

    for playlist in data:
        builder.button(text=f"{playlist.name}", callback_data=f"playlist_id:{playlist.id}")

    builder.adjust(1)

    builder.button(text="создать плейлист📝", callback_data="create_playlist")
    builder.button(text="меню📑", callback_data="menu")

    return builder.as_markup()


def build_playlist_for_add(data):
    builder = InlineKeyboardBuilder()

    for playlist in data:
        builder.button(text=f"{playlist.name}", callback_data=f"playlist_add_id:{playlist.id}")

    builder.adjust(2)

    builder.button(text="меню📑", callback_data="menu")

    return builder.as_markup()


def build_playlist_for_delete(data):
    builder = InlineKeyboardBuilder()

    for playlist in data:
        builder.button(text=f"{playlist.name}", callback_data=f"playlist_delete_id:{playlist.id}")

    builder.adjust(2)

    builder.button(text="меню📑", callback_data="menu")

    return builder.as_markup()


def build_movie_in_playlist_button(data, playlist_id):
    builder = InlineKeyboardBuilder()

    for movie in data:
        builder.button(text=f"{movie.title_name}",
                       callback_data=f"id:{movie.id}")

    builder.button(text="удалить плейлист", callback_data=f"delete_playlist:{playlist_id}")
    builder.button(text="назад🔙", callback_data="playlist")

    builder.adjust(1)

    return builder.as_markup()


# Базовая клавиатура с кнопкой меню для быстрого доступа.
menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text='меню')]
    ],
    resize_keyboard=True,
    one_time_keyboard=False
)
