import time
import requests
import duckdb
from datetime import datetime

def fetch_top_games():
    url = "https://steamspy.com/api.php?request=top100in2weeks"
    response = requests.get(url)
    data = response.json()
    return data

def save_to_db(data):
    rows = []
    for appid, game in list(data.items())[:100]:
        rows.append(
            (
                str(appid),
                game["name"],
                game["ccu"],
                int(game["price"]) / 100,
                game["owners"],
                game["positive"],
                game["negative"],
                datetime.now(),
            )
        )

    with duckdb.connect("data/steam.duckdb") as conn:
        conn.executemany(
            "INSERT INTO raw_games (appid, name, concurrent_players, price_usd, owners, positive_reviews, negative_reviews, fetched_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            rows,
        )

    print(f"Saved {len(rows)} games to database!")


def fetch_game_prices(appids):
    rows = []
    for appid in appids[:20]:  # stay under Steam API rate limits
        url = f"https://store.steampowered.com/api/appdetails?appids={appid}&filters=price_overview&cc=us"
        response = requests.get(url)
        try:
            data = response.json()
            game_data = data.get(str(appid), {})
            if game_data.get("success") and game_data.get("data"):
                price_data = game_data["data"].get("price_overview")
                if price_data:
                    rows.append(
                        (
                            str(appid),
                            price_data["final"] / 100,
                            datetime.now(),
                        )
                    )
        except ValueError:
            pass

        time.sleep(0.5)
    return rows

def save_prices_to_db(rows):
    with duckdb.connect("data/steam.duckdb") as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS raw_prices (
                appid VARCHAR,
                price_usd FLOAT,
                fetched_at TIMESTAMP
            )
        """)
        conn.executemany("INSERT INTO raw_prices VALUES (?, ?, ?)", rows)

    print(f"Saved {len(rows)} prices to database!")


if __name__ == "__main__":
    data = fetch_top_games()
    save_to_db(data)
    appids = list(data.keys())[:20]
    prices = fetch_game_prices(appids)
    save_prices_to_db(prices)