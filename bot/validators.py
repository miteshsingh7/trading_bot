VALID_SIDES = ("BUY", "SELL")
VALID_ORDER_TYPES = ("MARKET", "LIMIT")


def validate_order_params(symbol, side, order_type, quantity, price=None):
    errors = []

    if not symbol or not symbol.isalpha():
        errors.append(f"Invalid symbol: '{symbol}'. Must be alphabetic (e.g. BTCUSDT).")

    if side.upper() not in VALID_SIDES:
        errors.append(f"Invalid side: '{side}'. Must be BUY or SELL.")

    if order_type.upper() not in VALID_ORDER_TYPES:
        errors.append(f"Invalid order type: '{order_type}'. Must be MARKET or LIMIT.")

    try:
        qty = float(quantity)
        if qty <= 0:
            errors.append("Quantity must be greater than zero.")
    except (ValueError, TypeError):
        errors.append(f"Invalid quantity: '{quantity}'.")

    if order_type.upper() == "LIMIT":
        if price is None:
            errors.append("Price is required for LIMIT orders.")
        else:
            try:
                p = float(price)
                if p <= 0:
                    errors.append("Price must be greater than zero.")
            except (ValueError, TypeError):
                errors.append(f"Invalid price: '{price}'.")

    return errors
