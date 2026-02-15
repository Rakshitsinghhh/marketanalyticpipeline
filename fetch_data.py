import requests
import os
import json
from datetime import datetime
from dotenv import load_dotenv
from analytics import analytics


load_dotenv()
API_KEY = os.getenv("CMC_API_KEY")

url = "https://pro-api.coinmarketcap.com/v1/cryptocurrency/listings/latest"

headers = {
    "Accept": "application/json",
    "X-CMC_PRO_API_KEY": API_KEY,
}

params = {
    "start": 1,
    "limit": 50,
    "convert": "USD"
}

REQUEST_COUNTER_FILE = "request_counter.txt"
MAX_MONTHLY_REQUESTS = 9500  



def get_request_count():
    if not os.path.exists(REQUEST_COUNTER_FILE):
        with open(REQUEST_COUNTER_FILE, "w") as f:
            f.write("0")
        return 0

    with open(REQUEST_COUNTER_FILE, "r") as f:
        return int(f.read())


def increment_request_count():
    count = get_request_count() + 1
    with open(REQUEST_COUNTER_FILE, "w") as f:
        f.write(str(count))
    return count



def fetch_crypto_data():

    current_count = get_request_count()

    if current_count >= MAX_MONTHLY_REQUESTS:
        print("Monthly API limit almost reached. Stopping requests.")
        return False

    try:
        response = requests.get(
            url,
            headers=headers,
            params=params,
            timeout=10
        )

        if response.status_code != 200:
            print("API Error:", response.status_code)
            return False

        data = response.json()

        filename = "latest_raw_data.json"
        with open(filename, "w") as f:
            json.dump(data, f, indent=4)

        new_count = increment_request_count()

        print("Raw data saved to", filename)
        print("Total API requests used:", new_count)

        return True

    except requests.exceptions.RequestException as e:
        print("Request failed:", e)
        return False



def run_fetch_job():
    print("\nFetching at:", datetime.now())

    success = fetch_crypto_data()

    if success:
        print("Running analytics...")
        analytics()
    else:
        print("Skipping analytics due to fetch failure.")



if __name__ == "__main__":
    run_fetch_job()
