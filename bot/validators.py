VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT"}
MIN_QUANTITY = 0.0001  # Minimum futures order size (adjust per symbol)


def validate_inputs(symbol, side, order_type, quantity, price=None):
    """
    Validates all user inputs before placing an order.

    Args:
        symbol     : Trading pair string e.g. 'BTCUSDT'
        side       : 'BUY' or 'SELL'
        order_type : 'MARKET' or 'LIMIT'
        quantity   : Order size (float)
        price      : Required for LIMIT orders (float or None)

    Raises:
        ValueError: If any input is invalid
    """

    # --- Symbol ---
    if not symbol or not isinstance(symbol, str):
        raise ValueError("Symbol must be a non-empty string e.g. 'BTCUSDT'.")
    symbol = symbol.upper().strip()

    # --- Side ---
    if side not in VALID_SIDES:
        raise ValueError(f"Side must be one of {VALID_SIDES}. Got: '{side}'")

    # --- Order Type ---
    if order_type not in VALID_ORDER_TYPES:
        raise ValueError(
            f"Order type must be one of {VALID_ORDER_TYPES}. Got: '{order_type}'"
        )

    # --- Quantity ---
    if not isinstance(quantity, (int, float)):
        raise ValueError("Quantity must be a number.")
    if quantity <= 0:
        raise ValueError(f"Quantity must be positive. Got: {quantity}")
    if quantity < MIN_QUANTITY:
        raise ValueError(
            f"Quantity is below minimum allowed ({MIN_QUANTITY}). Got: {quantity}"
        )

    # --- Price (LIMIT only) ---
    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders.")
        if not isinstance(price, (int, float)):
            raise ValueError("Price must be a number.")
        if price <= 0:
            raise ValueError(f"Price must be positive. Got: {price}")

    return True
