# 72 Somewhere — Quickstart

> "Find places where the weather matches what you want."
> Weather-first travel discovery: pick dates and a temperature range, get matching destinations.

A Next.js app with no database: historical climate for 540 cities is a JSON file bundled with the API routes. No login and no environment variables. First-time setup and adding cities: [SETUP_GUIDE.md](SETUP_GUIDE.md).

**Stack:** Next.js 15 + React 19 + TypeScript + Tailwind CSS + Recharts. Deploys on Vercel.

## Start the app

```bash
cd ~/projects/72somewhere
npm install   # first time only
npm run dev
```

Open http://localhost:3000.

## Key files

| File | Purpose |
|---|---|
| `app/page.tsx` | Main UI: dates, temperature range, filters, results |
| `app/api/search/route.ts` | Search: months in the date range → score and rank cities |
| `app/api/city/[cityId]/route.ts` | 12-month climate for one city (the card's chart) |
| `lib/climate-data.json` | Monthly climate, one city per line |
| `lib/climate.ts` | Loads the JSON as one row per city and month |
| `lib/advisories.ts` | State Department travel advisories (from `data/travel_advisories.json`) |
| `data/location_index.json` | Autocomplete for the location search |
| `data/scripts/` | Python: fetch climate, add cities, rebuild indexes |

## Quick test scenarios

| Scenario | Dates | Temp range | Expect |
|---|---|---|---|
| Summer Europe | Jun 1–14 | 18–25°C | Mediterranean and western European cities |
| Winter warmth | Dec 1–14 | 20–28°C | Caribbean, Gulf and South-East Asian cities |
| Area search | any | any, plus a country in the location box | Every city in that country, matches first |

## Before committing

```bash
npm run lint
npm run build
```

## Deploy

Push to `main`; Vercel deploys from GitHub. No environment variables are needed. After pushing, `git status -sb` should show no `[ahead N]`.

## Troubleshooting

- **No results:** widen the temperature range, or check the city is in `lib/climate-data.json`.
- **Build errors:** `rm -rf .next node_modules && npm install && npm run build`.
- **Results differ between your laptop and production:** the search works in UTC, so they shouldn't. If they do, compare with `TZ=UTC npm run dev`.
