# Developer Setup Guide

## Prerequisites
- Python 3.10+
- PostgreSQL 13+
- PowerShell (Windows) or Bash (macOS/Linux)

## Installation
1. Create and activate a virtual environment
```
python -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
```
2. Install dependencies
```
pip install -r requirements.txt
```
3. Configure environment
```
copy .env.example .env
# Edit .env with your DB credentials and options
```
4. Apply migrations
```
python manage.py migrate
```
5. Run server
```
python manage.py runserver
```

## Testing
```
python manage.py test
```

## Common Issues
- psycopg2 build errors: ensure PostgreSQL libs are installed.
- Connection refused: verify DB host/port/credentials.
- JWT errors: re-check `SIMPLE_JWT` env values and time sync.
