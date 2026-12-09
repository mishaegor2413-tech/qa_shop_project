import pytest
from app.users import register_user
from app.orders import create_order, orders

def test_create_order():
    user=register_user("Ivan", 20, "ivan@mail.com", "Python!123")
    user_id = user["user_id"]

    items = [{
        "name": "Laptop",
            "price": 1000,
            "quantity": 1
    }]

    order=create_order(user_id, items)

    assert order["order_id"] == 1
    assert order["user_id"] == user_id
    assert order["status"] == "new"
    assert order["total_price"] == 1000
    assert order["items"] == items

def test_create_order_merges_duplicate_items():
    user=register_user("Ivan", 20, "ivan@mail.com", "Python!123")
    user_id=user["user_id"]

    items=[{
            "name": "Mouse",
            "price": 50,
            "quantity": 2
    },
    {
            "name": "Mouse",
            "price": 50,
            "quantity": 3
        }]

    order=create_order(user_id, items)

    assert len(order["items"]) == 1
    assert order["items"][0]["quantity"] == 5
    assert order["total_price"] == 250

def test_create_order_different_attributes():
    user=register_user("Ivan", 20, "ivan@mail.com", "Python!123")
    user_id=user["user_id"]

    items=[{
            "name": "Mouse",
            "price": 50,
            "quantity": 2
        },
        {
            "name": "Mouse",
            "price": 50,
            "quantity": 3,
            "color": "Black"
        }]

    order=create_order(user_id, items)

    assert len(order["items"]) == 2
    assert order["total_price"] == 250
    assert order["items"][1]["color"] == "Black"

def test_create_order_invalid_user_id():
    items = [{
        "name": "Laptop",
        "price": 1000,
        "quantity": 1
    }]

    with pytest.raises(ValueError):
        create_order(0, items)

def test_create_order_invalid_user_id_type():
    items = [{
        "name": "Laptop",
        "price": 1000,
        "quantity": 1
    }]

    with pytest.raises(TypeError):
        create_order("1", items)

def test_create_order_bool_user_id_type():
    items = [{
        "name": "Laptop",
        "price": 1000,
        "quantity": 1
    }]

    with pytest.raises(TypeError):
        create_order(True, items)

def test_create_order_negative_user_id():
    items = [{
        "name": "Laptop",
        "price": 1000,
        "quantity": 1
    }]

    with pytest.raises(ValueError):
        create_order(-1, items)


def test_create_order_user_not_found():
    user=register_user("Ivan", 20, "ivan@mail.com", "Python!123")
    user_id=user["user_id"]

    items = [{
            "name": "Laptop",
            "price": 1000,
            "quantity": 1
        }]
    
    with pytest.raises(ValueError):
        create_order(user_id + 998, items)


def test_create_order_item_not_list():
    user=register_user("Ivan", 20, "ivan@mail.com", "Python!123")
    user_id=user["user_id"]
        
    with pytest.raises(TypeError):
        create_order(user_id, "Laptop")

def test_create_order_empty_items():
    user=register_user("Ivan", 20, "ivan@mail.com", "Python!123")
    user_id=user["user_id"]
        
    with pytest.raises(ValueError):
        create_order(user_id, [])

def test_create_order_items_not_dict():
    user=register_user("Ivan", 20, "ivan@mail.com", "Python!123")
    user_id=user["user_id"]
        
    with pytest.raises(TypeError):
        create_order(user_id, ["Laptop"])

def test_create_order_missing_required_field():
    user=register_user("Ivan", 20, "ivan@mail.com", "Python!123")
    user_id=user["user_id"]

    items = [{
            "name": "Laptop",
            "price": 1000
        }]
    
    with pytest.raises(ValueError):
        create_order(user_id, items)

def test_create_order_item_name_only_space():
    user=register_user("Ivan", 20, "ivan@mail.com", "Python!123")
    user_id=user["user_id"]

    items = [{
            "name": "    ",
            "price": 1000,
            "quantity": 1
        }]
    
    with pytest.raises(ValueError):
        create_order(user_id, items)

def test_create_order_item_name_invalide_type():
    user=register_user("Ivan", 20, "ivan@mail.com", "Python!123")
    user_id=user["user_id"]

    items = [{
            "name": 234324,
            "price": 1000,
            "quantity": 1
        }]
    
    with pytest.raises(TypeError):
        create_order(user_id, items)

def test_create_order_zero_price():
    user=register_user("Ivan", 20, "ivan@mail.com", "Python!123")
    user_id=user["user_id"]

    items = [{
            "name": "Laptop",
            "price": 0,
            "quantity": 1
        }]
    
    order=create_order(user_id, items)

    assert order["total_price"] == 0

def test_create_order_invalide_price_type():
    user=register_user("Ivan", 20, "ivan@mail.com", "Python!123")
    user_id=user["user_id"]

    items = [{
            "name": "Laptop",
            "price": "1000",
            "quantity": 1
        }]

    with pytest.raises(TypeError):
        create_order(user_id, items)

def test_create_order_negative_price():
    user=register_user("Ivan", 20, "ivan@mail.com", "Python!123")
    user_id=user["user_id"]

    items = [{
            "name": "Laptop",
            "price": -1000,
            "quantity": 1
        }]

    with pytest.raises(ValueError):
        create_order(user_id, items)

