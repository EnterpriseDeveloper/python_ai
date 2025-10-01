from typing import List
from typing_extensions import TypedDict


class MarketRow(TypedDict):
    symbol: str
    price: float


class PriceData(TypedDict):
    prices: List[MarketRow]
