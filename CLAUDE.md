# CLAUDE.md — 72 Somewhere

Weather-first travel finder: the user picks dates and a temperature range and gets cities whose historical climate matches. Product spec: `docs/PRD.md`; scoring: `docs/matching_index_scoring_*.md`.

## Stack
- Next.js 15 + React 19 + TypeScript + Tailwind; Recharts. Deploys on Vercel.
- Climate data is a static file, `lib/climate-data.json` (one city per line, 12-month arrays), loaded by `lib/climate.ts` and bundled with the API routes. No database and no env vars (Supabase was dropped 2026-12-08).
- API routes: `app/api/search/route.ts`, `app/api/city/[cityId]/route.ts`. UI components in `app/components/`; About page with release notes in `app/about/`.
- Travel advisories: `lib/advisories.ts`, generated from the State Department CSV in `data/` by `data/scripts/generate_advisories.py`.

## Data
- Python scripts in `data/scripts/` (uv): fetch climate from Open-Meteo, generate SQL inserts into `data/sql/`. No ML, no real-time weather.
- Adding cities means adding lines to `lib/climate-data.json`. `generate_add_cities_sql.py` still writes Supabase SQL and needs converting to write JSON lines; keep the file's row order (new cities at the end) so existing rankings don't shift.

## Rules
- Show flags as images, not emoji (Windows renders flag emoji as letters).
- Read the counting/ranking code before explaining a number shown in the UI.
- `npm run build` and `npm run lint` before committing. Commit format: the global `/git-commit` command.
- Non-goals: booking, pricing, reviews.
