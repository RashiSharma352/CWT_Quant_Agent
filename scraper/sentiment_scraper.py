import feedparser
import sqlite3
from datetime import datetime


DATABASE = "database/trading.db"


def create_table():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS reddit_posts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        published TEXT
    )
    """)

    conn.commit()
    conn.close()


def fetch_posts():

    url = "https://www.reddit.com/r/daytrading/.rss"

    print("Fetching Reddit posts...")

    feed = feedparser.parse(url)

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    for post in feed.entries[:10]:

        title = post.title
        published = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        print(title)

        cursor.execute(
            """
            INSERT INTO reddit_posts(title, published)
            VALUES (?, ?)
            """,
            (title, published)
        )

    conn.commit()
    conn.close()

    print("\nPosts saved successfully!")


if __name__ == "__main__":
    create_table()
    fetch_posts()