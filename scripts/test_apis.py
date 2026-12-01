
import os
import requests
from dotenv import load_dotenv

# Load API key
load_dotenv()

API_KEY = os.getenv("TWELVE_DATA_API_KEY")

if not API_KEY:
    raise ValueError("API key not found in .env")

print("Testing Twelve Data...")

url = "https://api.twelvedata.com/time_series"

params = {
    "symbol": "AAPL",
    "interval": "1day",
    "outputsize": 5
}

headers = {
    "Authorization": f"apikey {API_KEY}"
}

response = requests.get(
    url,
    params=params,
    headers=headers,
    timeout=30
)

response.raise_for_status()

data = response.json()

if data.get("status") == "error":
    raise RuntimeError(data)

print("Twelve Data connection successful!")
print("Stock:", data["meta"]["symbol"])
print("Latest available record:")
print(data["values"][0])

print("\nTesting Frankfurter...")

forex_url = "https://api.frankfurter.dev/v2/rates"

forex_params = {
    "base": "EUR",
    "quotes": "USD,INR"
}

forex_response = requests.get(
    forex_url,
    params=forex_params,
    timeout=30
)

forex_response.raise_for_status()

print("Frankfurter connection successful!")
print(forex_response.json())

print("\nBoth APIs tested successfully!")
