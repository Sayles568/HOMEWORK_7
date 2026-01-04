def login():
    username = input("Введіть ім'я користувача: ")
    password = input("Введіть пароль: ")

    try:
        assert username == "admin" and password == "12345", "Невірне ім'я користувача або пароль"
        print("Вхід виконано успішно")
    except AssertionError as e:
        print(e)


login()
