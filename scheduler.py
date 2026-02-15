import time
from datetime import datetime
from fetch_data import run_fetch_job, get_request_count

INTERVAL_SECONDS = 900
MAX_MONTHLY_REQUESTS = 9500

def run_scheduler():
    print("Scheduler started...")

    while True:
        current_count = get_request_count()

        if current_count >= MAX_MONTHLY_REQUESTS:
            print("Monthly limit reached. Stopping scheduler.")
            break

        print("\nRunning fetch at:", datetime.now())

        run_fetch_job()   # ✅ THIS runs analytics too

        print(f"Sleeping for {INTERVAL_SECONDS // 60} minutes...\n")
        time.sleep(INTERVAL_SECONDS)


if __name__ == "__main__":
    run_scheduler()
