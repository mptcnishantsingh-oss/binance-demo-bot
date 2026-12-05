import requests

BASE_URL = "https://fapi.binance.com"

def get_closed_candles(symbol, limit=100):
    url = f"{BASE_URL}/fapi/v1/klines"

    response = requests.get(
        url,
        params={
            "symbol": symbol,
            "interval": "1m",
            "limit": limit
        },
        timeout=15
    )

    response.raise_for_status()
    candles = response.json()

    # Exclude the currently forming candle
    return candles[:-1]


def get_latest_price(symbol):
    url = f"{BASE_URL}/fapi/v1/ticker/price"

    response = requests.get(
        url,
        params={"symbol": symbol},
        timeout=15
    )

    response.raise_for_status()
    return float(response.json()["price"])
