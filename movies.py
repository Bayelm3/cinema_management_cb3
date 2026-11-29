last_id = 0
--- Коммит 1: add_movie ---
def add_movie(movies):
    global last_id
    title = input("Название фильма: ").strip()
    if title == "":
        print("Название не может быть пустым")
        return
    genre = input("Жанр: ").strip()
    if genre == "":
        print("Жанр не может быть пустым")
        return
    text = input("Длительность (минут): ").strip()
    if not text.isdigit() or int(text) <= 0:
        print("Нужно положительное число")
        return
    last_id += 1
    movies.append({"id": last_id, "title": title, "genre": genre, "duration": int(text)})
    print("Фильм добавлен, ID:", last_id)
--- Коммит 2: show_movies ---
def show_movies(movies):
    if not movies:
        print("Список фильмов пуст")
        return
    for movie in movies:
        print(movie["id"], movie["title"], movie["genre"], movie["duration"], "мин")
--- Коммит 3: delete_movie ---
def delete_movie(movies):
    text = input("ID фильма для удаления: ").strip()
    if not text.isdigit():
        print("Нужно число")
        return
    movie_id = int(text)
    for movie in movies:
        if movie["id"] == movie_id:
            movies.remove(movie)
            print("Удалено:", movie["title"])
            return
    print("Фильм не найден") 