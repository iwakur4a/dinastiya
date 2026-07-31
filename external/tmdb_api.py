import aiohttp
import os
from dotenv import load_dotenv

load_dotenv()

HEADERS = {
    "accept": "application/json",
    "Authorization": os.getenv("Authorization")
}

BASE_URL = "https://api.themoviedb.org/3"


async def search_movie(tmdb_type, what_search):
    url = f"{BASE_URL}/search/{tmdb_type}?language=ru-RU"
    param_for_search = {
        "query": what_search
    }

    async with aiohttp.ClientSession() as session:
        async with session.get(url, headers=HEADERS, params=param_for_search) as response:
            return await response.json()


async def get_movie(tmdb_type, movie_id):
    movie_url = f"{BASE_URL}/{tmdb_type}/{movie_id}?language=ru-RU"

    async with aiohttp.ClientSession() as session:
        async with session.get(movie_url, headers=HEADERS) as response:
            return await response.json()
