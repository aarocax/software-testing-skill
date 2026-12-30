def fee(weight_grams: int, mode: str) -> int:
    if not 1 <= weight_grams <= 20000:
        raise ValueError("invalid weight")
    if mode not in ("standard", "express"):
        raise ValueError("invalid mode")
    base = 400 if weight_grams < 1000 else 700
    return base + (300 if mode == "express" else 0)
