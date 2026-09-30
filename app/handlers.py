import asyncio
import random
from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext

import app.keyboard as kb
import app.database.requests as rq
import app.ui as ui
import external.tmdb_api as mv
import form.state as st

router = Router()


# Обрабатывает команду /start и отправляет приветственное сообщение пользователю.
@router.message(Command('start'))
async def get_user_id(message: Message):
    await message.answer("приве", reply_markup=kb.build_menu_button())


# Показывает главное меню пользователю.
@router.message(F.text.lower() == "меню")
@router.message(Command('menu'))
async def build_menu(message: Message):
    await message.answer(text="меню", reply_markup=kb.build_menu_button())


# Запускает процесс поиска, запрашивая у пользователя название фильма или сериала.
@router.callback_query(F.data == "search")
async def name_movie(callback: CallbackQuery, state: FSMContext):
    await callback.message.answer("какое название для поиска")
    await state.set_state(st.Form.name)
    await callback.answer()


# Ищет фильмы или сериалы по названию в TMDB и показывает список результатов.
@router.callback_query(F.data == "movie")
@router.callback_query(F.data == "tv")
async def search_movies(callback: CallbackQuery, state: FSMContext):
    tmdb_type = callback.data
    if tmdb_type in ("movie", "tv"):
        await state.update_data(tmdb_type=tmdb_type)

    data_state = await state.get_data()
    name = data_state.get("name")

    data = await mv.search_movie(data_state["tmdb_type"], name)
    await callback.message.edit_text("чо тут у нас", reply_markup=kb.build_search_movie(data_state["tmdb_type"], data))
    await callback.answer()


# Возвращает пользователя в главное меню.
@router.callback_query(F.data == "menu")
async def back_to_menu(callback: CallbackQuery):
    await callback.message.edit_text("меню", reply_markup=kb.build_menu_button())
    await callback.answer()


@router.callback_query(F.data == "menu_from_search")
async def back_to_menu_from_search(callback: CallbackQuery):
    await callback.message.answer("меню", reply_markup=kb.build_menu_button())
    await callback.answer()


# Показывает подробную информацию о выбранном фильме или сериале и сохраняет его данные в состояние.
@router.callback_query(F.data.startswith("selected_id:"))
async def selected_movie(callback: CallbackQuery, state: FSMContext):
    tmdb_id = int(callback.data.split(":")[1])
    data_state = await state.get_data()
    tmdb_type = data_state.get("tmdb_type")
    movie_detalis = await mv.get_movie(tmdb_type, tmdb_id)

    title_name = movie_detalis.get('title') or movie_detalis.get('name')
    belongs_to_collection = movie_detalis.get('belongs_to_collection')
    year = movie_detalis.get('release_date', None)
    first_air_date = movie_detalis.get('first_air_date', None)
    last_air_date = movie_detalis.get('last_air_date', None)
    number_of_episodes = movie_detalis.get('number_of_episodes', None)
    number_of_seasons = movie_detalis.get('number_of_seasons', None)
    runtime = movie_detalis.get('runtime') or movie_detalis.get('episode_run_time')
    genres = movie_detalis.get('genres', None)
    overview = movie_detalis.get('overview', 'описание отсутствует.')
    vote_average = movie_detalis.get('vote_average', 0.0)
    poster = movie_detalis.get('poster_path', 'none')
    poster_url = f"https://www.themoviedb.org/t/p/w600_and_h900_face{poster}"

    await state.update_data(
        tmdb_id=tmdb_id,
        title_name=title_name,
        tmdb_type=tmdb_type,
        belongs_to_collection=belongs_to_collection,
        year=year,
        first_air_date=first_air_date,
        last_air_date=last_air_date,
        number_of_episodes=number_of_episodes,
        number_of_seasons=number_of_seasons,
        runtime=runtime,
        genres=genres,
        overview=overview,
        vote_average=vote_average,
        poster_url=poster_url
                )

    if tmdb_type == "movie":
        await callback.message.answer_photo(photo=poster_url,
                                            caption=ui.movie_details(
                                                title_name, year, vote_average, runtime, genres, overview),
                                            parse_mode="HTML",
                                            reply_markup=kb.movie_details())
    else:
        await callback.message.answer_photo(photo=poster_url,
                                            caption=ui.tvshow_details(
                                                title_name, first_air_date, last_air_date, number_of_episodes, number_of_seasons, runtime, vote_average, genres, overview),
                                            parse_mode="HTML",
                                            reply_markup=kb.movie_details())

    await callback.answer()


@router.callback_query(F.data == "random")
async def random_movie(callback: CallbackQuery):
    await callback.message.edit_text("чо имена", reply_markup=kb.what_random_button())
    await callback.answer()


@router.callback_query(F.data == "random_movie")
@router.callback_query(F.data == "random_tv")
async def get_genre_for_random(callback: CallbackQuery, state: FSMContext):
    tmdb_type = callback.data.split('_')[1]
    if tmdb_type in ("movie", "tv"):
        await state.update_data(tmdb_type=tmdb_type)
    data_state = await state.get_data()

    data = await mv.get_genre(tmdb_type)

    await callback.message.edit_text("какой жанр", reply_markup=kb.what_genre_for_random(data))
    await callback.answer()


