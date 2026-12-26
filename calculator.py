"""Calculate line totals in cents."""


def total_cents(unit_price: int, quantity: int, discount: int = 0) -> int:
    """Apply a whole percentage discount and round the line total half up."""
    if type(unit_price) is not int or type(quantity) is not int:
        raise TypeError("price and quantity must be integers")
    if unit_price < 0 or quantity < 1:
        raise ValueError("expected a nonnegative price and positive quantity")
    if type(discount) is not int:
        raise TypeError("discount must be an integer")
    if not 0 <= discount <= 100:
        raise ValueError("discount must be between 0 and 100")
    return (unit_price * quantity * (100 - discount) + 50) // 100
