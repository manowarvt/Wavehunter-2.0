
# WaveHunter v2 — Market Brain (VN)
Multi-agent system: VN exchanges (latest + historical) + News + Chatroom Sentiment → Money-Flow Analytics → Trading Tickets + Manipulation Risk Alerts.

## Quick Start
```bash
# 0) Prereqs: Docker + Docker Compose
# 1) Configure env
cp .env.example .env && nano .env

# 2) Boot services
docker compose up -d --build

# 3) Create database schema
docker compose exec api poetry run python tools/init_db.py

# 4) Open dashboard
# Streamlit: http://localhost:8501
# FastAPI docs: http://localhost:8000/docs
```

## Services
- `api` — FastAPI (scores, tickets, alerts, CRUD)
- `dashboard` — Streamlit (Overview, Money-Flow, Watchlist, Tickets)
- `db` — Postgres (Timescale optional)
- `redis` — message bus (Redis Streams) for ingestion pipelines
- `worker` — Prefect agent / background jobs

## Codebase map
- `src/ingestion/` adapters for HOSE/HNX/UPCoM, news, chat
- `src/processing/` feature engineering (technical, microstructure)
- `src/nlp/` sentiment & event extraction (VN/EN)
- `src/analytics/` money-flow graph, anomalies, regimes
- `src/scoring/` ensemble, MEDI
- `src/decision/` ticket engine, risk manager
- `src/services/` FastAPI app
- `src/dashboard/` Streamlit app
- `configs/` YAML configs per module
- `schemas/` SQL schema & migrations
- `tools/` init scripts, data seeding
- `tests/` unit tests (pytest)

## Schedules
- Realtime (09:00–16:00 Asia/Ho_Chi_Minh): ingest 1m bars, news, chat
- EOD: backfill, recompute daily scores, reports
