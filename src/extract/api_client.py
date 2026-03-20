import requests
import json
import os
import logging
from datetime import datetime


API_URL = "https://api.coingecko.com/api/v3/coins/markets"
PARAMS = {
    "vs_currency": "usd",
    "order": "market_cap_desc",
    "per_page": 10,
    "page": 1,
    "sparkline": "false"
}
os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/crypto_pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    force=True
)

def fetch_crypto_data():
    try:
        response = requests.get(API_URL, params=PARAMS, timeout = 30)
        response.raise_for_status()
        data = response.json()
        if not isinstance(data,list):
            raise ValueError("Expected API response to be a list")
        logging.info(f"Successfully fetched {len(data)} records from API")
        return data
    except requests.exceptions.RequestException as e:
        logging.error(f"API request failed: {e}")
        return None
    except requests.exceptions.RequestException as e:
        print(f"API request failed: {e}")
        return None
    except ValueError as e:
        logging.error(f"Data validation error: {e}")
        return None

def save_raw_data(data):
    os.makedirs("data/raw", exist_ok = True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_path = f"data/raw/crypto_raw_{timestamp}.json"

    with open(file_path, "w") as file:
        json.dump(data,file, indent=4)
    return file_path

def main():
    logging.info("Starting crypto data extraction job")
    data = fetch_crypto_data()
    if data is None:
        logging.error("No data fetched. Exiting pipeline.")
        return
    file_path = save_raw_data(data)
    #print(f"Fetched{len(data)} records")
    logging.info(f"Raw data saved to {file_path}")
if __name__ == "__main__":
    main()
