from kiteconnect import KiteConnect
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("API_KEY")
ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")

kite = KiteConnect(api_key=API_KEY)
kite.set_access_token(ACCESS_TOKEN)

positions = kite.positions()["net"]

for p in positions:
    if p["quantity"] != 0:
        print(
            p["tradingsymbol"],
            "Qty:", p["quantity"],
            "PnL:", p["pnl"]
        )