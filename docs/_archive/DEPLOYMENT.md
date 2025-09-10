# Deployment Guide

## Prerequisites
- Docker and Docker Compose
- PostgreSQL or use dockerized DB

## Quick Start (Docker)
```
docker compose up --build
```

## Environment
- Configure `.env` from `.env.example` with production values.
- Set DEBUG=False, provide strong SECRET_KEY, configure ALLOWED_HOSTS.

## Migrations
```
docker compose exec web python manage.py migrate
```

## Static Files
- Configure and serve via reverse proxy (Nginx) in production.

## Monitoring & Logging
- Configure `LOG_LEVEL` and `LOG_FILE_PATH`.
- Optionally integrate Sentry via `SENTRY_DSN`.
