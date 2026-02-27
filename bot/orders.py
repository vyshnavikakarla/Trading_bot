import logging

def set_leverage(client, symbol, leverage):
    try:
        if leverage:
            client.futures_change_leverage(
                symbol=symbol,
                leverage=int(leverage)
            )
            logging.info(f"Leverage set to {leverage} for {symbol}")
    except Exception as e:
        logging.error(f"Failed to set leverage: {str(e)}")
        raise


def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        logging.info(
            f"Order Request -> Symbol: {symbol}, Side: {side}, "
            f"Type: {order_type}, Qty: {quantity}, Price: {price}"
        )

        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

        elif order_type == "LIMIT":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        elif order_type == "STOP_MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="STOP_MARKET",
                stopPrice=price,
                quantity=quantity
            )

        logging.info(f"Order Response -> {order}")
        return order

    except Exception as e:
        logging.error(f"Order failed: {str(e)}")
        raise