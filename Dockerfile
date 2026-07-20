FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

WORKDIR /app
COPY pyproject.toml README.md ./
COPY src ./src
COPY config ./config
RUN python -m pip install --no-cache-dir .

RUN useradd --create-home --uid 10001 glealert \
    && mkdir -p /app/data/live \
    && chown -R glealert:glealert /app/data
USER glealert

EXPOSE 8080
VOLUME ["/app/data/live"]
HEALTHCHECK --interval=60s --timeout=5s --start-period=10m --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8080/health', timeout=3)"

CMD ["glealert", "alert-plus-live", "--config", "config/alert_plus_live.yaml"]
