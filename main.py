movies = []
halls = []
sessions = []
bookings = []


def show_menu():
    print("\n=== Cinema Management System ===")
    print("1. Добавить фильм")
    print("2. Показать фильмы")
    print("3. Удалить фильм")
    print("4. Добавить зал")
    print("5. Показать залы")
    print("6. Добавить сеанс")
    print("7. Показать сеансы")
    print("8. Забронировать место")
    print("9. Показать брони")
    print("10. Отменить бронь")
    print("0. Выход")


while True:
    show_menu()
    choice = input("Выберите действие: ").strip()
    if choice == "0":
        print("До свидания!")
        break
    else:
        print("Неверный пункт меню")