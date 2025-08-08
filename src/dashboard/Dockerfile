
FROM python:3.11-slim
WORKDIR /app
ENV POETRY_HOME=/opt/poetry
RUN pip install --no-cache-dir poetry
COPY ../pyproject.toml /app/pyproject.toml
RUN poetry config virtualenvs.create false && poetry install --no-interaction --no-ansi
COPY . /app
