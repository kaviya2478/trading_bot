import argparse

from bot.orders import (
    place_market_order,
    place_limit_order,
    place_stop_market_order
)

from bot.validators import (
    validate_side,
    validate_order_type
)


def main():

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument(
        "--symbol",
        required=True,
        help="Trading pair (e.g. BTCUSDT)"
    )

    parser.add_argument(
        "--side",
        required=True,
        help="BUY or SELL"
    )

    parser.add_argument(
        "--type",
        required=True,
        help="MARKET, LIMIT or STOP_MARKET"
    )

    parser.add_argument(
        "--quantity",
        required=True,
        type=float
    )

    parser.add_argument(
        "--price",
        type=float,
        help="Limit price"
    )

    parser.add_argument(
        "--stop_price",
        type=float,
        help="Stop price for STOP_MARKET order"
    )

    args = parser.parse_args()

    try:

        symbol = args.symbol.upper()
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)

        print("\n========== ORDER REQUEST ==========")
        print(f"Symbol       : {symbol}")
        print(f"Side         : {side}")
        print(f"Order Type   : {order_type}")
        print(f"Quantity     : {args.quantity}")

        if order_type == "MARKET":

            response = place_market_order(
                symbol,
                side,
                args.quantity
            )

        elif order_type == "LIMIT":

            if args.price is None:
                raise ValueError(
                    "Price is required for LIMIT orders"
                )

            print(f"Price        : {args.price}")

            response = place_limit_order(
                symbol,
                side,
                args.quantity,
                args.price
            )

        elif order_type == "STOP_MARKET":

            if args.stop_price is None:
                raise ValueError(
                    "stop_price is required for STOP_MARKET orders"
                )

            print(f"Stop Price   : {args.stop_price}")

            response = place_stop_market_order(
                symbol,
                side,
                args.quantity,
                args.stop_price
            )

        print("\n========== ORDER RESPONSE ==========")

        if order_type == "STOP_MARKET":

            print(f"Algo ID       : {response.get('algoId')}")
            print(f"Symbol        : {response.get('symbol')}")
            print(f"Type          : {response.get('orderType')}")
            print(f"Side          : {response.get('side')}")
            print(f"Status        : {response.get('algoStatus')}")
            print(f"Quantity      : {response.get('quantity')}")
            print(f"Trigger Price : {response.get('triggerPrice')}")
            print(f"Working Type  : {response.get('workingType')}")
            print(f"Update Time   : {response.get('updateTime')}")

        else:

            print(f"Order ID      : {response.get('orderId')}")
            print(f"Symbol        : {response.get('symbol')}")
            print(f"Type          : {response.get('type')}")
            print(f"Side          : {response.get('side')}")
            print(f"Status        : {response.get('status')}")
            print(f"Original Qty  : {response.get('origQty')}")
            print(f"Executed Qty  : {response.get('executedQty')}")
            print(f"Price         : {response.get('price')}")
            print(f"Update Time   : {response.get('updateTime')}")

        print("\n✅ Order placed successfully!")

    except Exception as e:
        print(f"\n❌ Error: {e}")


if __name__ == "__main__":
    main()