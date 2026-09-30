from sqlalchemy import select

from app.database.models import async_session
from app.database.models import MovieBase, Playlist, PlaylistItem


# Сохраняет фильм или сериал в базу, если он ещё не добавлен.
async def add_movie(tmdb_id,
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
                    ):
    async with async_session() as session:
        movie = await session.scalar(
            select(MovieBase)
            .where(MovieBase.tmdb_id == tmdb_id)
                   )

        if not movie:
            session.add(MovieBase(tmdb_id=tmdb_id,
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
                                  poster_url=poster_url)
                        )
            await session.commit()


# Получает список элементов из базы данных для отображения пользователю.
async def get_movies():
    async with async_session() as session:
        result = await session.execute(select(MovieBase.is_watched, MovieBase.title_name, MovieBase.id, MovieBase.belongs_to_collection))

        return result.all()


# Возвращает полные детали конкретного элемента по его ID.
async def get_movie_details(movie_id: int):
    async with async_session() as session:
        movie = await session.execute(
            select(MovieBase.title_name,
                   MovieBase.tmdb_type,
                   MovieBase.year,
                   MovieBase.first_air_date,
                   MovieBase.last_air_date,
                   MovieBase.number_of_episodes,
                   MovieBase.number_of_seasons,
                   MovieBase.runtime,
                   MovieBase.genres,
                   MovieBase.overview,
                   MovieBase.vote_average,
                   MovieBase.poster_url).where(MovieBase.id == movie_id)
                   )

    return movie.first()


# Помечает элемент как просмотренный.
async def watched_is_true(movie_id: int):
    async with async_session() as session:
        movie = await session.get(MovieBase, movie_id)

        if movie:
            movie.is_watched = True

            await session.commit()


# Удаляет элемент из базы данных.
async def delete_from_db(movie_id):
    async with async_session() as session:
        movie = await session.get(MovieBase, movie_id)

        if movie:
            await session.delete(movie)

            await session.commit()


async def create_playlist(name):
    async with async_session() as session:
        playlist = await session.scalar(
            select(Playlist).
            where(Playlist.name == name)
        )

        if not playlist:
            session.add(Playlist(name=name))
        await session.commit()


async def get_playlists():
    async with async_session() as session:
        result = await session.execute(select(Playlist.id, Playlist.name))
        return result.all()


async def add_movie_to_playlist(playlist_id, movie_id):
    async with async_session() as session:
        item = await session.scalar(
                select(PlaylistItem).
                where(PlaylistItem.playlist_id == playlist_id, PlaylistItem.movie_id == movie_id)
            )
        if not item:
            session.add(PlaylistItem(playlist_id=playlist_id, movie_id=movie_id))

        await session.commit()


async def get_playlist_movies(playlist_id):
    async with async_session() as session:
        result = await session.execute(
            select(MovieBase)
            .join(PlaylistItem, PlaylistItem.movie_id == MovieBase.id)
            .where(PlaylistItem.playlist_id == playlist_id)
        )
        return result.scalars().all()


async def movie_in_playlist(movie_id):
    async with async_session() as session:
        movie: int = await session.scalar(
            select(PlaylistItem.movie_id).where(PlaylistItem.movie_id == movie_id)
        )
    return bool(movie)


async def remove_movie_from_playlist(playlist_id, movie_id):
    async with async_session() as session:
        item = await session.scalar(
            select(PlaylistItem)
            .where(PlaylistItem.playlist_id == playlist_id, PlaylistItem.movie_id == movie_id)
        )
        if item:
            await session.delete(item)
            await session.commit()


async def remove_playlist(playlist_id):
    async with async_session() as session:
        playlist = await session.get(Playlist, playlist_id)

        if playlist:
            await session.delete(playlist)

            await session.commit()


async def get_playlist_name(playlist_id):
    async with async_session() as session:
        name = await session.scalar(
            select(Playlist.name).where(Playlist.id == playlist_id)
        )
        return name