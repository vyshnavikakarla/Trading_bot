def normalize_inputs(symbol, side, order_type):
    return symbol.upper(), side.upper(), order_type.upper()


def validate_side(side):
    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")


def validate_order_type(order_type):
    if order_type not in ["MARKET", "LIMIT", "STOP_MARKET"]:
        raise ValueError("Order type must be MARKET, LIMIT, or STOP_MARKET")


def validate_quantity(quantity):
    if float(quantity) <= 0:
        raise ValueError("Quantity must be greater than 0")


def validate_price(price, order_type):
    if order_type in ["LIMIT", "STOP_MARKET"]:
        if price is None or float(price) <= 0:
            raise ValueError(f"{order_type} requires a valid price")


def validate_leverage(leverage):
    if leverage is not None:
        if int(leverage) < 1 or int(leverage) > 125:
            raise ValueError("Leverage must be between 1 and 125")