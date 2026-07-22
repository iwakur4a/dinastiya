import aiohttp
import os

HEADERS = {
    "accept": "application/json",
    "Authorization": os.getenv("Authorization")
}

BASE_URL = "https://api.themoviedb.org/3"


async def search_movie(what_search):
    url = f"{BASE_URL}/search/movie"
    param_for_search = {
        "query": what_search
    }

    async with aiohttp.ClientSession() as session:
        async with session.get(url, headers=HEADERS, params=param_for_search) as response:
            return await response.json()


async def get_movie(movie_id):
    movie_url = f"{BASE_URL}/movie/{movie_id}?language=ru-RU"

    async with aiohttp.ClientSession() as session:
        async with session.get(movie_url, headers=HEADERS) as response:
            return await response.json()


async def search_tvshow(what_search):
    url = f"{BASE_URL}/search/tv"
    param_for_search = {
        "query": what_search
    }

    async with aiohttp.ClientSession() as session:
        async with session.get(url, headers=HEADERS, params=param_for_search) as response:
            return await response.json()


async def get_tvshow(tvshow_id):
    movie_url = f"{BASE_URL}/tv/{tvshow_id}?language=ru-RU"

    async with aiohttp.ClientSession() as session:
        async with session.get(movie_url, headers=HEADERS) as response:
            return await response.json()
