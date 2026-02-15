import json
import pandas as pd
from sqlalchemy import create_engine
from datetime import datetime


def analytics():

    try:

        with open("latest_raw_data.json", "r") as f:
            raw_data = json.load(f)["data"]

        processed = []

        for coin in raw_data:
            processed.append({
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "name": coin["name"],
                "symbol": coin["symbol"],
                "price": coin["quote"]["USD"]["price"],
                "market_cap": coin["quote"]["USD"]["market_cap"],
                "percent_change_24h": coin["quote"]["USD"]["percent_change_24h"]
            })

        df = pd.DataFrame(processed)


        username = "root"
        password = ""
        host = "localhost"
        database = "crypto_db"

        engine = create_engine(
            f"mysql+pymysql://{username}:{password}@{host}/{database}"
        )


        df.to_sql("crypto_market", engine, if_exists="append", index=False)

        print("\nData stored in MySQL successfully.")


        print("\nTop 5 by Market Cap:")
        print(df.sort_values(by="market_cap", ascending=False).head(5))

        print("\nTop 5 Gainers (24h):")
        print(df.sort_values(by="percent_change_24h", ascending=False).head(5))

        print("\nMost Volatile Coins:")
        df["volatility"] = df["percent_change_24h"].abs()
        print(df.sort_values(by="volatility", ascending=False).head(5))

        print("\nAverage Market Cap:", df["market_cap"].mean())
        print("Average Price:", df["price"].mean())

        return True

    except Exception as e:
        print("Analytics failed:", e)
        return False


if __name__ == "__main__":
    analytics()
