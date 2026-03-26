import os
from binance.client import Client
from dotenv import load_dotenv

load_dotenv()

def get_client():
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_SECRET_KEY")

    client = Client(api_key, api_secret)
    
    # IMPORTANT: Set Futures Testnet
    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    return client