import pandas as pd
from config import EMA_FAST, EMA_SLOW

def get_signal(candles):
    closes = pd.Series([float(c[4]) for c in candles])

    if len(closes) < EMA_SLOW + 2:
        return None

    fast = closes.ewm(span=EMA_FAST, adjust=False).mean()
    slow = closes.ewm(span=EMA_SLOW, adjust=False).mean()

    previous_fast = fast.iloc[-2]
    previous_slow = slow.iloc[-2]

    current_fast = fast.iloc[-1]
    current_slow = slow.iloc[-1]

    if previous_fast <= previous_slow and current_fast > current_slow:
        return "BUY"

    if previous_fast >= previous_slow and current_fast < current_slow:
        return "SELL"

    return None