def test_create_order_negative_quantity():
    user=register_user("Ivan", 20, "ivan@mail.com", "Python!123")
    user_id=user["user_id"]

    items = [{
            "name": "Laptop",
            "price": 1000,
            "quantity": -1
        }]

    with pytest.raises(ValueError):
        create_order(user_id, items)

def test_create_order_zero_quantity():
    user=register_user("Ivan", 20, "ivan@mail.com", "Python!123")
    user_id=user["user_id"]

    items = [{
            "name": "Laptop",
            "price": 1000,
            "quantity": 0
        }]

    with pytest.raises(ValueError):
        create_order(user_id, items)

def test_create_order_invalid_quantity_type():
    user=register_user("Ivan", 20, "ivan@mail.com", "Python!123")
    user_id=user["user_id"]

    items = [{
            "name": "Laptop",
            "price": 1000,
            "quantity": 1.5
        }]

    with pytest.raises(TypeError):
        create_order(user_id, items)

def test_create_order_quantity_bool():
    user=register_user("Ivan", 20, "ivan@mail.com", "Python!123")
    user_id=user["user_id"]

    items = [{
            "name": "Laptop",
            "price": 1000,
            "quantity": True
        }]

    with pytest.raises(TypeError):
        create_order(user_id, items)

def test_create_order_price_bool():
    user=register_user("Ivan", 20, "ivan@mail.com", "Python!123")
    user_id=user["user_id"]

    items = [{
            "name": "Laptop",
            "price": False,
            "quantity": 1
        }]

    with pytest.raises(TypeError):
        create_order(user_id, items)

def test_create_order_add_item_attribute():
    user=register_user("Ivan", 20, "ivan@mail.com", "Python!123")
    user_id=user["user_id"]

    items = [{
            "name": "Laptop",
            "price": 1000,
            "quantity": 1, 
            "brand": "Dell"
        }]

    order=create_order(user_id, items)
    
    assert order["items"][0]["brand"] == "Dell"

def test_create_order_have_unique_ids():
    user=register_user("Ivan", 20, "ivan@mail.com", "Python!123")
    user_id=user["user_id"]

    items1 = [{
            "name": "Laptop",
            "price": 1000,
            "quantity": 1
        }]
    items2 = [{
                "name": "Mouse",
                "price": 50,
                "quantity": 1
            }]
    

    order1=create_order(user_id, items1)
    order2=create_order(user_id, items2)
    
    assert order1["order_id"] != order2["order_id"]
 
def test_create_order_id_not_reused_after_deletion():
    user=register_user("Ivan", 20, "ivan@mail.com", "Python!123")
    user_id=user["user_id"]

    items1 = [{
            "name": "Laptop",
            "price": 1000,
            "quantity": 1
        }]
   
    order1=create_order(user_id, items1)
    orders.remove(order1)

    items2 = [{
            "name": "Laptop",
            "price": 1000,
            "quantity": 1
        }]
       
    order2=create_order(user_id, items2)
    
    
    assert order2["order_id"] == 2

def test_create_order_different_prices():
    user=register_user("Ivan", 20, "ivan@mail.com", "Python!123")
    user_id=user["user_id"]

    items = [{
            "name": "Laptop",
            "price": 1000,
            "quantity": 1
        },
        {   
            "name": "Laptop",
            "price": 500,
            "quantity": 1
        }]

    order=create_order(user_id, items)

    assert len(order["items"]) == 2
    assert order["total_price"] == 1500


# Параметризация тестов
@pytest.mark.parametrize("price" ,[
    "1000",
    True,
    None,
    [],
    {}
    ])

def test_create_order_invalid_price_type_parametrize(price):
    user=register_user("Ivan", 20, "ivan@mail.com", "Python!123")
    user_id=user["user_id"]

    items = [{
            "name": "Laptop",
            "price": price,
            "quantity": 1
        }]

    with pytest.raises(TypeError):
        create_order(user_id, items)

@pytest.mark.parametrize("price" ,[
    -1111,
    -1,
    -9
    ])

def test_create_order_negative_price_parametrize(price):
    user=register_user("Ivan", 20, "ivan@mail.com", "Python!123")
    user_id=user["user_id"]

    items = [{
            "name": "Laptop",
            "price": price,
            "quantity": 1
        }]

    with pytest.raises(ValueError):
        create_order(user_id, items)

@pytest.mark.parametrize("quantity" ,[
    "1",
    True,
    None,
    [],
    {}
    ])

def test_create_order_invalid_quantity_type_parametrize(quantity):
    user=register_user("Ivan", 20, "ivan@mail.com", "Python!123")
    user_id=user["user_id"]

    items = [{
            "name": "Laptop",
            "price": 1000,
            "quantity": quantity
        }]

    with pytest.raises(TypeError):
        create_order(user_id, items)

@pytest.mark.parametrize("quantity" ,[
    0,
    -1,
    -9
    ])

def test_create_order_negative_quantity_parametrize(quantity):
    user=register_user("Ivan", 20, "ivan@mail.com", "Python!123")
    user_id=user["user_id"]

    items = [{
            "name": "Laptop",
            "price": 1000,
            "quantity": quantity
        }]

    with pytest.raises(ValueError):
        create_order(user_id, items)
