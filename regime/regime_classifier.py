import sqlite3
from datetime import datetime


DATABASE = "database/trading.db"


def get_sentiment():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT sentiment_score 
    FROM sentiment_index
    ORDER BY id DESC
    LIMIT 1
    """)

    result = cursor.fetchone()

    conn.close()

    if result:
        return result[0]
    else:
        return 0.5



def get_volatility():

    # Demo volatility value
    # Later we can replace this with VIX / ATR data

    volatility = 25

    return volatility



def classify_regime(sentiment, volatility):

    if sentiment >= 0.5 and volatility < 20:
        return "Low-Volatility Bullish"


    elif sentiment >= 0.5 and volatility >= 20:
        return "High-Volatility Bullish"


    elif sentiment < 0.5 and volatility < 20:
        return "Low-Volatility Bearish"


    else:
        return "High-Volatility Bearish"



def create_table():

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS market_regime (

        id INTEGER PRIMARY KEY AUTOINCREMENT,
        sentiment_score REAL,
        volatility REAL,
        regime TEXT,
        timestamp TEXT

    )
    """)


    conn.commit()
    conn.close()



def save_regime(sentiment, volatility, regime):

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()


    cursor.execute("""
    INSERT INTO market_regime
    (sentiment_score, volatility, regime, timestamp)

    VALUES (?, ?, ?, ?)

    """,
    (
        sentiment,
        volatility,
        regime,
        datetime.now()
    ))


    conn.commit()
    conn.close()


    print("Regime saved to database!")



if __name__ == "__main__":


    create_table()


    sentiment = get_sentiment()

    volatility = get_volatility()


    regime = classify_regime(
        sentiment,
        volatility
    )


    print("Sentiment Score:", sentiment)

    print("Volatility:", volatility)

    print("Market Regime:", regime)


    save_regime(
        sentiment,
        volatility,
        regime
    )