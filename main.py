import time
import requests
import itertools
from datetime import datetime
from marketholiday import isMarketHoliday

API_KEY = "9ea260d2618f4e299660049852767430"
TELEGRAM_TOKEN = "8176177679:AAEquBEWA2w8XVRayBl-cVyQ-sSOkkcVG90"
CHAT_ID = "-1002954804324"

pairs = [
    "EUR/USD", "GBP/USD", "USD/JPY", "USD/CHF", "AUD/USD", "USD/CAD", "NZD/USD",
    "EUR/GBP", "EUR/JPY", "EUR/CHF", "EUR/AUD", "EUR/CAD", "GBP/JPY", "GBP/CHF",
    "GBP/AUD", "GBP/CAD", "AUD/JPY", "AUD/CAD", "AUD/NZD", "CAD/JPY", "CAD/CHF",
    "NZD/JPY", "NZD/CAD", "GBP/NZD", "XAU/USD", "XAG/USD", "WTI", "BRENT",
    "BTC/USD", "ETH/USD", "LTC/USD", "XRP/USD", "ADA/USD", "LINK/USD", "AAVE/USD",
    "UNI/USD", "BCH/USD", "SOL/USD", "TON/USD", "BAR/USD", "FET/USD", "MKR/USD",
    "WOO/USD", "TRU/USD", "ICP/USD", "KSM/USD", "RSR/USD", "LPT/USD", "VET/USD",
    "AAPL", "TSLA", "AMZN", "GOOGL", "MSFT", "META", "NVDA", "NFLX"
]

def format_power_bar(score):
    filled = int(score / 10)
    return "█" * filled + "░" * (10 - filled)

def send_signal(pair, direction, power_score):
    now = datetime.now().strftime("%H:%M")
    bar = format_power_bar(power_score)
    if direction == "UP":
        emoji = "🟢"
    elif direction == "DOWN":
        emoji = "🔴"
    else:
        emoji = "🟡"
        direction = "No Signal"
    msg = (
        "🔐 PRO Signal\n"
        f"📍 {pair} - 1min\n"
        f"⚡ Power: {bar} {power_score}/100\n"
        f"{emoji} {direction}"
    )
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    requests.post(url, json={"chat_id": CHAT_ID, "text": msg})

def analyze_symbol(symbol):
    import random
    score = random.randint(0, 100)
    if score < 20:
        return "No Signal", 0
    return ("UP" if score % 2 == 0 else "DOWN"), score

def main():
    group_size = 8
    loop = itertools.cycle([pairs[i:i+group_size] for i in range(0, len(pairs), group_size)])
    while True:
        current_group = next(loop)
        for symbol in current_group:
            is_stock = symbol in ["AAPL", "TSLA", "AMZN", "GOOGL", "MSFT", "META", "NVDA", "NFLX"]
            if isMarketHoliday(datetime.now(), is_stock):
                continue
            direction, score = analyze_symbol(symbol)
            send_signal(symbol, direction, score)
        time.sleep(60)

if __name__ == "__main__":
    main()
