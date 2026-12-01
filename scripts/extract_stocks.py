
import os
import requests
import pandas as pd
from dotenv import load_dotenv

# Load API credentials
load_dotenv()

API_KEY = os.getenv("TWELVE_DATA_API_KEY")

if not API_KEY:
    raise ValueError("Twelve Data API key missing from .env")

# Project configuration
START_DATE = "2024-11-29"
END_DATE = "2026-11-30"

STOCKS = {
    "AAPL": "Apple",
    "MSFT": "Microsoft",
    "NVDA": "NVIDIA"
}

URL = "https://api.twelvedata.com/time_series"

all_stocks = []

for symbol, company in STOCKS.items():

    print(f"\nDownloading {company} ({symbol})...")

    params = {
        "symbol": symbol,
        "interval": "1day",
        "start_date": START_DATE,
        "end_date": END_DATE,
        "order": "ASC",
        "adjust": "all",
        "apikey": API_KEY
    }

    response = requests.get(
        URL,
        params=params,
        timeout=60
    )

    response.raise_for_status()

    result = response.json()

    if result.get("status") == "error":
        raise RuntimeError(
            f"API error for {symbol}: {result}"
        )

    if "values" not in result:
        raise RuntimeError(
            f"No historical values returned for {symbol}: {result}"
        )

    df = pd.DataFrame(result["values"])

    df["symbol"] = symbol
    df["company"] = company

    all_stocks.append(df)

    print(f"Downloaded {len(df)} records for {symbol}")

# Combine all three companies
stock_data = pd.concat(
    all_stocks,
    ignore_index=True
)

# Rename columns
stock_data = stock_data.rename(
    columns={
        "datetime": "trade_date",
        "open": "open_price",
        "high": "high_price",
        "low": "low_price",
        "close": "close_price",
        "volume": "trading_volume"
    }
)

# Convert data types
stock_data["trade_date"] = pd.to_datetime(
    stock_data["trade_date"]
)

price_columns = [
    "open_price",
    "high_price",
    "low_price",
    "close_price"
]

for column in price_columns:
    stock_data[column] = pd.to_numeric(
        stock_data[column],
        errors="coerce"
    )

stock_data["trading_volume"] = pd.to_numeric(
    stock_data["trading_volume"],
    errors="coerce"
)

# Sort chronologically
stock_data = stock_data.sort_values(
    ["symbol", "trade_date"]
)

# Remove duplicate stock/date combinations
stock_data = stock_data.drop_duplicates(
    subset=["symbol", "trade_date"]
)

# Save CSV
output_path = "data/stock_prices_raw.csv"

stock_data.to_csv(
    output_path,
    index=False
)

print("\nSTOCK DATA EXTRACTION COMPLETED")
print("--------------------------------")
print("Total records:", len(stock_data))
print("Companies:", stock_data["symbol"].nunique())
print("Date range:",
      stock_data["trade_date"].min(),
      "to",
      stock_data["trade_date"].max())

print("\nRecords per company:")
print(stock_data.groupby("symbol").size())

print("\nSaved file:", output_path)
