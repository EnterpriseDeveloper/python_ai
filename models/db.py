from typing_extensions import TypedDict


class MarketRowDB(TypedDict):
    symbol: str
    price: float
    id: str
    date: int
