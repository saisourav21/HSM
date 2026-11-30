# HSM project notes

## Implemented

- Phase 1 backend foundation: FastAPI, Supabase PostgreSQL settings, SQLAlchemy/Alembic, hospital/user/membership model, JWT auth, and seed command.
- Frontend shell: Next.js login and role-specific Supervisor/Nurse entry routes wired to the Phase 1 auth API.

## Partially implemented

- Auth token handling stores the bearer token pair in browser local storage for this prototype; production should move refresh credentials to secure, HTTP-only cookies.
- Role-specific routes currently establish navigation shells only. Operational pages wait on Phase 2+ API endpoints.

## Planned

- Phase 2: role-based access, staff/patient data models, core CRUD.
- Phase 3: explainable workload engine and supervisor-approved recommendations.
- Phase 4: responsibility ledger, handover/gap detection, assistance queue, interruptions.
- Phase 5: optional AI interfaces and concrete real-time pushes.
