"""Calculate line totals in cents."""


def total_cents(unit_price: int, quantity: int) -> int:
    """Return the cost of a positive number of items."""
    if type(unit_price) is not int or type(quantity) is not int:
        raise TypeError("price and quantity must be integers")
    if unit_price < 0 or quantity < 1:
        raise ValueError("expected a nonnegative price and positive quantity")
    return unit_price * quantity
