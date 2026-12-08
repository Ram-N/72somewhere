"""
add_cities.py

Adds cities to the app: takes a cities CSV (worldcities columns) plus its fetched
climate CSV and appends one line per new city to lib/climate-data.json, which the
API routes read. New cities go at the end so existing rankings don't shift
(tied scores are ranked in file order).

Also appends the cities to worldcities_enriched.csv and climate_all_500.csv so
generate_location_index.py and generate_advisories.py pick them up.

Safe to re-run: cities already in the JSON or the CSVs are skipped.

USAGE:
  cd /home/ram/projects/72somewhere
  uv run data/scripts/add_cities.py data/worldcities_travel30.csv \
      data/climate_data_worldcities_travel30.csv
  uv run data/scripts/generate_location_index.py   # search autocomplete
  uv run data/scripts/generate_advisories.py       # if a new country was added
"""

import csv
import json
import os
import sys

DATA_DIR = os.path.join(os.path.dirname(__file__), "..")
CLIMATE_JSON = os.path.join(DATA_DIR, "..", "lib", "climate-data.json")
ENRICHED_CSV = os.path.join(DATA_DIR, "worldcities_enriched.csv")
CLIMATE_MERGED_CSV = os.path.join(DATA_DIR, "climate_all_500.csv")


def num(value):
    """'26.74' -> 26.74, '0.0' -> 0: matches how the exported file writes numbers."""
    x = float(value)
    return int(x) if x.is_integer() else x


def main(cities_csv, climate_csv):
    with open(cities_csv, encoding="utf-8") as f:
        cities = list(csv.DictReader(f))
    with open(climate_csv, encoding="utf-8") as f:
        climate = list(csv.DictReader(f))

    # Region comes from existing cities in the same country
    with open(ENRICHED_CSV, encoding="utf-8") as f:
        enriched_fields = csv.DictReader(f).fieldnames
        f.seek(0)
        enriched = list(csv.DictReader(f))
    regions = {}
    for row in enriched:
        regions.setdefault(row["country"], (row["region"], row["sub_region"], row["intermediate_region"]))
    enriched_ids = {row["id"] for row in enriched}

    missing_region = sorted({c["country"] for c in cities} - regions.keys())
    if missing_region:
        sys.exit(f"ERROR: no region known for {missing_region}")

    by_city = {}
    for row in climate:
        by_city.setdefault(row["city_id"], []).append(row)
    incomplete = [c["city_ascii"] for c in cities if len(by_city.get(c["id"], [])) != 12]
    if incomplete:
        sys.exit(f"ERROR: climate data missing or incomplete (need 12 months) for {incomplete}")

    # One JSON line per city, in the same shape and number style as the existing file
    with open(CLIMATE_JSON, encoding="utf-8") as f:
        text = f.read()
    json_ids = {c["city_id"] for c in json.loads(text)}
    lines = []
    for c in cities:
        if c["id"] in json_ids:
            continue
        region, sub_region, _ = regions[c["country"]]
        months = sorted(by_city[c["id"]], key=lambda r: int(r["month"]))
        lines.append(json.dumps({
            "city_id": c["id"],
            "city_name": months[0]["city_name"],
            "country": months[0]["country"],
            "region": region,
            "sub_region": sub_region,
            "high": [num(m["avg_high_temp_c"]) for m in months],
            "low": [num(m["avg_low_temp_c"]) for m in months],
            "precip": [num(m["avg_precip_mm"]) for m in months],
        }, ensure_ascii=False, separators=(",", ":")))
    if lines:
        body = text.rstrip()
        assert body.endswith("]"), f"{CLIMATE_JSON} doesn't end with ]"
        text = body[:-1].rstrip() + ",\n" + ",\n".join(lines) + "\n]\n"
        json.loads(text)  # refuse to write a broken file
        with open(CLIMATE_JSON, "w", encoding="utf-8") as f:
            f.write(text)

    # Keep local copies in sync (skip rows already present so re-runs are safe)
    new_cities = [c for c in cities if c["id"] not in enriched_ids]
    with open(ENRICHED_CSV, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=enriched_fields, extrasaction="ignore")
        for c in new_cities:
            region, sub_region, intermediate = regions[c["country"]]
            writer.writerow({**c, "region": region, "sub_region": sub_region, "intermediate_region": intermediate})

    with open(CLIMATE_MERGED_CSV, encoding="utf-8") as f:
        merged_ids = {row["city_id"] for row in csv.DictReader(f)}
    fieldnames = ["city_id", "city_name", "country", "month", "avg_high_temp_c", "avg_low_temp_c", "avg_precip_mm"]
    with open(CLIMATE_MERGED_CSV, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        for c in cities:
            if c["id"] not in merged_ids:
                writer.writerows(sorted(by_city[c["id"]], key=lambda r: int(r["month"])))

    print(f"Appended {len(lines)} of {len(cities)} cities to lib/climate-data.json")
    print(f"Appended {len(new_cities)} cities to worldcities_enriched.csv and climate_all_500.csv")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
