from kiteconnect import KiteConnect
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("API_KEY")

kite = KiteConnect(api_key=API_KEY)

print(kite.login_url())