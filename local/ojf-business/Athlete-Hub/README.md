# OJF Athlete Hub

Coach assigns workouts and marks attendance; parents log in to see their own athlete's progress and attendance history — nothing else.

- **Stack:** React + TypeScript + Vite + Tailwind, Supabase (Postgres + Auth + Row-Level Security), Netlify.
- **First-time setup:** see [SETUP.md](./SETUP.md) — one-time Supabase/Netlify account setup only Oliver can do.
- **Schema + security:** [supabase/migrations/0001_init.sql](./supabase/migrations/0001_init.sql) (tables) and [supabase/migrations/0002_rls_policies.sql](./supabase/migrations/0002_rls_policies.sql) (the file that keeps one family from ever seeing another's data — read this first if touching access control).

## Local development

```
npm install
cp .env.example .env   # then fill in real Supabase values
npm run dev
```

## Deploying

Push to the connected GitHub repo's main branch — Netlify auto-builds and deploys (see `netlify.toml`).

## Project status

MVP scope only: roster, workout assignment/completion, attendance. Progress charts, PRs, testing battery, and notifications are intentionally deferred — see the OJF workspace plan this was built from for the full phase list.
