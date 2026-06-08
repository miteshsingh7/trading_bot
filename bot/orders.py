import logging
from binance.enums import SIDE_BUY, SIDE_SELL, ORDER_TYPE_MARKET, ORDER_TYPE_LIMIT
from binance.exceptions import BinanceAPIException, BinanceRequestException

logger = logging.getLogger("trading_bot")

SIDE_MAP = {"BUY": SIDE_BUY, "SELL": SIDE_SELL}


def place_market_order(client, symbol, side, quantity):
    logger.info(f"Placing MARKET order: {side} {quantity} {symbol}")

    try:
        response = client.futures_create_order(
            symbol=symbol,
            side=SIDE_MAP[side],
            type=ORDER_TYPE_MARKET,
            quantity=quantity,
        )
        logger.info(f"Order response: {response}")
        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API error: {e.message} (code {e.code})")
        raise
    except BinanceRequestException as e:
        logger.error(f"Request error: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        raise


def place_limit_order(client, symbol, side, quantity, price):
    logger.info(f"Placing LIMIT order: {side} {quantity} {symbol} @ {price}")

    try:
        response = client.futures_create_order(
            symbol=symbol,
            side=SIDE_MAP[side],
            type=ORDER_TYPE_LIMIT,
            quantity=quantity,
            price=price,
            timeInForce="GTC",
        )
        logger.info(f"Order response: {response}")
        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API error: {e.message} (code {e.code})")
        raise
    except BinanceRequestException as e:
        logger.error(f"Request error: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        raise
