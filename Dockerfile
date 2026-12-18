FROM jenkins/inbound-agent:latest-jdk21

USER root

RUN apt-get update && \
    apt-get install -y --no-install-recommends python3 python3-venv 

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /usr/local/bin/

WORKDIR /app

ENV DATA_PATH=data/wine.csv \
    TEST_SIZE=0.2 \
    RANDOM_SEED=42 \
    MODEL_TYPE=logistic_regression

COPY requirements.txt .

RUN uv pip install --system --break-system-packages --no-cache -r requirements.txt

RUN chown -R jenkins:jenkins /app

USER jenkins