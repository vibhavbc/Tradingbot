from kiteconnect import KiteConnect
import pprint

API_KEY = "zw94j4xkj6fcm177"
ACCESS_TOKEN = "fyNgV0eIoT8m2JjtO950NaHCYZzxLRX2"

kite = KiteConnect(api_key=API_KEY)
kite.set_access_token(ACCESS_TOKEN)

positions = kite.positions()

pprint.pprint(positions)