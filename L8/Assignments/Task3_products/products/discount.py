def apply_discount(price: float, percent: float) -> float:
    """Calculate discounted price."""
    return price - (price * percent / 100)
