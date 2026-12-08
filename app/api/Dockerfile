FROM python:3.12-slim AS builder
WORKDIR /build
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

FROM python:3.12-slim
ARG APP_VERSION=1.0.0
ARG BREAK_READY=false
ENV APP_VERSION=${APP_VERSION} \
    BREAK_READY=${BREAK_READY} \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1
WORKDIR /app
COPY --from=builder /install /usr/local
COPY app.py .
USER 10001
EXPOSE 8000
CMD gunicorn --bind 0.0.0.0:8000 --workers 2 app:app
