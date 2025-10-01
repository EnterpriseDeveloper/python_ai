import os
import json
from binance import Client
from dotenv import load_dotenv
from models import crypto
from typing import List
from helpers.postgress import insert_market_data


# Load environment variables from .env file
load_dotenv()

# Access them using os.getenv()
api_key = os.getenv("binance_key")
api_secret = os.getenv("binance_secret")

if not api_key or not api_secret:
    raise Exception("No API key or secret found in .env file")

client = Client(api_key, api_secret)

with open("config/tokens.json", "r") as file:
    tokens = json.load(file)


def get_all_prices() -> List[crypto.MarketRow]:
    all_prices = []
    my_tokens = [token["name"] for token in tokens]
    for token in my_tokens:
        price = client.get_symbol_ticker(symbol=f"{token}USDT")
        print(price)
        insert_market_data(price["symbol"], price["price"])
        all_prices.append(price)
    return all_prices
