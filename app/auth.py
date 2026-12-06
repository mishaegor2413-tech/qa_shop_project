from app.users import users

def login_user(email, password):
    found_user = None

    for user in users:
        if user["email"] == email:
            found_user = user
            break
    if found_user is None:
        raise ValueError("Пользователя не существует")
    if found_user["password"] != password:
        raise ValueError("Неправильный пароль")

    return {
        "name": found_user["name"],
        "email": found_user["email"]
    }

