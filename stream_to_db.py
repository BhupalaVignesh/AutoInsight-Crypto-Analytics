import asyncio
import json
import os
import psycopg2
import websockets
import math
from dotenv import load_dotenv

load_dotenv()

URL = "wss://ws-feed.exchange.coinbase.com"

PRODUCTS = ["BTC-USD", "ETH-USD", "SOL-USD"]
def validate_ticker(data):

    # Check cryptocurrency
    if data.get("product_id") not in PRODUCTS:
        return False

    # Check required fields
    if not data.get("price") or not data.get("time"):
        return False

    try:
        price = float(data["price"])
        volume = float(data["volume_24h"])

    except (ValueError, TypeError, KeyError):
        return False

    # Validate numerical values
    if not math.isfinite(price) or not math.isfinite(volume):
        return False

    if price <= 0 or volume < 0:
        return False

    return True

def connect_database():

    connection = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    print("Successfully connected to PostgreSQL!")

    return connection


async def receive_and_store_data():

    connection = connect_database()
    cursor = connection.cursor()

    try:

        print("Connecting to Coinbase...")

        async with websockets.connect(URL) as websocket:

            print("Successfully connected to Coinbase!")

            subscribe_message = {
                "type": "subscribe",
                "product_ids": PRODUCTS,
                "channels": ["ticker"]
            }

            await websocket.send(json.dumps(subscribe_message))

            print("Receiving and storing live cryptocurrency data...\n")

            while True:

                message = await websocket.recv()
                data = json.loads(message)

                if data.get("type") == "ticker":
                    if not validate_ticker(data):
                        print("Invalid market data received. Skipping...")
                        continue
                    query = """
                    INSERT INTO market_data
                    (product_id, price, volume_24h, event_time)
                    VALUES (%s, %s, %s, %s)
                    """

                    values = (
                        data.get("product_id"),
                        data.get("price"),
                        data.get("volume_24h"),
                        data.get("time")
                    )

                    try:
                        cursor.execute(query, values)
                        connection.commit()

                        print(
                            f"Saved: {data['product_id']} | "
                            f"Price: {data['price']}"
                        )

                    except Exception as error:
                        connection.rollback()
                        print("Database insertion error:", error)

    finally:

        cursor.close()
        connection.close()

        print("Database connection closed.")


if __name__ == "__main__":

    try:
        asyncio.run(receive_and_store_data())

    except KeyboardInterrupt:
        print("\nData streaming stopped.")