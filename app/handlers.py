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


@router.message(Command('start'))
async def get_user_id(message: Message):
    await message.answer("коч", reply_markup=kb.menu)


@router.message(F.text.lower() == "меню")
@router.message(Command('menu'))
async def build_menu(message: Message):
    await message.answer(text="меню", reply_markup=kb.build_menu_button())


@router.callback_query(F.data == "search")
async def name_movie(callback: CallbackQuery, state: FSMContext):
    await callback.message.answer("какое название")
    await state.set_state(st.Form.name)
    await callback.answer()


@router.callback_query(F.data == "movie")
@router.callback_query(F.data == "tv")
async def search_movies(callback: CallbackQuery, state: FSMContext):
    tmdb_type = callback.data
    if tmdb_type in ("movie", "tv"):
        await state.update_data(tmdb_type=tmdb_type)

    data_state = await state.get_data()
    name = data_state["name"]

    data = await mv.search_movie(data_state["tmdb_type"], name)
    await callback.message.answer("чо тут у нас", reply_markup=kb.build_search_movie(data_state["tmdb_type"], data))
    await callback.answer()


@router.callback_query(F.data == "menu")
async def back_to_menu(callback: CallbackQuery):
    await callback.message.answer("меню", reply_markup=kb.build_menu_button())
    await callback.answer()


@router.callback_query(F.data.startswith("selected_id:"))
async def selected_movie(callback: CallbackQuery, state: FSMContext):
    tmdb_id = int(callback.data.split(":")[1])
    data_state = await state.get_data()
    tmdb_type = data_state["tmdb_type"]
    movie_detalis = await mv.get_movie(tmdb_type, tmdb_id)

    title_name = movie_detalis.get('title') or movie_detalis.get('name')
    year = movie_detalis.get('release_date', None)
    first_air_date = movie_detalis.get('first_air_date', None)
    last_air_date = movie_detalis.get('last_air_date', None)
    number_of_episodes = movie_detalis.get('number_of_episodes', None)
    number_of_seasons = movie_detalis.get('number_of_seasons', None)
    overview = movie_detalis.get('overview', 'описание отсутствует.')
    vote_average = movie_detalis.get('vote_average', 0.0)
    poster = movie_detalis.get('poster_path', 'none')
    poster_url = f"https://www.themoviedb.org/t/p/w600_and_h900_face{poster}"

    await state.update_data(
        tmdb_id=tmdb_id,
        title_name=title_name,
        tmdb_type=tmdb_type,
        year=year,
        first_air_date=first_air_date,
        last_air_date=last_air_date,
        number_of_episodes=number_of_episodes,
        number_of_seasons=number_of_seasons,
        overview=overview,
        vote_average=vote_average,
        poster_url=poster_url
                )

    if tmdb_type == "movie":
        await callback.message.answer_photo(photo=poster_url,
                                            caption=ui.movie_details(
                                                title_name, year, vote_average, overview),
                                            parse_mode="HTML",
                                            reply_markup=kb.movie_details())
    else:
        await callback.message.answer_photo(photo=poster_url,
                                            caption=ui.tvshow_details(
                                                title_name, first_air_date, last_air_date, number_of_episodes, number_of_seasons, vote_average, overview),
                                            parse_mode="HTML",
                                            reply_markup=kb.movie_details())

    await callback.answer()


@router.callback_query(F.data == "back")
async def back_to_movies(callback: CallbackQuery, state: FSMContext):
    await search_movies(callback, state)

    await callback.answer()


@router.callback_query(F.data == "add_to_list")
async def add_to_list(callback: CallbackQuery, state: FSMContext):
    data_state = await state.get_data()
    tmdb_id = data_state["tmdb_id"]
    title_name = data_state["title_name"]
    tmdb_type = data_state["tmdb_type"]
    year = data_state["year"]
    first_air_date = data_state["first_air_date"]
    last_air_date = data_state["last_air_date"]
    number_of_episodes = data_state["number_of_episodes"]
    number_of_seasons = data_state["number_of_seasons"]
    overview = data_state["overview"]
    vote_average = data_state["vote_average"]
    poster_url = data_state["poster_url"]

    await rq.add_movie(
        tmdb_id,
        title_name,
        tmdb_type,
        year,
        first_air_date,
        last_air_date,
        number_of_episodes,
        number_of_seasons,
        overview,
        vote_average,
        poster_url,
    )
    await callback.message.answer(f"{title_name} сохранен")
    await callback.answer()


@router.callback_query(F.data == "planned")
async def show_movie(callback: CallbackQuery):
    all_movies = await rq.get_movies()
    is_watched = False
    await callback.message.answer("списак", reply_markup=kb.build_movie_button(all_movies, is_watched))
    await callback.answer()


@router.callback_query(F.data == "watched")
async def show_watched_movie(callback: CallbackQuery):
    all_movies = await rq.get_movies()
    is_watched = True
    await callback.message.answer("вот", reply_markup=kb.build_movie_button(all_movies, is_watched))
    await callback.answer()


@router.callback_query(F.data.startswith("id:"))
async def info_movie(callback: CallbackQuery, state: FSMContext):
    movie_id = int(callback.data.split(":")[1])
    await state.update_data(id=movie_id)

    movie_detail = await rq.get_movie_details(movie_id)
    tmdb_type = movie_detail.tmdb_type
    poster_url = movie_detail.poster_url

    if tmdb_type == "movie":
        caption_text = ui.movie_details(
            title_name=movie_detail.title_name,
            year=movie_detail.year,
            vote_average=movie_detail.vote_average,
            overview=movie_detail.overview
        )
    else:
        caption_text = ui.tvshow_details(
            title_name=movie_detail.title_name,
            first_air_date=movie_detail.first_air_date,
            last_air_date=movie_detail.last_air_date,
            number_of_episodes=movie_detail.number_of_episodes,
            number_of_seasons=movie_detail.number_of_seasons,
            vote_average=movie_detail.vote_average,
            overview=movie_detail.overview
        )
    await callback.message.answer_photo(
        photo=poster_url,
        caption=caption_text[:1024],
        parse_mode="HTML",
        reply_markup=kb.add_to_watched()
    )
    await callback.answer()


@router.callback_query(F.data == "add_to_watched")
async def add_to_watched(callback: CallbackQuery, state: FSMContext):
    data_state = await state.get_data()
    movie_id = data_state["id"]

    await rq.watched_is_true(movie_id)

    await callback.message.answer("добавлно")
    await callback.answer()


@router.callback_query(F.data == "delete")
async def delete_from_list(callback: CallbackQuery, state: FSMContext):
    data_state = await state.get_data()
    movie_id = data_state["id"]

    await rq.delete_from_db(movie_id)

    await callback.message.answer("удалено")
    await callback.answer()


@router.message(st.Form.name, F.text)
async def name_for_search(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer("чо имена", reply_markup=kb.what_search_button())


@router.message()
async def any_message(message: Message):
    print(message.text)
