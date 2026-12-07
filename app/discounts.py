def calculate_discount(price, discount):
    if not isinstance(price, (int, float)) or type(price) is bool:
        raise TypeError("Price must be int or float")
    
    if not isinstance(discount, (int, float)) or type(discount) is bool:
        raise TypeError("Discount must be int or float")

    if price < 0:
        raise ValueError()

    if discount < 0 or discount > 70:
        raise ValueError()

    end_price = price - (price/100*discount)
    return end_price


