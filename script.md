# Video Walkthrough Script (4–6 minutes)

Use this as your on-screen flow and voiceover notes while recording with OBS Studio.

## Pre-record checklist (1–2 minutes before)
- Terminal ready in project root, virtualenv active.
- PostgreSQL is running; `.env` configured.
- Server stopped (so you can show starting it).
- Postman (or any API client) open with tabs for: login, patients, doctors, mappings.
- Browser tab open at http://127.0.0.1:8000/admin (logged in as superuser if you want to show admin UI).

---

## 0:00 – 0:20 Intro
- Say: “Hi, this is a quick walkthrough of my Healthcare backend built with Django, DRF, JWT, and PostgreSQL. I’ll cover my approach, key decisions, trade-offs, and a short demo.”

## 0:20 – 1:10 Approach (what and why)
- Say: “I used Django REST Framework for fast, structured API development; PostgreSQL as the relational DB; and SimpleJWT for authentication.”
- Say: “The core domain has three parts: Patients (owned by the creating user), Doctors (global), and Mappings that assign doctors to patients.”
- Show: Project tree briefly (apps: authentication, patients, doctors, mappings; `healthcare_backend/settings.py`; `.env`).
- Say: “Environment variables drive secrets and options; migrations set up the schema; and I added a small amount of middleware for security and observability.”

## 1:10 – 2:00 Key decisions
- Say: “JWT via SimpleJWT returns access and refresh tokens; endpoints require `Authorization: Bearer <token>`.”
- Say: “Patients are filtered to the authenticated user; Doctors are visible to all authenticated users.”
- Say: “I enabled pagination and filtering to keep responses manageable and flexible.”
- Say: “Errors share a consistent JSON envelope, so clients can handle them predictably.”
- Optional Show: `REST_FRAMEWORK` config (auth, pagination, throttling) and `SIMPLE_JWT` in settings.

## 2:00 – 2:40 Trade-offs & technical debt
- Say: “I focused on a clean, local-first developer experience rather than a hosted link, since deployment wasn’t required.”
- Say: “I stayed with basic auth scopes—no advanced RBAC or custom permissions beyond user isolation for patients.”
- Say: “Background jobs, async, and webhooks are out of scope; easy to add later if needed.”

## 2:40 – 4:50 Demo
- In terminal:
  - Say: “Let’s run it locally.” Start the dev server on 127.0.0.1:8000.
  - Show: Successful startup message.
- In Postman (or API client):
  1) Login
     - POST http://127.0.0.1:8000/api/auth/login/
     - Body JSON: {"username":"demo1","password":"Passw0rd!"} (or your user)
     - Say: “We get access and refresh tokens.” Copy the access token.
  2) Patients
     - GET http://127.0.0.1:8000/api/patients/ with `Authorization: Bearer <access>`.
     - POST http://127.0.0.1:8000/api/patients/
       - Body: {"name":"John Doe","age":30,"gender":"M","contact":"+1234567890"}
     - GET again to show the new patient.
     - Say: “Patients are user-scoped; you only see your own.”
  3) Doctors
     - POST http://127.0.0.1:8000/api/doctors/
       - Body: {"name":"Dr. Smith","specialization":"CARDIOLOGY","contact":"+15550001","experience":10}
     - GET http://127.0.0.1:8000/api/doctors/
     - Say: “Doctors are global—any authenticated user can view them.”
  4) Mappings
     - POST http://127.0.0.1:8000/api/mappings/
       - Body: {"patient": <id from patients>, "doctor": <id from doctors>, "notes":"Initial consult"}
     - GET http://127.0.0.1:8000/api/mappings/
     - GET http://127.0.0.1:8000/api/mappings/patient/<patient_id>/doctors/
     - Say: “Mappings link my patient to a global doctor. Duplicate pairs are prevented.”
- Optional admin UI
  - Show: http://127.0.0.1:8000/admin listing Patients, Doctors, and Mappings.
  - Say: “Django admin helps with quick inspections.”

## 4:50 – 5:30 Wrap-up
- Say: “That’s the Healthcare backend: JWT auth, patient and doctor management, and doctor-patient mappings on PostgreSQL.”
- Say: “Next steps could include role-based permissions, async tasks, and deployment automation.”
- Say: “Thanks for watching!”
