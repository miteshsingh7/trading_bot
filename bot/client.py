import os
from binance.client import Client
from dotenv import load_dotenv

FUTURES_DEMO_URL = "https://demo-fapi.binance.com/fapi"


def get_client():
    load_dotenv()

    api_key = os.getenv("BINANCE_TESTNET_API_KEY")
    api_secret = os.getenv("BINANCE_TESTNET_API_SECRET")

    if not api_key or not api_secret:
        raise ValueError("Missing API credentials. Check your .env file.")

    client = Client(api_key, api_secret)
    client.FUTURES_URL = FUTURES_DEMO_URL
    return client
