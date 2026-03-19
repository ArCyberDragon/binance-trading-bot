def place_order(client, symbol, side, order_type, quantity, price=None):
    """
    Places a MARKET or LIMIT spot order on Binance Testnet.

    Args:
        client      : Binance client instance
        symbol      : Trading pair e.g. 'BTCUSDT'
        side        : 'BUY' or 'SELL'
        order_type  : 'MARKET' or 'LIMIT'
        quantity    : Amount to trade
        price       : Required for LIMIT orders

    Returns:
        dict: Order response from Binance API
    """
    try:
        if order_type == "MARKET":
            order = client.create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity,
            )

        elif order_type == "LIMIT":
            order = client.create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC",
            )

        else:
            raise ValueError(f"Unsupported order type: '{order_type}'")

        return order

    except Exception as e:
        raise Exception(f"Order failed: {str(e)}")


def cancel_order(client, symbol, order_id):
    """
    Cancels an open spot order by order ID.

    Args:
        client   : Binance client instance
        symbol   : Trading pair e.g. 'BTCUSDT'
        order_id : The order ID to cancel

    Returns:
        dict: Cancellation response from Binance API
    """
    try:
        result = client.cancel_order(symbol=symbol, orderId=order_id)
        return result
    except Exception as e:
        raise Exception(f"Cancel failed: {str(e)}")


def get_open_orders(client, symbol):
    """
    Fetches all open spot orders for a given symbol.

    Args:
        client : Binance client instance
        symbol : Trading pair e.g. 'BTCUSDT'

    Returns:
        list: List of open order dicts
    """
    try:
        return client.get_open_orders(symbol=symbol)
    except Exception as e:
        raise Exception(f"Failed to fetch orders: {str(e)}")


def get_position(client, symbol):
    """
    Fetches current spot account balance for the base asset of a symbol.
    e.g. for BTCUSDT → returns BTC balance info.

    Args:
        client : Binance client instance
        symbol : Trading pair e.g. 'BTCUSDT'

    Returns:
        dict: Asset balance info (free, locked)
    """
    try:
        # Extract base asset from symbol e.g. BTCUSDT → BTC
        base_asset = symbol.replace("USDT", "").replace("BUSD", "")
        account = client.get_account()
        balances = account.get("balances", [])
        for b in balances:
            if b["asset"] == base_asset:
                return b
        return {}
    except Exception as e:
        raise Exception(f"Failed to fetch balance: {str(e)}")
