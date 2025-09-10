# Healthcare Backend API - Comprehensive Documentation

This guide consolidates the Patient, Doctor, and Mapping APIs plus authentication, versioning, and best practices.

- See `PATIENT_API.md`, `DOCTOR_API.md`, and `MAPPING_API.md` for detailed endpoints.
- Authentication: JWT (SimpleJWT). Send `Authorization: Bearer <token>`.
- API versioning: URLPathVersioning (v1). Example base: `/api/` (v1 implied by routing).
- Pagination: PageNumberPagination, default size from `API_PAGE_SIZE` env.
- Throttling: User/Anon rate limits configurable via env.
- Error format: standardized via `utils.exceptions.custom_exception_handler`.

## Quick Start
1. Authenticate via `/api/auth/login/`.
2. Use Patients, Doctors, and Mappings endpoints as documented per file.
3. Handle paginated responses (`count`, `next`, `previous`, `results`).

## Error Handling
- Errors follow `{ success: false, error: { message, code, details?, request_id? } }`.
- Validation errors include `details` with field-specific messages.

## Security
- CORS/CSRF configurable via env.
- Security headers via middleware.
- Tokens: lifetimes/rotation/blacklisting configurable via env.

## Rate Limits
- Controlled with `API_RATE_LIMIT_PER_MINUTE`.

## Troubleshooting
- Check `.env` for misconfigurations.
- Validate DB connectivity and run migrations.
- Use logs (console/file as configured) to diagnose issues.
