# HSM Backend

Phase 1 FastAPI API for authentication and hospital/user identity. It uses Supabase PostgreSQL through SQLAlchemy; FastAPI's `/docs` publishes the request/response contract. This is an operational coordination prototype, not a clinical decision system.

## Local setup

1. Create and activate a virtual environment in `backend/`.
2. Install dependencies: `pip install -r requirements.txt`.
3. Copy `.env.example` to `.env`. Set the Supabase Postgres connection URL and a random `JWT_SECRET_KEY` of at least 32 characters. Keep `.env` private.
4. Apply schema: `alembic upgrade head`.
5. Create a fictional account: `PYTHONPATH=. python scripts/create_demo_user.py --email supervisor@example.test --name 'Demo Supervisor' --password 'choose-a-local-password' --role supervisor` (repeat with a different email and `--role nurse`).
6. Start the API: `uvicorn app.main:app --reload`.

The database URL should use the Supabase PostgreSQL connection string, with SSL enabled for hosted connections. Do not put the Supabase service role key in this API's public responses or the frontend.

## API contract

All application routes are versioned under `/api/v1`. Success responses use `{ "data": ... }`; errors use `{ "error": { "code": ..., "message": ... } }` (validation errors also include `details`).

- `POST /api/v1/auth/login` accepts `{ "email", "password" }`; returns the backend-resolved `user` (including role/hospital) and access/refresh tokens.
- `POST /api/v1/auth/refresh` accepts `{ "refresh_token" }`; returns a newly issued token pair. Refresh tokens are stateless in this prototype and are not revocable individually.
- `GET /api/v1/auth/me` requires `Authorization: Bearer <access_token>`; returns the current profile.
- `GET /health` is an unversioned liveness check.

The current identity model intentionally limits each user to one hospital membership. Roles are sourced from that membership, never from login input. Supervisor-only business operations and fine-grained role authorization arrive with later phases.

## Phase 1 status

Implemented: environment settings, Supabase PostgreSQL connection, SQLAlchemy models, initial Alembic migration, password hashing, access/refresh JWTs, login/refresh/profile endpoints, CORS, consistent success/error envelope, and a fictional account seed command.

Planned: authorization policies for supervisor operations, staff/patient records, and all operational services in later roadmap phases. No real demo credentials or patient data are included.
