from binance.exceptions import BinanceAPIException
from bot.client import client
from bot.logging_config import logger


def place_market_order(symbol, side, quantity):
    try:
        logger.info(
            f"Placing MARKET order: {side} {quantity} {symbol}"
        )

        response = client.futures_create_order(
    symbol=symbol,
    side=side,
    type="STOP_MARKET",
    stopPrice=stop_price,
    quantity=quantity,
    workingType="MARK_PRICE"
)

        logger.info(f"Response: {response}")

        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Error: {e}")
        raise

    except Exception as e:
        logger.error(f"Unexpected Error: {e}")
        raise


def place_limit_order(symbol, side, quantity, price):
    try:
        logger.info(
            f"Placing LIMIT order: {side} {quantity} {symbol} @ {price}"
        )

        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )

        logger.info(f"Response: {response}")

        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Error: {e}")
        raise

    except Exception as e:
        logger.error(f"Unexpected Error: {e}")
        raise

def place_stop_market_order(
        symbol,
        side,
        quantity,
        stop_price):

    try:

        logger.info(
            f"Placing STOP MARKET order: "
            f"{side} {quantity} {symbol} @ {stop_price}"
        )

        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="STOP_MARKET",
            stopPrice=stop_price,
            quantity=quantity
        )

        logger.info(f"Response: {response}")

        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Error: {e}")
        raise

    except Exception as e:
        logger.error(f"Unexpected Error: {e}")
        raise