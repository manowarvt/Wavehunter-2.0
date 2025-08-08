
.PHONY: up down logs api worker dash test fmt lint seed

up:
	docker compose up -d --build

down:
	docker compose down -v

logs:
	docker compose logs -f --tail=200

api:
	docker compose exec api bash

worker:
	docker compose exec worker bash

dash:
	docker compose exec dashboard bash

test:
	docker compose exec api poetry run pytest -q

fmt:
	docker compose exec api poetry run ruff format .
	docker compose exec api poetry run ruff check --fix .

seed:
	docker compose exec api poetry run python tools/seed_sample.py
