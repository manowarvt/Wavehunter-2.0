
from loguru import logger
from datetime import datetime, timezone

class ChatIngestor:
    def __init__(self, source, db):
        self.source = source
        self.db = db

    def read_stream(self):
        # TODO: connect to Telegram/Zalo/Discord APIs
        logger.info(f"Reading chat stream from {self.source} (mock)")
        yield {
            "ts": datetime.now(timezone.utc),
            "room": "tele_room",
            "username": "user123",
            "text": "VCB sắp breakout?",
        }
