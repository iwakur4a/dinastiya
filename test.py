from typing import Optional
from sqlalchemy import BigInteger, String, JSON, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
import aiohttp

SOURCE_DB_URL = 'sqlite+aiosqlite:///db.sqlite3'
TARGET_DB_URL = 'sqlite+aiosqlite:///db_copy.sqlite3'
BASE_IMAGE_URL = 'https://image.tmdb.org/t/p/w500'

source_engine = create_async_engine(url=SOURCE_DB_URL)
target_engine = create_async_engine(url=TARGET_DB_URL)

source_session = async_sessionmaker(source_engine)
target_session = async_sessionmaker(target_engine)


# Базовый класс для всех моделей SQLAlchemy.
class Base(DeclarativeBase):
    pass


class MovieBase(Base):
    __tablename__ = "movie"

    id: Mapped[int] = mapped_column(primary_key=True)
    tmdb_id: Mapped[int] = mapped_column()
    title_name: Mapped[str] = mapped_column(String(30))
    tmdb_type: Mapped[str] = mapped_column()
    belongs_to_collection: Mapped[dict] = mapped_column(JSON, nullable=True)
    year: Mapped[Optional[str]] = mapped_column()
    first_air_date: Mapped[Optional[str]] = mapped_column()
    last_air_date: Mapped[Optional[str]] = mapped_column()
    number_of_episodes: Mapped[Optional[int]] = mapped_column()
    number_of_seasons: Mapped[Optional[int]] = mapped_column()
    genres: Mapped[list[str]] = mapped_column(JSON)
    overview: Mapped[str] = mapped_column()
    vote_average: Mapped[float] = mapped_column()
    poster_url: Mapped[str] = mapped_column()
    is_watched: Mapped[bool] = mapped_column(default=False)

    def __repr__(self) -> str:
        return f"MovieBase(id={self.id}, title_name={self.title_name}, year={self.year}, overview={self.overview}, poster_url={self.poster_url}, vote_average={self.vote_average})"


class Playlist(Base):
    __tablename__ = "playlist"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column()


class PlaylistItem(Base):
    __tablename__ = "playlist_item"

    id: Mapped[int] = mapped_column(primary_key=True)
    playlist_id: Mapped[int] = mapped_column()
    movie_id: Mapped[int] = mapped_column()

# Настройки подключения к API TMDB.
HEADERS = {
    "accept": "application/json",
    "Authorization": 'Bearer eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiJjYmNkNTRjYTRhYjE5YTY1MWEyY2QzMzQzYmM3NmU0ZSIsIm5iZiI6MTc4NDQ5MDc3MC4wMDQ5OTk5LCJzdWIiOiI2YTVkMmIxMWY3MDg0MjBhMTE1Njk3YTQiLCJzY29wZXMiOlsiYXBpX3JlYWQiXSwidmVyc2lvbiI6MX0.2ueerjrt2IPAOhzOczzvqBd5zDgtAFn7bF3QEXAagK0'
}

BASE_URL = "https://api.themoviedb.org/3"


async def get_tmdb_entries():
    async with source_session() as session:
        result = await session.execute(select(MovieBase.tmdb_id, MovieBase.tmdb_type))
        return result.all()


async def get_movie(tmdb_type, movie_id):
    movie_url = f"{BASE_URL}/{tmdb_type}/{movie_id}?language=ru-RU"

    async with aiohttp.ClientSession() as session:
        async with session.get(movie_url, headers=HEADERS) as response:
            return await response.json()


async def fetch_tmdb_by_id(tmdb_id: int, tmdb_type: Optional[str] = None):
    if tmdb_type:
        movie = await get_movie(tmdb_type, tmdb_id)
        if movie and movie.get('id'):
            return movie, tmdb_type

    for candidate in ('movie', 'tv'):
        movie = await get_movie(candidate, tmdb_id)
        if movie and movie.get('id'):
            return movie, candidate

    return None, None


async def save_movie_to_target(movie_data: dict, tmdb_type: str):
    async with target_session() as session:
        existing = await session.scalar(select(MovieBase).where(MovieBase.tmdb_id == movie_data['id']))
        if existing:
            return

        title_name = movie_data.get('title') or movie_data.get('name') or ''
        year = movie_data.get('release_date') or movie_data.get('first_air_date') or ''
        poster_path = movie_data.get('poster_path')

        session.add(MovieBase(
            tmdb_id=movie_data['id'],
            title_name=title_name,
            tmdb_type=tmdb_type,
            belongs_to_collection=movie_data.get('belongs_to_collection'),
            year=year[:4] if year else None,
            first_air_date=movie_data.get('first_air_date'),
            last_air_date=movie_data.get('last_air_date'),
            number_of_episodes=movie_data.get('number_of_episodes'),
            number_of_seasons=movie_data.get('number_of_seasons'),
            genres=movie_data.get('genres'),
            overview=movie_data.get('overview') or '',
            vote_average=float(movie_data.get('vote_average') or 0),
            poster_url=f"{BASE_IMAGE_URL}{poster_path}" if poster_path else '',
        ))
        await session.commit()


async def copy_movies_to_other_db():
    async with target_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    entries = await get_tmdb_entries()
    for tmdb_id, tmdb_type in entries:
        movie_data, resolved_type = await fetch_tmdb_by_id(tmdb_id, tmdb_type)
        if not movie_data:
            continue
        await save_movie_to_target(movie_data, resolved_type)


# Создаёт таблицы базы данных при запуске приложения.
async def async_main():
    async with source_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


if __name__ == '__main__':
    import asyncio

    asyncio.run(copy_movies_to_other_db())
