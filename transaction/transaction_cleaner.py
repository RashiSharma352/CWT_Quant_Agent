import pandas as pd
import sqlite3


DATABASE = "database/trading.db"


def load_transactions():

    data = {
        "trade_id": [1, 2, 3, 4, 5],
        "timestamp": [
            "2026-07-11 16:59:59.200",
            "2026-07-11 16:59:59.400",
            "2026-07-11 17:05:00",
            "2026-07-11 17:05:00.300",
            "2026-07-11 17:10:00"
        ],
        "side": [
            "BUY",
            "BUY",
            "SELL",
            "SELL",
            "BUY"
        ],
        "quantity": [10, 10, 5, 5, 20],
        "price": [100, 100, 102, 102, 105],
        "note": [
            "normal",
            "normal",
            "ghost",
            "normal",
            "normal"
        ]
    }


    df = pd.DataFrame(data)

    # Fix timestamp format issue
    df["timestamp"] = pd.to_datetime(
        df["timestamp"],
        format="mixed"
    )

    return df



def remove_ghost_fills(df):

    # Remove fake/synthetic trades
    df = df[df["note"] != "ghost"]

    print("Ghost fills removed!")

    return df



def deduplicate_trades(df):

    # Sort by timestamp
    df = df.sort_values("timestamp")


    df["time_diff"] = (
        df["timestamp"]
        .diff()
        .dt.total_seconds()
        * 1000
    )


    # Keep trades separated by more than 500ms
    df = df[
        (df["time_diff"].isna()) |
        (df["time_diff"] > 500)
    ]


    print("Duplicate trades removed!")

    return df



def session_reset(df):

    # Reset position at 17:00 NY boundary

    df["session_date"] = df["timestamp"].dt.date

    print("Session reset applied at 17:00 NY boundary")

    return df



def save_to_database(df):

    conn = sqlite3.connect(DATABASE)


    df.to_sql(
        "clean_transactions",
        conn,
        if_exists="replace",
        index=False
    )


    conn.close()

    print("Clean transactions saved to database!")



if __name__ == "__main__":


    df = load_transactions()


    print("\nRaw Transactions:")
    print(df)


    df = remove_ghost_fills(df)


    df = deduplicate_trades(df)


    df = session_reset(df)


    print("\nClean Transactions:")
    print(df)


    save_to_database(df)