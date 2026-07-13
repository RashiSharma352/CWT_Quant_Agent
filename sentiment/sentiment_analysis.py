import sqlite3
from datetime import datetime


DATABASE = "database/trading.db"


bullish_words = [
    "buy",
    "bullish",
    "profit",
    "gain",
    "up",
    "long",
    "moon",
    "rally",
    "breakout"
]


bearish_words = [
    "sell",
    "bearish",
    "loss",
    "drop",
    "down",
    "short",
    "crash",
    "risk"
]


def create_table():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sentiment_index (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        bullish_count INTEGER,
        bearish_count INTEGER,
        sentiment_score REAL,
        timestamp TEXT
    )
    """)

    conn.commit()
    conn.close()



def analyze_sentiment():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("SELECT title FROM reddit_posts")

    posts = cursor.fetchall()

    bullish = 0
    bearish = 0


    for post in posts:

        title = post[0].lower()

        for word in bullish_words:
            if word in title:
                bullish += 1

        for word in bearish_words:
            if word in title:
                bearish += 1


    total = bullish + bearish

    if total > 0:
        sentiment_score = bullish / total
    else:
        sentiment_score = 0


    print("Bullish:", bullish)
    print("Bearish:", bearish)
    print("Retail Sentiment Index:", round(sentiment_score,2))


    cursor.execute("""
    INSERT INTO sentiment_index
    (bullish_count, bearish_count, sentiment_score, timestamp)
    VALUES (?, ?, ?, ?)
    """,
    (
        bullish,
        bearish,
        sentiment_score,
        datetime.now()
    ))


    conn.commit()
    conn.close()

    print("Sentiment saved to database!")



if __name__ == "__main__":
    create_table()
    analyze_sentiment()