@router.callback_query(F.data.startswith("genre_id:"))
async def random_movies(callback: CallbackQuery, state: FSMContext):
    genre_id = int(callback.data.split(":")[1])
    data_state = await state.get_data()
    tmdb_type = data_state.get("tmdb_type", "movie")

    movie = await mv.get_random_movie(tmdb_type, genre_id)

    random_movie_select = random.choice(movie['results'])
    random_movie_id = random_movie_select.get("id")

    updated_callback = callback.model_copy(update={
        "data": f"selected_id:{random_movie_id}"
    })

    await selected_movie(callback=updated_callback, state=state)


# Возвращает пользователя к списку найденных результатов.
@router.callback_query(F.data == "back")
async def back_to_movies(callback: CallbackQuery):
    await callback.message.delete()

    await callback.answer()


# Добавляет выбранный фильм или сериал в список сохранённых элементов.
@router.callback_query(F.data == "add_to_list")
async def add_to_list(callback: CallbackQuery, state: FSMContext):
    data_state = await state.get_data()
    tmdb_id = data_state.get("tmdb_id")
    title_name = data_state.get("title_name")
    tmdb_type = data_state.get("tmdb_type")
    belongs_to_collection = data_state.get("belongs_to_collection")
    year = data_state.get("year")
    first_air_date = data_state.get("first_air_date")
    last_air_date = data_state.get("last_air_date")
    number_of_episodes = data_state.get("number_of_episodes")
    number_of_seasons = data_state.get("number_of_seasons")
    runtime = data_state.get('runtime')
    genres = data_state.get("genres")
    overview = data_state.get("overview")
    vote_average = data_state.get("vote_average")
    poster_url = data_state.get("poster_url")

    await rq.add_movie(
        tmdb_id,
        title_name,
        tmdb_type,
        belongs_to_collection,
        year,
        first_air_date,
        last_air_date,
        number_of_episodes,
        number_of_seasons,
        runtime,
        genres,
        overview,
        vote_average,
        poster_url,
    )
    await callback.message.answer(f"{title_name} сохранен")
    await callback.answer()


# Показывает список элементов, которые ещё не отмечены как просмотренные.
@router.callback_query(F.data == "planned")
async def show_movie(callback: CallbackQuery, state: FSMContext):
    all_movies = await rq.get_movies()
    is_watched = False
    await state.update_data(is_watched=is_watched)
    await callback.message.edit_text("списак", reply_markup=kb.build_movie_button(all_movies, is_watched))
    await callback.answer()


# Показывает список уже просмотренных элементов.
@router.callback_query(F.data == "watched")
async def show_watched_movie(callback: CallbackQuery, state: FSMContext):
    all_movies = await rq.get_movies()
    is_watched = True
    await state.update_data(is_watched=is_watched)
    await callback.message.edit_text("вот", reply_markup=kb.build_movie_button(all_movies, is_watched))
    await callback.answer()


@router.callback_query(F.data.startswith("collection:"))
async def info_collection(callback: CallbackQuery, state: FSMContext):
    collection_key = callback.data.split(":", 1)[1]

    data = await state.get_data()
    is_watched = data.get("is_watched")

    all_movies = await rq.get_movies()
    parts = [
        movie for movie in all_movies
        if movie.belongs_to_collection
        and (
            str(movie.belongs_to_collection.get("id")) == str(collection_key)
        )
    ]

    await callback.message.edit_text(
        "части коллекции",
        reply_markup=kb.build_collection_items_button(parts, is_watched)
    )
    await callback.answer()


# Показывает подробности по конкретному элементу из списка.
@router.callback_query(F.data.startswith("id:"))
async def info_movie(callback: CallbackQuery, state: FSMContext):
    movie_id = int(callback.data.split(":")[1])
    await state.update_data(id=movie_id)

    data = await state.get_data()
    is_watched = data.get("is_watched", False)

    in_playlist = await rq.movie_in_playlist(movie_id)

    movie_detail = await rq.get_movie_details(movie_id)
    tmdb_type = movie_detail.tmdb_type
    poster_url = movie_detail.poster_url

    if tmdb_type == "movie":
        caption_text = ui.movie_details(
            title_name=movie_detail.title_name,
            year=movie_detail.year,
            vote_average=movie_detail.vote_average,
            runtime=movie_detail.runtime,
            genres=movie_detail.genres,
            overview=movie_detail.overview
        )
    else:
        caption_text = ui.tvshow_details(
            title_name=movie_detail.title_name,
            first_air_date=movie_detail.first_air_date,
            last_air_date=movie_detail.last_air_date,
            number_of_episodes=movie_detail.number_of_episodes,
            number_of_seasons=movie_detail.number_of_seasons,
            runtime=movie_detail.runtime,
            vote_average=movie_detail.vote_average,
            genres=movie_detail.genres,
            overview=movie_detail.overview
        )
    await callback.message.answer_photo(
        photo=poster_url,
        caption=caption_text[:1024],
        parse_mode="HTML",
        reply_markup=kb.add_to_watched(is_watched, in_playlist)
    )
    await callback.answer()


