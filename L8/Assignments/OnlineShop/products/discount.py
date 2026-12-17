def apply_discount(price: float, percent: float) -> float:
    """Calculate price after discount."""
    return price - (price * percent / 100)
