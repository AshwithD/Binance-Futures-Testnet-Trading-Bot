from bot.client import get_binance_client
from bot.validators import (validate_quantity, validate_price, validate_side, validate_order_type)
from bot.logging_config import logger
from binance.exceptions import BinanceAPIException

client = get_binance_client()

def place_market_order(symbol, side, quantity):
    try:
        validate_side(side)
        validate_quantity(quantity)

        logger.info(f"Placing MARKET {side} order: {symbol} {quantity}")
        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )
        logger.info(f"Response: {response}")
        return response
    
    except BinanceAPIException as e:
        logger.error(f"Binance API Exception: {e.message}")
        raise
    except Exception as e:
        logger.error(f"Exception while placing market order: {e}")
        raise


def place_limit_order(symbol, side, quantity, price):
    try:
        validate_side(side)
        validate_quantity(quantity)
        validate_price(price)

        logger.info(f"Placing LIMIT {side} {symbol} {quantity} @ {price}")
        response= client.futures_create_order(
                            symbol=symbol,
                            side=side,
                            type="LIMIT",
                            timeInForce="GTC",
                            quantity=quantity,
                            price=price
                            )
        logger.info(f"Order successful: {response}")
        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API error: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        raise
