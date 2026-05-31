from kiteconnect import KiteConnect
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")
request_token = "SkPxXWtYz1Xt5ULvnpKillzGPH39sF5n"

kite = KiteConnect(api_key=API_KEY)

data = kite.generate_session(
    request_token,
    api_secret=API_SECRET
)

print("Access Token:")
print(data["access_token"])