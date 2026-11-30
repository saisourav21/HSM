# HSM

HSM is a healthcare operations coordination prototype for workload, handovers, unfinished responsibilities, and assistance requests. It supports coordination workflows; it does not provide diagnosis or treatment advice.

## Repository layout

- `backend/` — FastAPI, Supabase PostgreSQL, SQLAlchemy, Alembic, and Phase 1 authentication.
- `frontend/` — minimal Next.js shell with one login and Supervisor/Nurse workspaces.
- `CHANGELOG.md` — implemented, partial, and planned work.

## Start locally

1. Configure `backend/.env` from `backend/.env.example`, including a Supabase Postgres URL and a private JWT secret.
2. In `backend/`, install `requirements.txt`, run `alembic upgrade head`, create a demo user with the documented seed command, then start `uvicorn app.main:app --reload`.
3. Configure `frontend/.env.local` from `frontend/.env.example`; in `frontend/`, run `npm install` and `npm run dev`.
4. Open `http://localhost:3000/login`. The backend OpenAPI docs are at `http://localhost:8000/docs`.

See the component READMEs for exact commands and API details. Do not commit either `.env` file or use real patient data in this prototype.
