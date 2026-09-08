# Формирует текстовое описание для карточки фильма.
def movie_details(title_name,
                  year,
                  vote_average,
                  runtime,
                  genres,
                  overview):
    genre = []
    for g in genres:
        genre.append(g['name'])
    genre = ", ".join(genre)

    hours = int(runtime / 60)
    minutes = runtime % 60

    text = (
        f"<b>{title_name} ({year[:4]})</b>\n"
        f"⏱️<b>Время</b>: {hours}ч {minutes}мин\n\n"
        f"⭐️<b>Рейтинг</b>: {vote_average:.1f}/10\n"
        f"🎭<b>Жанры</b>: {genre}\n"
        f"📝<b>Описание</b>: {overview}"
    )
    return text[:1024]


# Формирует текстовое описание для карточки сериала.
def tvshow_details(title_name,
                   first_air_date,
                   last_air_date,
                   number_of_episodes,
                   number_of_seasons,
                   runtime,
                   vote_average,
                   genres,
                   overview):
    genre = []
    for g in genres:
        genre.append(g['name'])
    genre = ", ".join(genre)

    text = (
        f"<b>{title_name}</b>\n\n"
        f"🤩<b>Начало</b>: {first_air_date}\n"
        f"☠️<b>Конец</b>: {last_air_date}\n\n"
        f"⌛️<b>Количество серий</b>: {number_of_episodes}\n"
        f"⏳<b>Количество сезонов</b>: {number_of_seasons}\n\n"
        f"⏱️<b>Время</b>: {runtime} мин\n\n"
        f"🎭<b>Жанры</b>: {genre}\n"
        f"⭐️<b>Рейтинг</b>: {vote_average:.1f}/10\n"
        f"📝<b>Описание</b>: {overview}"
    )
    return text[:1024]
