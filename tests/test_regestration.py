import pytest
from app.users import register_user, users 

# Тестирование успешной регистрации
def test_registration_success():
    result = register_user(
        name = "Ivan",
        age = 20,
        email = "ivan@mail.com",
        password = "Python!123"
    )

    expected = {
    "name": "Ivan",
    "age": 20,
    "email": "ivan@mail.com",
    "password": "Python!123",
    "user_id": 1
}

    assert result == expected

# Тестирование некорректного имени по типу данных
def test_registration_name_wrong_type():
    with pytest.raises(TypeError):
        register_user(
            name= 1234,
            age=20,
            email="ivan@mail.com",
            password="Python!123"
    )

# Тестирование некорректного имени
@pytest.mark.parametrize("name", [
    "",
    "    "
])

def test_registration_name_empty(name):
    with pytest.raises(ValueError):
        register_user(
            name= name,
            age=20,
            email="ivan@mail.com",
            password="Python!123"
)

@pytest.mark.parametrize("age", [
    17
])

# Тестирование некорректного возраста меньше 18
def test_registration_age_below_minimum(age):
    with pytest.raises(ValueError):
        register_user(
            name="Ivan",
            age=age,
            email="ivan@mail.com",
            password="Python!123"
        )

# Тестирование корректного возраста
@pytest.mark.parametrize("age", [
    18,
    19
])

def test_registration_valid_age(age):
    result=register_user(
            name="Ivan",
            age=age,
            email="ivan@mail.com",
            password="Python!123"
        )

    assert result["age"] == age

# Тестирование некорректного типа данных в возрасте
@pytest.mark.parametrize("age", [
    "20",
    20.5,
    True
])

def test_registration_age_wrong_type(age):
    with pytest.raises(TypeError):
        register_user(
            name="Ivan",
            age=age,
            email="ivan@mail.com",
            password="Python!123"
        )


# Тестирование некорректной почты
@pytest.mark.parametrize("email", [
    "ivanmail.com",
    "ivan@",
    "@mail.com",
    "ivan@mail"
])

def test_registration_invalid_email(email):
    with pytest.raises(ValueError):
        register_user(
            name="Ivan",
            age=20,
            email= email,
            password="Python!123"
        )

# Тестирование корректной почты
@pytest.mark.parametrize("email", [
    "ivan@mail.com",
    "ivan@mail.ru"
])

def test_registration_valid_email(email):
    result = register_user(
            name="Ivan",
            age=20,
            email= email,
            password="Python!123"
        )

    assert result["email"] == email

# Тестирование пароля менее 8 символов
@pytest.mark.parametrize("password", [
    "Py!123a"
])

def test_registration_short_password(password):
    with pytest.raises(ValueError):
        register_user(
            name="Ivan",
            age=20,
            email="ivan@mail.com",
            password=password
        )

# Тестирование пароля от 8 символов
@pytest.mark.parametrize("password", [
    "Py!123ab",
    "Py!123abc"
])

def test_registration_password_min_and_above(password):
    result = register_user(
            name="Ivan",
            age=20,
            email="ivan@mail.com",
            password=password
        )
    
    assert result["password"] == password

# Тестирование пароля без заглавной буквы
@pytest.mark.parametrize("password", [
    "python!123",
    "hello!456"
])

def test_registration_without_uppercase(password):
    with pytest.raises(ValueError):
        register_user(
            name="Ivan",
            age=20,
            email="ivan@mail.com",
            password=password
        )

@pytest.mark.parametrize("password", [
    "PYTHON!123"
])

# Тестирование пароля с заглавной буквой
def test_registration_with_uppercase(password):
    result = register_user(
            name="Ivan",
            age=20,
            email="ivan@mail.com",
            password=password
        )

    assert result["password"] == password

# Тестирование пароля без специального символа
@pytest.mark.parametrize("password", [
    "Python123",
    "Password123"
])

def test_registration_without_special_char(password):
    with pytest.raises(ValueError):
        register_user(
            name="Ivan",
            age=20,
            email="ivan@mail.com",
            password=password 
        )

# Тестирование пароля с специальным символом
@pytest.mark.parametrize("password", [
    "Python!123",
    "Password@123"
])

def test_registration_with_special_char(password):
    result=register_user(
            name="Ivan",
            age=20,
            email="ivan@mail.com",
            password=password 
        )

    assert result["password"] == password 

# Тестирование пароля без цифры
@pytest.mark.parametrize("password", [
    "Python!Python!",
    "Python!Hello"
])

def test_registration_without_digit(password):
    with pytest.raises(ValueError):
            register_user(
                name="Ivan",
                age=20,
                email="ivan@mail.com",
                password=password 
            )

# Тестирование пароля с цифрой
@pytest.mark.parametrize("password", [
    "Python!123"
])

def test_registration_with_digit(password):
    result = register_user(
                name="Ivan",
                age=20,
                email="ivan@mail.com",
                password=password 
            )

    assert result["password"] == password

def test_users_have_unique_ids():
    user1 = register_user(
        name = "Ivan",
        age = 20,
        email = "ivan@mail.com",
        password = "Python!123"
    )
    user2 = register_user(
        name = "Petr",
        age = 20,
        email = "petr@mail.com",
        password = "Python!123"
    )
    users.remove(user1)
    user3 = register_user(
            name = "Alex",
            age = 20,
            email = "alex@mail.com",
            password = "Python!123"
        )


    assert user1["user_id"] != user2["user_id"]
    assert user2["user_id"] != user3["user_id"]
    assert user3["user_id"] == 3



    
