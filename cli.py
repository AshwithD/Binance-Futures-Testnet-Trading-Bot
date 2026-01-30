# import sys
# from bot.orders import place_market_order, place_limit_order
# from bot.validators import validate_symbol

# def main():
#     if len(sys.argv) < 5:
#         print("Usage: python cli.py SYMBOL SIDE TYPE QUANTITY [PRICE]")
#         return
    
#     symbol = sys.argv[1].upper()
#     side= sys.argv[2].upper()
#     order_type = sys.argv[3].upper()
#     qty = float(sys.argv[4])

#     validate_symbol(symbol)

#     if order_type == "MARKET":
#         result = place_market_order(symbol, side, qty )
    
#     elif order_type == "LIMIT":
#         if len(sys.agv) < 6:
#             print("Limit order requires PRICE")
#             return 
#         price = float(sys.argv[5])
#         result = place_limit_order(symbol, side, qty, price)
#     else:
#         print("Unsupported Order type")
#         return
    
#     print("Order Reslt:", result)

# if __name__=="__main__":
#     main()

import sys
from bot.orders import place_market_order, place_limit_order
from bot.validators import validate_symbol
from binance.exceptions import BinanceAPIException


def print_order_summary(order):
    print("\n✅ Order placed successfully")
    print("-" * 40)
    print(f"Order ID     : {order.get('orderId')}")
    print(f"Symbol       : {order.get('symbol')}")
    print(f"Status       : {order.get('status')}")
    print(f"Executed Qty : {order.get('executedQty')}")
    print(f"Avg Price    : {order.get('avgPrice', 'N/A')}")
    print("-" * 40)


def main():
    try:
        if len(sys.argv) < 5:
            print("Usage: python cli.py SYMBOL SIDE TYPE QUANTITY [PRICE]")
            return

        symbol = sys.argv[1].upper()
        side = sys.argv[2].upper()
        order_type = sys.argv[3].upper()
        qty = float(sys.argv[4])

        validate_symbol(symbol)

        if order_type == "MARKET":
            result = place_market_order(symbol, side, qty)

        elif order_type == "LIMIT":
            if len(sys.argv) < 6:   # ✅ fixed typo
                print("Limit order requires PRICE")
                return
            price = float(sys.argv[5])
            result = place_limit_order(symbol, side, qty, price)

        else:
            print("Unsupported order type. Use MARKET or LIMIT.")
            return

        print_order_summary(result)

    except BinanceAPIException as e:
        print("❌ Binance API Error:", e)

    except ValueError as e:
        print("❌ Invalid input:", e)

    except Exception as e:
        print("❌ Unexpected error:", e)


if __name__ == "__main__":
    main()

