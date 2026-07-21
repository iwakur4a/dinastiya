from app.database.models import async_session
from app.database.models import User, MovieBase
from sqlalchemy import select


async def add_movie(name_movie, overview, poster_url):
    async with async_session() as session:
        movie = await session.scalar(select(MovieBase).where(MovieBase.title_name == name_movie, MovieBase.overview == overview, MovieBase.poster_url == poster_url))

        if not movie:
            session.add(MovieBase(title_name=name_movie, overview=overview, poster_url=poster_url))
            await session.commit()


async def get_movies():
    async with async_session() as session:
        result = await session.execute(select(MovieBase.title_name, MovieBase.id))

        return result.all()


async def get_movie_details(movie_id: int):
    async with async_session() as session:
        movie = await session.execute(select(MovieBase.title_name, MovieBase.overview, MovieBase.poster_url).where(MovieBase.id == movie_id))

    return movie.all()
