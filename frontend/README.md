# HSM Frontend

Minimal Next.js App Router shell for the Phase 1 HSM API. It uses TanStack Query for server state, React Hook Form + Zod for login, and the backend OpenAPI contract at `http://localhost:8000/docs`.

## Run locally

1. Copy `.env.example` to `.env.local` and set `NEXT_PUBLIC_API_BASE_URL` if the backend is hosted elsewhere.
2. Install dependencies with `npm install`.
3. Start the backend at `http://localhost:8000`, then run `npm run dev`.
4. Open `http://localhost:3000/login` and sign in with a seeded backend user.

For frontend work before auth is ready, set `NEXT_PUBLIC_PREVIEW_MODE=true` in `.env.local` and restart Next.js. Then open `/supervisor` or `/nurse` directly. Preview mode is active only with the development server (`npm run dev`); production builds continue to require authentication. The preview uses demo identity/hospital labels and no patient records.

After login, the role returned by the backend routes to `/supervisor` or `/nurse`. For local demonstration only, the login accepts the username `admin`, which maps to the seeded `admin@local.test` account. Both pages load `/auth/me` and reject a mismatched role client-side; backend authorization remains authoritative for future protected operations. Phase 1 has no operational list endpoints, so the pages clearly show a setup state instead of fake records.

The prototype stores both JWTs in local storage so requests can be made directly from the browser. For a production deployment, move refresh credentials to secure HTTP-only cookies and add a backend refresh-on-401 flow.
