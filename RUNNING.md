# Run the Healthcare Backend (Windows PowerShell)

Follow these quick steps to run the API locally with PostgreSQL.

## 0) Prerequisites
- Python 3.11+ (works with 3.12)
- PostgreSQL 16 (service running on localhost:5432)
- Windows PowerShell

## 1) Clone and open the project
```powershell
# If not already
cd D:\dev
# git clone <your-fork-or-repo-url>
cd D:\dev\Healthcare
```

## 2) Create and activate a virtual environment
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip setuptools wheel
```

## 3) Install dependencies
```powershell
pip install -r requirements.txt
```

## 4) Configure environment variables
- Copy `.env.example` to `.env` and edit values as needed.
- Required DB vars (defaults shown):
  - `DB_NAME=healthcare_db`
  - `DB_USER=postgres`
  - `DB_PASSWORD=<your_postgres_password>`
  - `DB_HOST=localhost`
  - `DB_PORT=5432`

## 5) Ensure the database exists
Create the database if it doesn’t exist:
```powershell
# Replace the password as needed (non-interactive)
$env:PGPASSWORD='<your_postgres_password>'
& "C:\\Program Files\\PostgreSQL\\16\\bin\\psql.exe" -h localhost -U postgres -p 5432 -c "CREATE DATABASE healthcare_db;"
Remove-Item Env:PGPASSWORD
```

## 6) Apply migrations and create a superuser
```powershell
D:/dev/Healthcare/.venv/Scripts/python.exe manage.py makemigrations patients doctors mappings
D:/dev/Healthcare/.venv/Scripts/python.exe manage.py migrate
D:/dev/Healthcare/.venv/Scripts/python.exe manage.py createsuperuser
```

## 7) Run the development server
```powershell
D:/dev/Healthcare/.venv/Scripts/python.exe manage.py runserver
```
The server will start at http://127.0.0.1:8000/

- Admin: http://127.0.0.1:8000/admin/
- Auth (example): POST http://127.0.0.1:8000/api/auth/login/
- Patients: http://127.0.0.1:8000/api/patients/

## 8) Common issues
- ERROR: relation "..." does not exist → run `makemigrations` and `migrate` (Step 6).
- FATAL: database "healthcare_db" does not exist → create DB (Step 5).
- Password auth failed → verify `DB_PASSWORD` in `.env` and that PostgreSQL accepts connections.
- Port already in use → run on another port: `manage.py runserver 0.0.0.0:8001`.

## 9) Stop the server
Press CTRL+C in the terminal where the server is running.

---
Need a production deployment? See `DEPLOYMENT.md` and `.env.production.example`.
