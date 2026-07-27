def movie_details(title_name, year, vote_average, overview):
    text = f"{title_name} ({year})\n\n\n⭐️Рейтинг: {vote_average}\n\n🎭Жанры: \n\n📝Описание: {overview}"
    return text


def tvshow_details(title_name, first_air_date, last_air_date, number_of_episodes, number_of_seasons, vote_average, overview):
    text = f"{title_name}\n\n\n🤩Начало: {first_air_date}\n☠️Конец: {last_air_date}\n\n⌛️Количество серий: {number_of_episodes}\n⏳Количество сезонов: {number_of_seasons}\n\n⭐️Рейтинг: {vote_average}\n\n📝Описание: {overview}"
    return text
