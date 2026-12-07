import pytest
from app.discounts import calculate_discount

# Параметризация позитивных тестов для применения скидки 
@pytest.mark.parametrize("price, discount, expected", [
    (1000, 30, 700),
    (250.5, 20, 200.4),
    (380, 25.7, 282.34),
    (0, 40, 0),
    (1000, 0, 1000),
    (1000, 70, 300),
    (505.67, 69, 156.7577)

])

# Негативные тесты оставил без параметризации в качестве примера 
def test_discount(price, discount, expected):
    result=calculate_discount(
        price=price, 
        discount=discount
    )

    assert result == pytest.approx(expected)

def test_discount_invalid_price():
    with pytest.raises(ValueError):
        calculate_discount(price=-1400, discount=1)

def test_discount_invalid_discount():
    with pytest.raises(ValueError):
        calculate_discount(price=5000, discount=-1)

def test_discount_exceed_max_discount():
     with pytest.raises(ValueError):
        calculate_discount(price=4600, discount=71)

# Параметризация негативных тестов для применения скидки с ошибкой по типу
@pytest.mark.parametrize("price, discount", [
    ("1000", 30),
    (1000, "30"),
    (True, 30),
    (1000, True),
    (False, 30),
    ({}, 30),
    (1000, []),
    (None, 30)
])

def test_discount_invalid_type(price, discount):
    with pytest.raises(TypeError):
       calculate_discount(
            price=price, 
            discount=discount
        ) 

