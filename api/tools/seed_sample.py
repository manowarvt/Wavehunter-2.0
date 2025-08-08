import os
import psycopg2
from datetime import datetime

DB_HOST = os.getenv("POSTGRES_HOST", "db")
DB_PORT = os.getenv("POSTGRES_PORT", "5432")
DB_NAME = os.getenv("POSTGRES_DB", "wavehunter")
DB_USER = os.getenv("POSTGRES_USER", "wavehunter")
DB_PASS = os.getenv("POSTGRES_PASSWORD", "wavehunter")

def seed_data():
    conn = psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASS
    )
    cur = conn.cursor()

    # Sample symbols
    cur.execute("INSERT INTO symbols (symbol, name, sector) VALUES (%s, %s, %s) ON CONFLICT DO NOTHING",
                ("VCB", "Vietcombank", "Banking"))
    cur.execute("INSERT INTO symbols (symbol, name, sector) VALUES (%s, %s, %s) ON CONFLICT DO NOTHING",
                ("FPT", "FPT Corp", "Technology"))

    # Sample daily OHLCV
    today = datetime.now().date()
    cur.execute("INSERT INTO daily_ohlcv (symbol, date, open, high, low, close, volume) VALUES (%s, %s, %s, %s, %s, %s, %s)",
                ("VCB", today, 90000, 92000, 89000, 91500, 1500000))
    cur.execute("INSERT INTO daily_ohlcv (symbol, date, open, high, low, close, volume) VALUES (%s, %s, %s, %s, %s, %s, %s)",
                ("FPT", today, 95000, 97000, 94000, 96500, 1200000))

    # Sample news
    cur.execute("INSERT INTO news_raw (source, title, body, url) VALUES (%s, %s, %s, %s)",
                ("CafeF", "VCB tăng mạnh", "Ngân hàng VCB tăng giá 2% hôm nay", "https://cafef.vn/vcb"))

    # Sample chat
    cur.execute("INSERT INTO chat_raw (platform, sender, message) VALUES (%s, %s, %s)",
                ("Telegram", "TraderA", "FPT sắp breakout"))

    # Sample scores
    cur.execute("INSERT INTO scores (symbol, ts, tech_score, flow_score, sentiment_score, manipulation_score, total_score) VALUES (%s, NOW(), %s, %s, %s, %s, %s)",
                ("VCB", 8, 9, 3, 2, 22))
    cur.execute("INSERT INTO scores (symbol, ts, tech_score, flow_score, sentiment_score, manipulation_score, total_score) VALUES (%s, NOW(), %s, %s, %s, %s, %s)",
                ("FPT", 7, 8, 4, 1, 20))

    conn.commit()
    cur.close()
    conn.close()
    print("✅ Sample data seeded successfully!")

if __name__ == "__main__":
    print("🚀 Seeding database with sample data...")
    seed_data()
