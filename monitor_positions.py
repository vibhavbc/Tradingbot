from kiteconnect import KiteConnect
import time
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("API_KEY")
ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")

TARGET_PROFIT = 6000

kite = KiteConnect(api_key=API_KEY)
kite.set_access_token(ACCESS_TOKEN)

while True:

    positions = kite.positions()["net"]

    active_positions = [
        p for p in positions
        if p["quantity"] != 0
    ]

    total_pnl = sum(p["pnl"] for p in active_positions)

    print("\n----------------------")
    print(f"Total Active Positions: {len(active_positions)}")
    print(f"Combined PnL: {total_pnl}")

    for p in active_positions:
        print(
            f"{p['tradingsymbol']} | "
            f"Qty={p['quantity']} | "
            f"PnL={p['pnl']}"
        )

    if total_pnl >= TARGET_PROFIT:
        print(
            f"\nTarget reached: {total_pnl}"
        )
        print(
            "Would exit all positions."
        )
        break

    time.sleep(5)