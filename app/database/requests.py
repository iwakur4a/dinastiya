from sqlalchemy import select

from app.database.models import async_session
from app.database.models import MovieBase, TVShowBase


async def add_movie(name_movie, year, overview, vote_average, poster_url):
    async with async_session() as session:
        movie = await session.scalar(
            select(MovieBase)
            .where(MovieBase.title_name == name_movie,
                   MovieBase.year == year,
                   MovieBase.overview == overview,
                   MovieBase.vote_average == vote_average,
                   MovieBase.poster_url == poster_url)
                   )

        if not movie:
            session.add(MovieBase(title_name=name_movie,
                                  year=year,
                                  overview=overview,
                                  vote_average=vote_average,
                                  poster_url=poster_url)
                        )
            await session.commit()


async def get_movies():
    async with async_session() as session:
        result = await session.execute(select(MovieBase.title_name, MovieBase.id))

        return result.all()


async def get_movie_details(movie_id: int):
    async with async_session() as session:
        movie = await session.execute(
            select(MovieBase.title_name,
                   MovieBase.year,
                   MovieBase.overview,
                   MovieBase.vote_average,
                   MovieBase.poster_url).where(MovieBase.id == movie_id)
                   )

    return movie.all()


async def add_tvhow(title_name,
                    first_air_date,
                    last_air_date,
                    number_of_episodes,
                    number_of_seasons,
                    overview,
                    vote_average,
                    poster_url):
    async with async_session() as session:
        tvshow = await session.scalar(
            select(TVShowBase)
            .where(TVShowBase.title_name == title_name,
                   TVShowBase.first_air_date == first_air_date,
                   TVShowBase.last_air_date == last_air_date,
                   TVShowBase.number_of_episodes == number_of_episodes,
                   TVShowBase.number_of_seasons == number_of_seasons,
                   TVShowBase.overview == overview,
                   TVShowBase.vote_average == vote_average,
                   TVShowBase.poster_url == poster_url))

        if not tvshow:
            session.add(TVShowBase(title_name=title_name,
                                   first_air_date=first_air_date,
                                   last_air_date=last_air_date,
                                   number_of_episodes=number_of_episodes,
                                   number_of_seasons=number_of_seasons,
                                   overview=overview,
                                   vote_average=vote_average,
                                   poster_url=poster_url)
                        )
            await session.commit()


async def get_tvshow():
    async with async_session() as session:
        result = await session.execute(select(TVShowBase.title_name, TVShowBase.id))

        return result.all()


async def get_tvshow_details(tvshow_id: int):
    async with async_session() as session:
        tvshow = await session.execute(
            select(TVShowBase.title_name,
                   TVShowBase.first_air_date,
                   TVShowBase.last_air_date,
                   TVShowBase.number_of_episodes,
                   TVShowBase.number_of_seasons,
                   TVShowBase.overview,
                   TVShowBase.vote_average,
                   TVShowBase.poster_url).where(TVShowBase.id == tvshow_id)
                   )

    return tvshow.all()
