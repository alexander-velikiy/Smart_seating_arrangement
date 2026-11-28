FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DB_PATH=/data/seating.db

RUN apt-get update \
    && apt-get install -y --no-install-recommends fonts-dejavu-core \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN useradd -m appuser && mkdir /data && chown appuser /data
USER appuser

EXPOSE 5000
CMD ["sh", "-c", "python -c 'from database import init_db; init_db()' && exec gunicorn -b 0.0.0.0:5000 -w 2 --timeout 120 'app:create_app()'"]