Healthcare Backend (Django + DRF + PostgreSQL)

A minimal healthcare backend with JWT authentication, patient/doctor CRUD, and patient–doctor mappings on PostgreSQL.

Features
- JWT auth (register, login)
- Patients: user-scoped CRUD
- Doctors: global CRUD
- Mappings: assign doctors to patients
- Env-driven settings (decouple)

Requirements
- Python 3.10+
- PostgreSQL 13+

Quick Start (Windows PowerShell)
1) Create venv and install deps
	- python -m venv .venv
	- .\.venv\Scripts\Activate.ps1
	- pip install -r requirements.txt
2) Configure environment
	- copy .env.example .env
	- update DB_* in .env
3) Migrate and run
	- python manage.py migrate
	- python manage.py runserver 127.0.0.1:8000

API Overview
- Auth: POST /api/auth/register/, POST /api/auth/login/
- Patients: /api/patients/ (CRUD, user-scoped)
- Doctors: /api/doctors/ (CRUD, global)
- Mappings: /api/mappings/ (CRUD), GET /api/mappings/patient/<patient_id>/doctors/
Use header: Authorization: Bearer <access_token>

Docs
- RUNNING.md — detailed local setup
- API_DOCUMENTATION.md — full endpoint reference

Tests
- python manage.py test
