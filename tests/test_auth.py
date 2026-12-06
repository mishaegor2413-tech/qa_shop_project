import pytest
from app.auth import login_user
from app.users import register_user

def test_login_success():
    register_user("Ivan", 20, "ivan@mail.com", "Python!123")
    result = login_user("ivan@mail.com", "Python!123")

    assert result["email"] == "ivan@mail.com"
    assert result["name"] == "Ivan"

def test_login_wrong_password():
    register_user("Ivan", 20, "ivan@mail.com", "Python!123")
    with pytest.raises(ValueError):
        login_user("ivan@mail.com", "WrongPass!123")

def test_login_user_not_found():
    with pytest.raises(ValueError):
        login_user("wrong@mail.com", "WrongPass!123")  
    
    