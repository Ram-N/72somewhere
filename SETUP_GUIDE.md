# Setup Guide

Two kinds of setup: running the app (Node only), and adding cities (Python, for the data scripts). Day-to-day commands are in [QUICKSTART.md](QUICKSTART.md).

## 1. Run the app

Needs Node 18 or later.

```bash
git clone https://github.com/Ram-N/72somewhere.git
cd 72somewhere
npm install
npm run dev        # http://localhost:3000
```

There's nothing else to configure: no database, no API keys, no `.env.local`. The climate data is in `lib/climate-data.json`.

## 2. Add cities

Climate comes from the free [Open-Meteo](https://open-meteo.com/) historical API (no key). Each city gets 12 monthly averages of high and low temperature (°C) and daily precipitation (mm), from 2022–2024.

The Python scripts run with [uv](https://docs.astral.sh/uv/) from the repo root. Their dependencies are in `data/scripts/requirements.txt`.

**a. List the cities.** Make a CSV in `data/` with the worldcities columns (`city, city_ascii, lat, lng, country, iso2, iso3, admin_name, capital, population, id`), for example `data/worldcities_spain10.csv`. Use [simplemaps worldcities](https://simplemaps.com/data/world-cities) ids. The country must already have a city in the app, because region and sub-region are copied from it.

**b. Fetch their climate.** It pauses about half a second between cities and resumes if interrupted.

```bash
uv run --with-requirements data/scripts/requirements.txt \
  data/scripts/fetch_climate_data.py worldcities_spain10.csv
# writes data/climate_data_spain10.csv
```

**c. Add them to the app.** New cities go at the end of `lib/climate-data.json`, one line each. Cities already there are skipped, so re-running is safe.

```bash
uv run data/scripts/add_cities.py data/worldcities_spain10.csv data/climate_data_spain10.csv
```

**d. Rebuild the indexes.** Rebuild the location search so it can find the new cities, and the advisories if you added a new country.

```bash
uv run --with-requirements data/scripts/requirements.txt data/scripts/generate_location_index.py
uv run --with-requirements data/scripts/requirements.txt data/scripts/generate_advisories.py
```

**e. Check and ship.** Run `npm run dev`, search for one of the new cities, then `npm run lint && npm run build`. Commit `lib/climate-data.json`, `data/location_index.json`, the two CSVs updated by `add_cities.py` (`data/worldcities_enriched.csv`, `data/climate_all_500.csv`), plus `data/travel_advisories.json` if it changed. Push to deploy.

### Why new cities go at the end

Many cities tie on score (often 100), and the top-10 list takes tied cities in file order. Appending keeps the existing results stable; re-sorting the file would change which cities people see.

## 3. Deploy

The app is a Vercel project connected to GitHub: pushing `main` deploys it. No environment variables are needed.
