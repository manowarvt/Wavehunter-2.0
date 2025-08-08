
from typing import List, Dict
import re

POS = {"tăng", "breakout", "mua", "bull", "up"}
NEG = {"giảm", "bán", "dump", "rủi ro", "down"}

def simple_vn_sentiment(text: str) -> float:
    t = text.lower()
    score = 0
    for w in POS:
        if re.search(rf"\b{re.escape(w)}\b", t):
            score += 1
    for w in NEG:
        if re.search(rf"\b{re.escape(w)}\b", t):
            score -= 1
    return max(-1.0, min(1.0, score/3.0))

def map_tickers(text: str, universe: List[str]) -> List[str]:
    return [sym for sym in universe if sym in text.upper()]
