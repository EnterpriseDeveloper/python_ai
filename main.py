from typing import List
from fastapi import FastAPI
from bot import binance
from models import crypto, config, db
from helpers import postgress

app = FastAPI()


@app.get("/ping")
def read_root() -> config.Ping:
    return {"status": "ok"}


@app.get("/get_price")
def get_price() -> crypto.PriceData:
    return {"prices": binance.get_all_prices()}


@app.get("/get_by_symbol/{symbol}")
def get_by_symbol(symbol: str) -> List[db.MarketRowDB]:
    return postgress.fetch_by_symbol(symbol)
