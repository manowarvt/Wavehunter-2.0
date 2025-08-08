import os
import psycopg2

DB_HOST = os.getenv("POSTGRES_HOST", "db")
DB_PORT = os.getenv("POSTGRES_PORT", "5432")
DB_NAME = os.getenv("POSTGRES_DB", "wavehunter")
DB_USER = os.getenv("POSTGRES_USER", "wavehunter")
DB_PASS = os.getenv("POSTGRES_PASSWORD", "wavehunter")

TABLES = {
    "symbols": """
        CREATE TABLE IF NOT EXISTS symbols (
            id SERIAL PRIMARY KEY,
            symbol TEXT UNIQUE NOT NULL,
            name TEXT,
            sector TEXT
        );
    """,
    "daily_ohlcv": """
        CREATE TABLE IF NOT EXISTS daily_ohlcv (
            id SERIAL PRIMARY KEY,
            symbol TEXT NOT NULL,
            date DATE NOT NULL,
            open NUMERIC,
            high NUMERIC,
            low NUMERIC,
            close NUMERIC,
            volume BIGINT
        );
    """,
    "bars_1m": """
        CREATE TABLE IF NOT EXISTS bars_1m (
            id SERIAL PRIMARY KEY,
            symbol TEXT NOT NULL,
            ts TIMESTAMP NOT NULL,
            open NUMERIC,
            high NUMERIC,
            low NUMERIC,
            close NUMERIC,
            volume BIGINT
        );
    """,
    "news_raw": """
        CREATE TABLE IF NOT EXISTS news_raw (
            id SERIAL PRIMARY KEY,
            source TEXT,
            title TEXT,
            body TEXT,
            url TEXT,
            ts TIMESTAMP DEFAULT NOW()
        );
    """,
    "chat_raw": """
        CREATE TABLE IF NOT EXISTS chat_raw (
            id SERIAL PRIMARY KEY,
            platform TEXT,
            sender TEXT,
            message TEXT,
            ts TIMESTAMP DEFAULT NOW()
        );
    """,
    "features_intraday": """
        CREATE TABLE IF NOT EXISTS features_intraday (
            id SERIAL PRIMARY KEY,
            symbol TEXT,
            ts TIMESTAMP,
            rsi NUMERIC,
            atr NUMERIC,
            vol_zscore NUMERIC,
            vwap_dev NUMERIC
        );
    """,
    "scores": """
        CREATE TABLE IF NOT EXISTS scores (
            id SERIAL PRIMARY KEY,
            symbol TEXT,
            ts TIMESTAMP,
            tech_score NUMERIC,
            flow_score NUMERIC,
            sentiment_score NUMERIC,
            manipulation_score NUMERIC,
            total_score NUMERIC
        );
    """,
    "tickets": """
        CREATE TABLE IF NOT EXISTS tickets (
            id SERIAL PRIMARY KEY,
            symbol TEXT,
            ts TIMESTAMP DEFAULT NOW(),
            entry_price NUMERIC,
            stop_loss NUMERIC,
            take_profit NUMERIC,
            status TEXT
        );
    """
}

def init_db():
    conn = psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASS
    )
    cur = conn.cursor()
    for name, ddl in TABLES.items():
        cur.execute(ddl)
        print(f"✅ Created table {name}")
    conn.commit()
    cur.close()
    conn.close()

if __name__ == "__main__":
    print("🚀 Initializing database schema...")
    init_db()
    print("✅ Database initialized successfully!")
