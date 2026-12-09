users = []
next_user_id = 1

def register_user(name, age, email, password):
    global next_user_id

    # Проверка имени
    if not isinstance(name, str):
        raise TypeError("Введите имя")
    if not name or not name.strip():
        raise ValueError("Имя не должно быть пустой строкой")

    # Проверка возраста 
    if type(age) is not int:
        raise TypeError("Возраст должен быть целым числом")
    if age < 18:
        raise ValueError("Возраст должен быть 18 лет и больше")

    # Проверка почты
    if not isinstance(email, str):
        raise TypeError("Email должен быть строкой")
    if "@" not in email or "." not in email:
        raise ValueError("Некорректный email")
    if email.count("@") != 1:
        raise ValueError("Некорректный email")
    
    email_parts = email.split("@")

    if not email_parts[0] or not email_parts[1]:
        raise ValueError("Некорректный email")
    if "." not in email_parts[1] :
        raise ValueError("Некорректный email")

    domain_parts = email_parts[1].split(".")
    
    if not domain_parts[0] or not domain_parts[1]:
        raise ValueError("Некорректный email")

    # Проверка пароля
    if not isinstance(password, str):
        raise TypeError("Пароль должен быть строкой")
    if len(password) < 8:
        raise ValueError("Пароль должен содержать минимум 8 символов")
    if not any(char.isdigit() for char in password):
        raise ValueError("Пароль должен содержать хотя бы одну цифру")
    if not any(char.isupper() for char in password):
        raise ValueError("Пароль должен содержать хотя бы одну заглавную букву")
    if not any(char in "!@#$%&*" for char in password):
        raise ValueError("Пароль должен содержать хотя бы один специальный символ")
    user = {
        "name": name,
        "age": age,
        "email": email,
        "password": password,
        "user_id": next_user_id
    }
    
    users.append(user)
    next_user_id += 1
    return user



   