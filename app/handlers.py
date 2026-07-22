from aiogram import Router, Bot, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery

import app.keyboard as kb
import app.database.requests as rq
import external.tmdb_api as mv
import app.ui as ui

router = Router()


@router.message(Command('start'))
async def get_user_id(message: Message):
    user_id = message.from_user.id
    print(user_id)


@router.message(Command('movie'))
async def movie(message: Message):
    parts = message.text.split(maxsplit=1)
    name_movie = parts[1]
    data = await mv.search_movie(name_movie)
    await message.answer("чо тут у нас", reply_markup=kb.build_search_movie(data))


@router.callback_query(F.data.startswith("movie_id:"))
async def selected_movie(callback: CallbackQuery):
    tmdb_id = int(callback.data.split(":")[1])

    movie_detalis = await mv.get_movie(tmdb_id)

    title = movie_detalis.get('title', 'без названия')
    year = movie_detalis.get('release_date', 'nema')
    overview = movie_detalis.get('overview', 'описание отсутствует.')
    vote_average = movie_detalis.get('vote_average', 'оценка нема')
    #genres = movie_detalis.get('genres', 'жанрав нет')
    poster = movie_detalis.get('poster_path', 'none')
    poster_url = f"https://www.themoviedb.org/t/p/w600_and_h900_face{poster}"

    await rq.add_movie(title, year, overview, vote_average, poster_url)

    await callback.message.answer(f"{movie_detalis['title']} сохранен")
    await callback.answer()


@router.message(Command('tvshow'))
async def tvshow(message: Message):
    parts = message.text.split(maxsplit=1)
    name_tvshow = parts[1]
    data = await mv.search_tvshow(name_tvshow)
    await message.answer("чо тут у нас", reply_markup=kb.build_search_tvshow(data))


@router.callback_query(F.data.startswith("tvshow_id:"))
async def selected_tvshow(callback: CallbackQuery):
    tmdb_id = int(callback.data.split(":")[1])

    tvshow_details = await mv.get_tvshow(tmdb_id)

    title_name = tvshow_details.get('name', 'без названия')
    first_air_date = tvshow_details.get('first_air_date', 'nezna')
    last_air_date = tvshow_details.get('last_air_date', 'nezna')
    number_of_episodes = tvshow_details.get('number_of_episodes', 'nezna')
    number_of_seasons = tvshow_details.get('number_of_seasons', 'nezna')
    overview = tvshow_details.get('overview', 'описание отсутствует.')
    vote_average = tvshow_details.get('vote_average', 'оценка нема')
    #genres = movie_detalis.get('genres', 'жанрав нет')
    poster = tvshow_details.get('poster_path', 'none')
    poster_url = f"https://www.themoviedb.org/t/p/w600_and_h900_face{poster}"

    await rq.add_tvhow(title_name,
                       first_air_date,
                       last_air_date,
                       number_of_episodes,
                       number_of_seasons,
                       overview,
                       vote_average,
                       poster_url)

    await callback.message.answer(f"{tvshow_details['name']} сохранен")
    await callback.answer()


@router.message(Command('list'))
async def show_movie(message: Message):
    all_movies = await rq.get_movies()

    await message.answer("списак", reply_markup=kb.build_movie_button(all_movies))


@router.callback_query(F.data.startswith("id:"))
async def info_movie(callback: CallbackQuery):
    movie_id = int(callback.data.split(":")[1])
    movie_detail = await rq.get_movie_details(movie_id)

    title_name, year, overview, vote_average,  poster_url = movie_detail[0]
    caption_text = ui.movie_details(title_name, year, vote_average, overview)

    await callback.message.answer_photo(
        photo=poster_url,
        caption=caption_text[:1024],
        parse_mode="HTML"
    )
    await callback.answer()


@router.message(Command('listtv'))
async def show_tvshow(message: Message):
    all_tvshow = await rq.get_tvshow()

    await message.answer("списак", reply_markup=kb.build_tvshow_button(all_tvshow))


@router.callback_query(F.data.startswith("tvid:"))
async def info_tvshow(callback: CallbackQuery):
    tvshow_id = int(callback.data.split(":")[1])
    tvshow_detail = await rq.get_tvshow_details(tvshow_id)

    name, first_air_date, last_air_date, number_of_episodes, number_of_seasons, overview, vote_average,  poster_url = tvshow_detail[0]
    caption_text = ui.tvshow_details(name, first_air_date, last_air_date, number_of_episodes, number_of_seasons, vote_average, overview)

    await callback.message.answer_photo(
        photo=poster_url,
        caption=caption_text[:1024],
        parse_mode="HTML"
    )
    await callback.answer()


@router.message(Command('otpravka'))
async def send(message: Message, bot: Bot):
    text_to_send = message.text.split(maxsplit=1)[1:]
    sends = text_to_send[0]
    cid = 5611231431
    await bot.send_message(chat_id=cid, text=sends)


@router.message()
async def any_message(message: Message):
    print(message.text)
