def movie_details(title_name, year, rate,  overwiew):
    text = f"{title_name} ({year})\n\n\n⭐️Рейтинг: {rate}\n\n🎭Жанры: \n\n📝Описание: {overwiew}"
    return text


def tvshow_details(name, first_air_date, last_air_date, number_of_episodes, number_of_seasons, vote_average, overview):
    text = f"{name}\n\n\nНачало: {first_air_date}\nКонец: {last_air_date}\n\nКоличество серий: {number_of_episodes}\nКоличество сезонов: {number_of_seasons}\n\nРейтинг: {vote_average}\n\nОписание: {overview}"
    return text