@router.callback_query(F.data == "back_to_list")
async def back_to_saved_list(callback: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    is_watched = data.get("is_watched", False)

    all_movies = await rq.get_movies()
    await callback.message.edit_text(
        "списак" if not is_watched else "вот",
        reply_markup=kb.build_movie_button(all_movies, is_watched)
    )
    await callback.answer()


# Отмечает элемент как просмотренный.
@router.callback_query(F.data == "add_to_watched")
async def add_to_watched(callback: CallbackQuery, state: FSMContext):
    data_state = await state.get_data()
    movie_id = data_state.get("id")

    await rq.watched_is_true(movie_id)

    await callback.message.answer("добавлно")
    await callback.answer()


# Удаляет элемент из списка сохранённых.
@router.callback_query(F.data == "delete")
async def delete_from_list(callback: CallbackQuery, state: FSMContext):
    data_state = await state.get_data()
    movie_id = data_state.get("id")

    await rq.delete_from_db(movie_id)
    await callback.message.delete()

    await callback.message.answer("удалено")
    await callback.answer()


@router.callback_query(F.data == "playlist")
async def show_playlists(callback: CallbackQuery):
    data = await rq.get_playlists()

    await callback.message.edit_text("плейлисты", reply_markup=kb.build_playlists_buttons(data))
    await callback.answer()


@router.callback_query(F.data == "create_playlist")
async def create_playlist(callback: CallbackQuery, state: FSMContext):
    await callback.message.answer("какое название для плейлиста")
    await state.set_state(st.Form.playlist_name)
    await callback.answer()


@router.callback_query(F.data == "add_to_playlist")
async def add_to_playlist(callback: CallbackQuery):
    data = await rq.get_playlists()
    await callback.message.answer("плейлисты", reply_markup=kb.build_playlist_for_add(data))
    await callback.answer()


@router.callback_query(F.data == "delete_from_playlist")
async def delete_from_playlist(callback: CallbackQuery):
    data = await rq.get_playlists()
    await callback.message.answer("плейлисты", reply_markup=kb.build_playlist_for_delete(data))
    await callback.answer()


@router.callback_query(F.data.startswith("playlist_add_id:"))
async def add_movie_to_playlist(callback: CallbackQuery, state: FSMContext):
    playlist_id = int(callback.data.split(":")[1])
    data_state = await state.get_data()
    movie_id = data_state.get("id")

    await callback.message.answer("добавлено")
    await rq.add_movie_to_playlist(playlist_id, movie_id)
    await callback.answer()


@router.callback_query(F.data.startswith("playlist_delete_id:"))
async def delete_movie_from_playlist(callback: CallbackQuery, state: FSMContext):
    playlist_id = int(callback.data.split(":")[1])
    data_state = await state.get_data()
    movie_id = data_state.get("id")

    await callback.message.answer("удалено")
    await rq.remove_movie_from_playlist(playlist_id, movie_id)
    await callback.answer()


@router.callback_query(F.data.startswith("playlist_id:"))
async def show_movie_in_playlist(callback: CallbackQuery):
    playlist_id = int(callback.data.split(":")[1])
    data = await rq.get_playlist_movies(playlist_id)
    name = await rq.get_playlist_name(playlist_id)

    await callback.message.edit_text(name, reply_markup=kb.build_movie_in_playlist_button(data, playlist_id))
    await callback.answer()


@router.callback_query(F.data.startswith("delete_playlist:"))
async def delete_this_playlist(callback: CallbackQuery):
    playlist_id = int(callback.data.split(":")[1])
    await rq.remove_playlist(playlist_id)
    await callback.message.answer("плейлист удален")
    data = await rq.get_playlists()

    await callback.message.answer("плейлисты", reply_markup=kb.build_playlists_buttons(data))


# Сохраняет имя пользователя для последующего поиска.
@router.message(st.Form.name, F.text)
async def name_for_search(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer("чо имена", reply_markup=kb.what_search_button())


@router.message(st.Form.playlist_name, F.text)
async def name_for_playlist(message: Message, state: FSMContext):
    await state.update_data(playlist_name=message.text)
    await rq.create_playlist(message.text)
    await message.answer("плейлист создан")
    data = await rq.get_playlists()

    await message.answer("плейлисты", reply_markup=kb.build_playlists_buttons(data))


@router.callback_query(F.data == "back_to_what")
async def back_to_what_search(callback: CallbackQuery):
    await callback.message.edit_text("чо имена", reply_markup=kb.what_search_button())
    await callback.answer()


# Обрабатывает все остальные сообщения, которые не попали в другие обработчики.
@router.message()
async def any_message(message: Message):
    print(message.text)
