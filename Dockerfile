FROM python:3.13-slim

WORKDIR /app

COPY requirements.txt .
RUN if [ -s requirements.txt ]; then pip install --no-cache-dir -r requirements.txt; fi

COPY app/ ./app/
COPY config/ ./config/
COPY tests/ ./tests/

ENV PYTHONUNBUFFERED=1

CMD ["python3", "-m", "app.main"]