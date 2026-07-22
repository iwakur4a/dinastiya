from sqlalchemy import BigInteger, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.ext.asyncio import AsyncAttrs, async_sessionmaker, create_async_engine


engine = create_async_engine(url='sqlite+aiosqlite:///db.sqlite3')

async_session = async_sessionmaker(engine)


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(primary_key=True)
    tg_id = mapped_column(BigInteger)
    name: Mapped[str]


class MovieBase(Base):
    __tablename__ = "movie"

    id: Mapped[int] = mapped_column(primary_key=True)
    title_name: Mapped[str] = mapped_column(String(30))
    year: Mapped[str] = mapped_column()
    overview: Mapped[str] = mapped_column()
    vote_average: Mapped[float] = mapped_column()
    #genre:  Mapped[str] = mapped_column()
    poster_url: Mapped[str] = mapped_column()

    def __repr__(self) -> str:
        return f"MovieBase(id={self.id}, title_name={self.title_name}, year={self.year}, overview={self.overview}, poster_url={self.poster_url}, vote_average={self.vote_average})"


class TVShowBase(Base):
    __tablename__ = "tvshow"

    id: Mapped[int] = mapped_column(primary_key=True)
    title_name: Mapped[str] = mapped_column(String(30))
    first_air_date: Mapped[str] = mapped_column()
    last_air_date: Mapped[str] = mapped_column()
    number_of_episodes: Mapped[int] = mapped_column()
    number_of_seasons: Mapped[int] = mapped_column()
    overview: Mapped[str] = mapped_column()
    vote_average: Mapped[float] = mapped_column()
    #genre:  Mapped[str] = mapped_column()
    poster_url: Mapped[str] = mapped_column()

async def async_main():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
