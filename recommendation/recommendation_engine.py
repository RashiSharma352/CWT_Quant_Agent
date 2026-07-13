import sqlite3
import pandas as pd
from datetime import datetime


DATABASE = "database/trading.db"


def create_performance_table():

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS strategy_performance (

        id INTEGER PRIMARY KEY AUTOINCREMENT,
        day TEXT,
        hour INTEGER,
        regime TEXT,
        strategy TEXT,
        performance_score REAL

    )
    """)


    conn.commit()
    conn.close()



def insert_sample_data():

    conn = sqlite3.connect(DATABASE)


    data = [
        ("Monday", 10, "High-Volatility Bearish", "Short_Strategy", 0.82),
        ("Monday", 11, "High-Volatility Bearish", "Mean_Reversion", 0.65),
        ("Tuesday", 10, "Low-Volatility Bullish", "Trend_Following", 0.88),
        ("Tuesday", 14, "Low-Volatility Bullish", "Breakout", 0.75),
        ("Wednesday", 9, "High-Volatility Bullish", "Momentum", 0.91),
        ("Thursday", 13, "Low-Volatility Bearish", "Short_Strategy", 0.79),
        ("Friday", 15, "High-Volatility Bearish", "Mean_Reversion", 0.84)
    ]


    cursor = conn.cursor()


    cursor.executemany("""
    INSERT INTO strategy_performance
    (day, hour, regime, strategy, performance_score)

    VALUES (?, ?, ?, ?, ?)

    """, data)


    conn.commit()
    conn.close()


    print("Strategy performance data inserted!")



def generate_recommendation_matrix():

    conn = sqlite3.connect(DATABASE)


    query = """
    SELECT 
        day,
        hour,
        regime,
        strategy,
        MAX(performance_score) as best_score

    FROM strategy_performance

    GROUP BY day, hour, regime
    """


    df = pd.read_sql_query(query, conn)


    df.to_sql(
        "recommendation_matrix",
        conn,
        if_exists="replace",
        index=False
    )


    conn.close()


    print("\nRecommendation Matrix:")
    print(df)

    print("\nRecommendation saved to database!")



if __name__ == "__main__":

    create_performance_table()

    insert_sample_data()

    generate_recommendation_matrix()
    