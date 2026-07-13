import streamlit as st
import sqlite3
import pandas as pd

DATABASE = "database/trading.db"

st.set_page_config(
    page_title="CrowdWisdom Quant Dashboard",
    page_icon="📈",
    layout="wide"
)

st.title("📈 CrowdWisdomTrading Quant Dashboard")
st.markdown("---")

conn = sqlite3.connect(DATABASE)

page = st.sidebar.selectbox(
    "📂 Navigation",
    [
        "Home",
        "Reddit Sentiment",
        "Transactions",
        "Market Regime",
        "Recommendation Matrix"
    ]
)

# ---------------- HOME ---------------- #

if page == "Home":

    st.header("🏠 Project Overview")

    col1, col2, col3 = st.columns(3)

    try:
        reddit_posts = pd.read_sql("SELECT * FROM reddit_posts", conn)
        total_posts = len(reddit_posts)
    except:
        total_posts = 0

    try:
        clean = pd.read_sql("SELECT * FROM clean_transactions", conn)
        total_transactions = len(clean)
    except:
        total_transactions = 0

    try:
        regime = pd.read_sql("SELECT regime FROM market_regime ORDER BY id DESC LIMIT 1", conn)
        current_regime = regime.iloc[0]["regime"]
    except:
        current_regime = "N/A"

    col1.metric("📄 Reddit Posts", total_posts)
    col2.metric("💹 Transactions", total_transactions)
    col3.metric("🌍 Market Regime", current_regime)

    st.markdown("---")

    st.success("✅ Quantitative Data Pipeline Completed")

    st.write("""
    ✔ Reddit Sentiment Scraper

    ✔ Sentiment Analysis

    ✔ Transaction Cleaner

    ✔ Regime Classifier

    ✔ Recommendation Engine

    ✔ Streamlit Dashboard
    """)

# ---------------- SENTIMENT ---------------- #

elif page == "Reddit Sentiment":

    st.header("📊 Retail Sentiment")

    try:

        df = pd.read_sql("SELECT * FROM sentiment_index", conn)

        st.dataframe(df, use_container_width=True)

        bullish = len(df[df["sentiment_score"] >= 0.5])
        bearish = len(df[df["sentiment_score"] < 0.5])

        chart = pd.DataFrame({
            "Sentiment": ["Bullish", "Bearish"],
            "Count": [bullish, bearish]
        })

        st.subheader("Bullish vs Bearish")

        st.bar_chart(chart.set_index("Sentiment"))

    except Exception as e:

        st.warning("Sentiment table is empty.")
        st.write(e)

# ---------------- TRANSACTIONS ---------------- #

elif page == "Transactions":

    st.header("💹 Clean Transactions")

    try:

        df = pd.read_sql(
            "SELECT * FROM clean_transactions",
            conn
        )

        st.dataframe(df, use_container_width=True)

        if "quantity" in df.columns:

            st.subheader("Transaction Quantity")

            st.bar_chart(df["quantity"])

    except Exception as e:

        st.warning("Transaction table not found.")
        st.write(e)

# ---------------- REGIME ---------------- #

elif page == "Market Regime":

    st.header("🌍 Market Regime")

    try:

        df = pd.read_sql(
            "SELECT * FROM market_regime",
            conn
        )

        st.dataframe(df, use_container_width=True)

    except Exception as e:

        st.warning("No regime data available.")
        st.write(e)

# ---------------- RECOMMENDATION ---------------- #

elif page == "Recommendation Matrix":

    st.header("🎯 Recommendation Matrix")

    try:

        df = pd.read_sql(
            "SELECT * FROM recommendation_matrix",
            conn
        )

        st.dataframe(df, use_container_width=True)

        if "best_score" in df.columns:

            st.subheader("Strategy Performance")

            st.bar_chart(
                df.set_index("strategy")["best_score"]
            )

    except Exception as e:

        st.warning("Recommendation table not found.")
        st.write(e)

conn.close()