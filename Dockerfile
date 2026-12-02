FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    APP_ENV=production \
    DB_PATH=/data/seating.db

RUN apt-get update \
    && apt-get install -y --no-install-recommends fonts-dejavu-core \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .


RUN useradd --system --no-create-home --uid 10001 appuser \
    && mkdir /data && chown appuser /data
USER appuser

EXPOSE 5000

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD python -c "import urllib.request as u; u.urlopen('http://127.0.0.1:5000/api/health', timeout=3)"

CMD ["sh", "-c", "python -c 'from database import init_db; init_db()' && exec gunicorn 'app:create_app()' --bind 0.0.0.0:5000 --workers 2 --timeout 60 --worker-tmp-dir /dev/shm --access-logfile - --error-logfile -"]