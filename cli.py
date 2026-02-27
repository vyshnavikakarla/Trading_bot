import argparse
import logging

from bot.client import BinanceFuturesClient
from bot.orders import place_order, set_leverage
from bot.validators import (
    normalize_inputs,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
    validate_leverage
)
from bot.logging_config import setup_logging


def main():
    setup_logging()

    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

    parser.add_argument("--symbol", required=True, help="Trading pair (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET, LIMIT, STOP_MARKET")
    parser.add_argument("--quantity", required=True, help="Order quantity")
    parser.add_argument("--price", required=False, help="Price (for LIMIT or STOP_MARKET)")
    parser.add_argument("--leverage", required=False, help="Optional leverage (1-125)")

    args = parser.parse_args()

    try:
        symbol, side, order_type = normalize_inputs(
            args.symbol, args.side, args.type
        )

        validate_side(side)
        validate_order_type(order_type)
        validate_quantity(args.quantity)
        validate_price(args.price, order_type)
        validate_leverage(args.leverage)

        client = BinanceFuturesClient().get_client()

        # Optional leverage setting
        set_leverage(client, symbol, args.leverage)

        print("\n========== ORDER REQUEST ==========")
        print(f"Symbol   : {symbol}")
        print(f"Side     : {side}")
        print(f"Type     : {order_type}")
        print(f"Quantity : {args.quantity}")
        print(f"Price    : {args.price}")
        print(f"Leverage : {args.leverage}")
        print("===================================")

        order = place_order(
            client,
            symbol,
            side,
            order_type,
            args.quantity,
            args.price
        )

        print("\n========== ORDER RESPONSE ==========")
        print(f"Order ID      : {order.get('orderId')}")
        print(f"Status        : {order.get('status')}")
        print(f"Executed Qty  : {order.get('executedQty')}")
        print(f"Avg Price     : {order.get('avgPrice')}")
        print("====================================")

        print("\n✅ Order placed successfully!")

    except Exception as e:
        logging.error(str(e))
        print(f"\n❌ Error: {str(e)}")


if __name__ == "__main__":
    main()