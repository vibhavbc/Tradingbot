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


def exit_position(position):

    qty = abs(position["quantity"])

    if qty == 0:
        return

    if position["quantity"] > 0:
        txn_type = kite.TRANSACTION_TYPE_SELL
    else:
        txn_type = kite.TRANSACTION_TYPE_BUY

    order_id = kite.place_order(
        variety=kite.VARIETY_REGULAR,
        exchange=position["exchange"],
        tradingsymbol=position["tradingsymbol"],
        transaction_type=txn_type,
        quantity=qty,
        product=position["product"],
        order_type=kite.ORDER_TYPE_MARKET
    )

    print(
        f"Exit order sent: "
        f"{position['tradingsymbol']} "
        f"OrderID={order_id}"
    )


while True:

    positions = kite.positions()["net"]

    active_positions = [
        p for p in positions
        if p["quantity"] != 0
    ]

    total_pnl = sum(
        p["pnl"]
        for p in active_positions
    )

    print(
        f"Active Positions={len(active_positions)} "
        f"Combined PnL={total_pnl}"
    )

    if total_pnl >= TARGET_PROFIT:

        print(
            f"Profit target hit: {total_pnl}"
        )

        # Submit all exit orders immediately
        for p in active_positions:
            exit_position(p)

        print(
            "All exit orders submitted."
        )

        break

    time.sleep(5)