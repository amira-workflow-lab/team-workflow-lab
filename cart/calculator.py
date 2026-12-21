"""Calculations for a shopping cart."""
CURRENCY ="USD"
def order_total(items: list[dict]) -> float:
    """Return the total price of a cart.
    
    Each item is a dict with "price" (per unit) and "quantity".
    """
    total = 0.0
    for item in items:
        if item["quantity"] <=0:
            raise ValueError("quantity must be greater than 0")
        total +=item["price"] * item["quantity"]
    return round(total,2)

def apply_discount(total: float, percent: float) -> float:
    """Return the total after taking off a percentage discount."""

    if percent < 0 or percent > 100:
        raise ValueError("percent must be between 0 and 100")
    return round(total * (1 - percent / 100),2)