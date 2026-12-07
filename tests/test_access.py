import pytest
from app.access import check_access


def test_customer_can_view_product():
    result = check_access("customer", "view_product")

    assert result is True

def test_customer_cannot_delete_product():
    with pytest.raises(PermissionError):
        check_access("customer", "delete_product")

def test_admin_can_delete_product():
    result = check_access("admin", "delete_product")
    
    assert result is True

def test_admin_cannot_add_to_favorites():
    with pytest.raises(PermissionError):
        check_access("admin", "add_to_favorites")

def test_unknown_role():
    with pytest.raises(ValueError):
        check_access("manager", "view_product")

# Параметризация разрешенных действий покупателя
@pytest.mark.parametrize("action", [
    "view_product", 
    "create_order", 
    "view_own_orders", 
    "update_own_profile", 
    "update_own_reviews",
    "add_to_cart",
    "remove_from_cart",
    "clear_cart",
    "add_to_favorites",
    "rate_product",
    "request_return",
    "cancel_order"   
])

def test_customer_permission(action):
    result=check_access(
        role="customer",
        action=action
    )
    
    assert result is True

# Параметризация неразрешенных действий покупателя
@pytest.mark.parametrize("action", [
    "delete_product", 
    "update_product", 
    "set_discount", 
    "manage_all_orders", 
    "update_user_profile", 
    "manage_all_reviews",
    "manage_users",
    "manage_user_carts",
    "restrict_user"   
])

def test_customer_cannot_permission(action):
    with pytest.raises(PermissionError):
        check_access(
        role="customer",
        action=action
        )

# Параметризация разрешенных действий администратора
@pytest.mark.parametrize("action", [
      "view_product", 
      "delete_product", 
      "create_product", 
      "update_product", 
      "set_discount", 
      "create_order", 
      "manage_all_orders", 
      "update_user_profile", 
      "manage_all_reviews",
      "manage_users",
      "manage_user_carts",
      "restrict_user"
    ])

def test_admin_permissions(action):
    result=check_access(
        role="admin",
        action=action
    )

    assert result is True

# Параметризация неразрешенных действий администратора 
@pytest.mark.parametrize("action", [
 
    "update_own_profile", 
    "update_own_reviews",
    "add_to_cart",
    "remove_from_cart",
    "clear_cart",
    "add_to_favorites",
    "rate_product",
    "request_return",
    "cancel_order"  
])

def test_admin_cannot_permission(action):
    with pytest.raises(PermissionError):
        check_access(
        role="admin",
        action=action
        )