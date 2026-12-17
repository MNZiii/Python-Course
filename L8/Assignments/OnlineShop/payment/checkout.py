from products.price import calculate_price
from products.discount import apply_discount


def checkout(price: float, quantity: int, percent: float) -> float:
    """Calculate final price."""
    total = calculate_price(price, quantity)
    final_price = apply_discount(total, percent)

    return final_price
