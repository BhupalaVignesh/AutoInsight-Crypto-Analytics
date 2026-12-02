from stream_to_db import validate_ticker

# Test 1: Valid data
valid_data = {
    "product_id": "BTC-USD",
    "price": "59596.64",
    "volume_24h": "12000",
    "time": "2026-11-20T21:44:40Z"
}

# Test 2: Invalid cryptocurrency
invalid_product = {
    "product_id": "DOGE-USD",
    "price": "100",
    "volume_24h": "5000",
    "time": "2026-11-20T21:44:40Z"
}

# Test 3: Negative price
invalid_price = {
    "product_id": "BTC-USD",
    "price": "-100",
    "volume_24h": "5000",
    "time": "2026-11-20T21:44:40Z"
}

print("VALID DATA:", validate_ticker(valid_data))
print("INVALID PRODUCT:", validate_ticker(invalid_product))
print("INVALID PRICE:", validate_ticker(invalid_price))