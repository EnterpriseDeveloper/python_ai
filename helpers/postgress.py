import time
from typing import List
import uuid
import psycopg2
import os
from dotenv import load_dotenv

from models.db import MarketRowDB

load_dotenv()

DB_NAME = os.getenv("dbname")
DB_USER = os.getenv("user")
DB_PASSWORD = os.getenv("password")
DB_HOST = os.getenv("host")
DB_PORT = os.getenv("port")


def connection():
    conn = psycopg2.connect(
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=DB_PORT
    )
    return conn


def create_table_if_not_exists():
    conn = connection()
    cur = conn.cursor()

    # Create table if it doesn't exist
    cur.execute("""
        CREATE TABLE IF NOT EXISTS market_data (
            id UUID PRIMARY KEY,
            symbol TEXT NOT NULL,
            price NUMERIC NOT NULL,
            date BIGINT NOT NULL
        );
    """)
    conn.commit()
    cur.close()
    conn.close()
    print("✅ Table 'market_data' ensured")


def insert_market_data(symbol: str, price: int):
    # Step 1: Create table if not exists
    create_table_if_not_exists()

    conn = connection()
    cur = conn.cursor()

    unique_id = str(uuid.uuid4())
    epoch_time = int(time.time())  # current timestamp in seconds

    query = "INSERT INTO market_data (id, symbol, price, date) VALUES (%s, %s, %s, %s);"
    cur.execute(query, (unique_id, symbol, price, epoch_time))

    conn.commit()
    print(f"✅ Inserted: {unique_id}, {symbol}, {price}, {epoch_time}")

    cur.close()
    conn.close()
    return unique_id


def fetch_by_symbol(symbol: str) -> List[MarketRowDB]:
    conn = connection()
    cur = conn.cursor()

    query = "SELECT * FROM market_data WHERE symbol = %s;"
    cur.execute(query, (symbol,))

    rows = cur.fetchall()
    result: List[MarketRowDB] = [MarketRowDB(id=row[0], symbol=row[1], price=float(
        row[2]), date=row[3]) for row in rows]

    cur.close()
    conn.close()
    return result
