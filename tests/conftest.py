import pytest
import app.users as users_module
import app.orders as orders_module

@pytest.fixture(autouse=True)
def clear_users():
    users_module.users.clear()
    users_module.next_user_id = 1
    yield
    users_module.users.clear()

@pytest.fixture(autouse=True)
def clear_orders():
    orders_module.orders.clear()
    orders_module.next_order_id = 1
    yield
    orders_module.orders.clear()