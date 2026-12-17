FROM python:3.11-slim

WORKDIR /app

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

ENV DATA_PATH=data/wine.csv \
    TEST_SIZE=0.2 \
    RANDOM_SEED=42 \
    MODEL_TYPE=logistic_regression

COPY requirements.txt .
RUN uv pip install --system --no-cache -r requirements.txt

COPY src/ ./src/
COPY tests/ ./tests/
COPY conftest.py .env.example ./

CMD ["bash"]
