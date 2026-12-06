
# Лабораторна робота №2
# Електронний журнал оцінок

# База даних користувачів
users = {
    "student1": {
        "password": "1234",
        "grades": [12, 10, 8, 11, 4, 9, 7, 3, 12, 6]
    },
    "student2": {
        "password": "2222",
        "grades": [5, 6, 8, 9, 2, 4, 10, 12, 7]
    },
    "student3": {
        "password": "3333",
        "grades": [11, 12, 10, 9, 8, 7, 6, 5, 4]
    },
    "student4": {
        "password": "4444",
        "grades": [2, 3, 4, 5, 6, 8, 10, 12, 11]
    }
}


# Функція авторизації
def authorization():
    print("\n========== ЕЛЕКТРОННИЙ ЖУРНАЛ ==========")

    login = input("Введіть логін: ")
    password = input("Введіть пароль: ")

    if login in users and users[login]["password"] == password:
        print("\nАвторизація успішна!")
        return login
    else:
        print("\nПомилка! Неправильний логін або пароль.")
        return None


# Функція перегляду оцінок
def show_grades(login):
    grades = users[login]["grades"]

    satisfactory = 0
    unsatisfactory = 0

    print("\n========== ВАШІ ОЦІНКИ ==========")

    for i, grade in enumerate(grades, start=1):
        print(f"{i}. Оцінка: {grade}")

        if 5 <= grade <= 12:
            satisfactory += 1
        elif 1 <= grade <= 4:
            unsatisfactory += 1

    print("\n========== СТАТИСТИКА ==========")
    print(f"Усього оцінок: {len(grades)}")
    print(f"Задовільних оцінок (5-12): {satisfactory}")
    print(f"Незадовільних оцінок (1-4): {unsatisfactory}")

    print("================================")


# Головна функція
def main():
    login = authorization()

    if login is not None:
        show_grades(login)


# Точка входу
if __name__ == "__main__":
    main()
