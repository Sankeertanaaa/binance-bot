import logging

def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        logging.info(f"REQUEST -> {symbol} {side} {order_type} qty={quantity} price={price}")

        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
        else:
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

        print("FULL RESPONSE:", order)
        logging.info(f"RESPONSE -> {order}")

        return order

    except Exception as e:
        print("ERROR FROM BINANCE:", e)  
        logging.error(f"ERROR -> {str(e)}")
        raise