from typing import Optional
from sqlalchemy import BigInteger, String, JSON
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine


engine = create_async_engine(url='sqlite+aiosqlite:///db.sqlite3')

async_session = async_sessionmaker(engine)


# Базовый класс для всех моделей SQLAlchemy.
class Base(DeclarativeBase):
    pass


# Хранит информацию о сохранённых фильмах и сериалах.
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
    runtime: Mapped[int] = mapped_column()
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


# Создаёт таблицы базы данных при запуске приложения.
async def async_main():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
