
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI(title="WaveHunter API")

class Score(BaseModel):
    symbol: str
    ts: str
    tech_s: float
    flow_s: float
    sentiment_s: float
    anomaly_s: float
    medi: float
    risk_tag: str | None = None

class Ticket(BaseModel):
    symbol: str
    side: str
    entry: float
    size: float
    tp: float
    sl: float
    thesis: List[str]
    expiry: str
    risk_level: str
    triggers: List[str]

DB_SCORES: list[Score] = []
DB_TICKETS: list[Ticket] = []

@app.get("/health")
def health():
    return {"ok": True}

@app.post("/scores")
def post_scores(scores: List[Score]):
    DB_SCORES.extend(scores)
    return {"inserted": len(scores)}

@app.get("/scores")
def list_scores():
    return DB_SCORES[-200:]

@app.post("/tickets")
def post_ticket(t: Ticket):
    DB_TICKETS.append(t)
    return {"id": len(DB_TICKETS)}

@app.get("/tickets")
def list_tickets():
    return DB_TICKETS[-200:]
