def validate_side(side):
    side = side.upper()

    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")

    return side


def validate_order_type(order_type):
    order_type = order_type.upper()

    if order_type not in ["MARKET", "LIMIT", "STOP_MARKET"]:
        raise ValueError(
        "Order type must be MARKET, LIMIT or STOP_MARKET"
    )

    return order_type


def validate_quantity(quantity):
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")

    return quantity


def validate_price(price):
    if price <= 0:
        raise ValueError("Price must be greater than 0")

    return price