
from loguru import logger
from datetime import datetime, timezone

class NewsIngestor:
    def __init__(self, db):
        self.db = db

    def crawl(self):
        # TODO: crawl sources (CafeF, VnEconomy, etc.)
        logger.info("Crawling news (mock)")
        return [{
            "ts": datetime.now(timezone.utc),
            "source": "cafef",
            "url": "https://example.com",
            "title": "VN market update",
            "body": "Sample body"
        }]
