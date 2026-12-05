import time
from config import SYMBOLS
from market_data import get_closed_candles, get_latest_price
from strategy import get_signal

print("BINANCE DEMO BOT - MARKET DATA TEST")
print("Reading public market prices. No orders will be placed.")

while True:
    for symbol in SYMBOLS:
        try:
            candles = get_closed_candles(symbol)
            price = get_latest_price(symbol)
            signal = get_signal(candles)

            print(
                f"{symbol} | Price: {price} | "
                f"Signal: {signal or 'WAIT'}"
            )

        except Exception as error:
            print(f"{symbol} error: {error}")

    time.sleep(60)
