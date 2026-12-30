from decimal import Decimal

def total(subtotal: int, premium: bool) -> Decimal:
    if subtotal > 100 and premium:
        return Decimal(subtotal) * Decimal("0.85")
    return Decimal(subtotal)
