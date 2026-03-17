import requests
import json
from datetime import datetime, UTC
from google.cloud import storage

URL = "https://api.coingecko.com/api/v3/coins/markets"

PARAMS = {
    "vs_currency": "usd",
    "order": "market_cap_desc",
    "per_page": 50,
    "page": 1,
    "sparkline": "false"
}

def extract_data():
    response = requests.get(URL, params=PARAMS, timeout=30)
    response.raise_for_status()
    return response.json()

def upload_to_gcs(data):

    client = storage.Client()
    bucket = client.bucket("crypto-data-lake-paludo")

    now = datetime.now(UTC)

    path = (
        f"raw/crypto_prices/"
        f"year={now.year}/"
        f"month={now.month:02d}/"
        f"day={now.day:02d}/"
        f"data_{now.strftime('%H%M%S')}.json"
    )

    blob = bucket.blob(path)

    blob.upload_from_string(
        json.dumps(data),
        content_type = "application/json"
    )

    print("Upload feito: {path}")

def main():

    data = extract_data()
    upload_to_gcs(data)

if __name__ == "__main__":
    main()
