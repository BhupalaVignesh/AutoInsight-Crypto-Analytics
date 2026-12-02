import asyncio
import json
import websockets

# Coinbase WebSocket URL
URL = "wss://ws-feed.exchange.coinbase.com"

# Products we want to monitor
PRODUCTS = ["BTC-USD", "ETH-USD", "SOL-USD"]


async def receive_market_data():

    print("Connecting to Coinbase...")

    async with websockets.connect(URL) as websocket:

        print("Successfully connected to Coinbase!")
        print("Waiting for live cryptocurrency prices...\n")

        # Subscribe to ticker channel
        subscribe_message = {
            "type": "subscribe",
            "product_ids": PRODUCTS,
            "channels": ["ticker"]
        }

        await websocket.send(json.dumps(subscribe_message))

        # Receive live messages
        while True:

            message = await websocket.recv()
            data = json.loads(message)

            if data.get("type") == "ticker":

                print("--------------------------------")
                print("Cryptocurrency:", data["product_id"])
                print("Price:", data["price"])
                print("24H Volume:", data["volume_24h"])
                print("Time:", data["time"])


if __name__ == "__main__":

    try:
        asyncio.run(receive_market_data())

    except KeyboardInterrupt:
        print("\nConnection stopped.")