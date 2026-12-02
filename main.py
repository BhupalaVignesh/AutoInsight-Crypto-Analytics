import requests
import os
from dotenv import load_dotenv

# Load API key
load_dotenv()

API_KEY = os.getenv("OPENAQ_API_KEY")

# OpenAQ API endpoint
url = "https://api.openaq.org/v3/locations"

headers = {
    "X-API-Key": API_KEY
}

params = {
    "iso": "IN",
    "limit": 5
}

# Send API request
response = requests.get(
    url,
    headers=headers,
    params=params,
    timeout=30
)

# Check response
if response.status_code == 200:

    data = response.json()

    print("Successfully connected to OpenAQ!")
    print("\nAvailable Monitoring Stations in India:\n")

    for location in data["results"]:

        print("Location:", location["name"])
        print("Location ID:", location["id"])
        print("Last Updated:", location.get("datetimeLast"))
        print("-" * 40)

else:
    print("Connection Failed!")
    print("Status Code:", response.status_code)
    print(response.text)