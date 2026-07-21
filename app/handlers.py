from aiogram import Router, Bot, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery

import app.keyboard as kb
import app.database.requests as rq
import external.movies as mv

router = Router()


@router.message(Command('start'))
async def get_user_id(message: Message):
    user_id = message.from_user.id
    print(user_id)


@router.message(Command('search'))
async def movie(message: Message):
    parts = message.text.split(maxsplit=1)
    name_movie = parts[1]
    data = await mv.search_movie(name_movie)
    await message.answer("чо тут у нас", reply_markup=kb.build_search_movie(data))


@router.callback_query(F.data.startswith("selected_id:"))
async def selected_movie(callback: CallbackQuery):
    tmdb_id = int(callback.data.split(":")[1])

    movie_detalis = await mv.get_movie(tmdb_id)

    title = movie_detalis.get('title', 'без названия')
    overview = movie_detalis.get('overview', 'описание отсутствует.')
    poster = movie_detalis.get('poster_path', 'none')
    poster_url = f"https://www.themoviedb.org/t/p/w600_and_h900_face{poster}"

    await rq.add_movie(title, overview, poster_url)

    await callback.message.answer(f"{movie_detalis['title']} сохранен")
    await callback.answer()


@router.message(Command('list'))
async def show_movie(message: Message):
    all_movies = await rq.get_movies()

    await message.answer("списак", reply_markup=kb.build_movie_button(all_movies))


@router.callback_query(F.data.startswith("id:"))
async def info_movie(callback: CallbackQuery):
    movie_id = int(callback.data.split(":")[1])
    movie_detail = await rq.get_movie_details(movie_id)

    title_name, overview, poster_url = movie_detail[0]
    caption_text = f"\t<b>{title_name}</b>\n\n{overview}"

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
