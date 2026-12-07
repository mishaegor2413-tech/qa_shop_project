import pytest
from app.users import users

@pytest.fixture(autouse=True)
def clear_users():
    users.clear()
    yield
    users.clear()