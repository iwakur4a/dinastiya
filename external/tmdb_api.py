import os
import random
import aiohttp
from dotenv import load_dotenv

load_dotenv()

# Настройки подключения к API TMDB.
HEADERS = {
    "accept": "application/json",
    "Authorization": os.getenv("Authorization")
}

BASE_URL = "https://api.themoviedb.org/3"  # базовый URL API TMDB


# Ищет фильмы или сериалы по названию через TMDB.
async def search_movie(tmdb_type, what_search):
    url = f"{BASE_URL}/search/{tmdb_type}?language=ru-RU"
    param_for_search = {
        "query": what_search
    }

    async with aiohttp.ClientSession() as session:
        async with session.get(url, headers=HEADERS, params=param_for_search) as response:
            return await response.json()


# Получает подробную информацию о фильме или сериале по ID.
async def get_movie(tmdb_type, movie_id):
    movie_url = f"{BASE_URL}/{tmdb_type}/{movie_id}?language=ru-RU"

    async with aiohttp.ClientSession() as session:
        async with session.get(movie_url, headers=HEADERS) as response:
            return await response.json()


async def get_random_movie(tmdb_type, genre):
    page = random.randint(1, 11)
    url = f"{BASE_URL}/discover/{tmdb_type}?&language=ru-RU&page={page}&sort_by=popularity.desc&with_genres={genre}"

    async with aiohttp.ClientSession() as session:
        async with session.get(url, headers=HEADERS) as response:
            return await response.json()


async def get_genre(tmdb_type):
    url = f"{BASE_URL}/genre/{tmdb_type}/list?language=ru"

    async with aiohttp.ClientSession() as session:
        async with session.get(url, headers=HEADERS) as response:
            return await response.json()
