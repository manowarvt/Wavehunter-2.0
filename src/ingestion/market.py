
from loguru import logger
import pandas as pd
from datetime import datetime, timezone
import os, json

class MarketIngestor:
    def __init__(self, db, bus):
        self.db = db
        self.bus = bus

    def fetch_minute_bars(self):
        # TODO: implement connectors (CafeF excel / vendor / websocket)
        logger.info("Fetching minute bars (mock)")
        # mock frame
        df = pd.DataFrame([{"symbol":"VCB","ts":datetime.now(timezone.utc),"o":1,"h":1,"l":1,"c":1,"v":100,"vwap":1}])
        return df

    def write_to_db(self, df: pd.DataFrame):
        # TODO: sqlalchemy bulk insert
        logger.info(f"Write {len(df)} rows to bars_1m")
