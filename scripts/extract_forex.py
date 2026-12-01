
import requests
import pandas as pd

# Historical date range
START_DATE = "2024-11-29"
END_DATE = "2026-11-30"

URL = "https://api.frankfurter.dev/v2/rates"

# Currency pairs grouped by base currency
CURRENCY_PAIRS = {
    "EUR": ["USD", "INR"],
    "USD": ["INR"]
}

all_rates = []

for base_currency, quotes in CURRENCY_PAIRS.items():

    print(f"\nDownloading {base_currency} exchange rates...")

    params = {
        "from": START_DATE,
        "to": END_DATE,
        "base": base_currency,
        "quotes": ",".join(quotes)
    }

    response = requests.get(
        URL,
        params=params,
        timeout=60
    )

    response.raise_for_status()

    result = response.json()

    if not result:
        raise RuntimeError(
            f"No exchange rates returned for {base_currency}"
        )

    df = pd.DataFrame(result)

    all_rates.append(df)

    print(
        f"Downloaded {len(df)} exchange rate observations"
    )

# Combine all currency observations
forex_data = pd.concat(
    all_rates,
    ignore_index=True
)

# Rename columns
forex_data = forex_data.rename(
    columns={
        "date": "rate_date",
        "base": "base_currency",
        "quote": "quote_currency",
        "rate": "exchange_rate"
    }
)

# Convert data types
forex_data["rate_date"] = pd.to_datetime(
    forex_data["rate_date"]
)

forex_data["exchange_rate"] = pd.to_numeric(
    forex_data["exchange_rate"],
    errors="coerce"
)

# Sort and remove duplicates
forex_data = forex_data.sort_values(
    ["base_currency", "quote_currency", "rate_date"]
)

forex_data = forex_data.drop_duplicates(
    subset=[
        "rate_date",
        "base_currency",
        "quote_currency"
    ]
)

# Save CSV
output_path = "data/forex_rates_raw.csv"

forex_data.to_csv(
    output_path,
    index=False
)

print("\nFOREX DATA EXTRACTION COMPLETED")
print("--------------------------------")
print("Total records:", len(forex_data))

print("\nRecords per currency pair:")
print(
    forex_data.groupby(
        ["base_currency", "quote_currency"]
    ).size()
)

print("\nSaved file:", output_path)
