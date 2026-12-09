from app.users import users
import copy

next_order_id = 1
orders = []

def create_order(user_id, items):
    global next_order_id


    if not isinstance(user_id, int) or type(user_id) is bool:
        raise TypeError("Введите целое числовое значение")
    if user_id <= 0:
        raise ValueError("Число должно быть больше 0")

    found_user = None

    for user in users:
        if user["user_id"] == user_id:
            found_user = user
            break

    if found_user is None:
        raise ValueError("Пользователя не найден")

    if not isinstance(items, list):
        raise TypeError("Товары должны быть переданы списком")
    if len(items) < 1:
        raise ValueError("Список должен содержать минимум 1 товар")

    unique_items = []

    for item in items:
        
        if not isinstance(item, dict):
            raise TypeError("Каждый товар должен быть словарём")
        
        if "name" not in item or "price" not in item or "quantity" not in item:
            raise ValueError("Все поля должны быть заполнены")
        if not isinstance(item["name"], str):
            raise TypeError("Название товара должно быть строкой")
        if not item["name"].strip():
            raise ValueError("Название товара не может быть пустым")

        if not isinstance(item["price"], (int, float)) or type(item["price"]) is bool:
            raise TypeError("Цена должна быть целым или дробным числом")
        if item["price"] < 0:
            raise ValueError("Цена должна быть 0 или больше")

        if not isinstance(item["quantity"], int) or type(item["quantity"]) is bool:
            raise TypeError("Количество должно быть целым числом")
        if item["quantity"] <= 0:
            raise ValueError("Количество должно быть больше 0")

        found = False
        
        for unique_item in unique_items:
            item_copy = item.copy()
            unique_item_copy = unique_item.copy()
            item_copy.pop("quantity")
            unique_item_copy.pop("quantity")
        
            if item_copy == unique_item_copy:
                unique_item["quantity"] += item["quantity"]
                found = True
                break
                
        if not found:
            unique_items.append(copy.deepcopy(item))
        
    total_price = sum(unique_item["price"] * unique_item["quantity"] for unique_item in unique_items)

    order = {
        "order_id": next_order_id, 
        "user_id": user_id,
        "items": unique_items,
        "total_price": total_price,
        "status": "new"}

    orders.append(order)
    next_order_id += 1

    return order

        
        
        

