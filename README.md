# 72 Somewhere - MVP Web Application

Weather-first travel destination discovery. Find places based on your ideal climate.

## Tech Stack

- **Frontend:** Next.js 15 + React 19 + TypeScript
- **Styling:** Tailwind CSS
- **Data:** static JSON bundled with the API routes (`lib/climate-data.json`)
- **Hosting:** Vercel (recommended)

## Quick Start

### 1. Install Dependencies

```bash
npm install
```

### 2. Run Development Server

```bash
npm run dev
```

Open [http://localhost:3000](http://localhost:3000) in your browser.

## Features

### Implemented ✅

- Date range selection
- Temperature range sliders (0-40°C)
- "Find Places" search functionality
- "Surprise Me" random discovery
- Destination results with climate data
- Responsive design (mobile-friendly)
- Dark mode support

### Core User Flow

1. User selects travel dates (start/end)
2. User adjusts temperature range (default: 20-25°C)
3. User clicks "Find Places" or "Surprise Me"
4. App shows 5-10 matching destinations with:
   - City name and country
   - Average temperature
   - High/low temperature range
   - Precipitation levels

## Project Structure

```
app/
├── app/
│   ├── api/
│   │   └── search/
│   │       └── route.ts          # Search API endpoint
│   ├── globals.css               # Global styles
│   ├── layout.tsx                # Root layout
│   └── page.tsx                  # Home page with search UI
├── lib/
│   ├── climate-data.json         # Monthly climate per city
│   └── climate.ts                # Loads it as rows
├── public/                       # Static assets
├── package.json
└── README.md
```

## API Endpoints

### POST /api/search

Search for destinations matching weather criteria.

**Request:**
```json
{
  "startDate": "2024-06-01",
  "endDate": "2024-06-14",
  "minTemp": 20,
  "maxTemp": 25
}
```

**Response:**
```json
{
  "destinations": [
    {
      "city_name": "Barcelona",
      "country": "Spain",
      "avg_high": 24.5,
      "avg_low": 18.2,
      "avg_temp": 21.4,
      "avg_precip": 3.5
    }
  ]
}
```

## Climate Data

`lib/climate-data.json`: one line per city with 12-month arrays (January first), bundled with the API routes. No database or environment variables are needed.

```json
{"city_id": "...", "city_name": "...", "country": "...", "region": "...", "sub_region": "...",
 "high": [12 avg high °C], "low": [12 avg low °C], "precip": [12 avg daily precipitation, mm]}
```

It was exported from the old Supabase `seventy_two.climate` table on 2026-12-08. `lib/climate.ts` expands it into one row per city and month.

## Search Algorithm

1. Convert date range to months (e.g., June 1-14 → month 6)
2. Take the climate rows for those months
3. Filter by temperature range:
   - `avg_high_temp_c >= minTemp`
   - `avg_low_temp_c <= maxTemp`
4. Group results by city
5. Calculate average temps across selected months
6. Rank by closeness to target temperature
7. Return top 10 results

## Deployment

### Deploy to Vercel (Recommended)

1. Push code to GitHub
2. Go to [vercel.com](https://vercel.com)
3. Import your repository
4. Deploy (no environment variables needed)

Vercel automatically:
- Builds your Next.js app
- Serves API routes
- Provides free SSL
- Handles CDN distribution

## Testing with Sample Data

The MVP includes 20 diverse cities:

- **Hot climates:** Dubai, Bangkok, Mumbai, Singapore
- **Mediterranean:** Barcelona, Rome, Cape Town
- **Temperate:** Paris, London, Tokyo, Amsterdam
- **Cool:** Vancouver, Auckland
- **Varied:** New York, Mexico City, Rio, Buenos Aires, Seoul, Casablanca, Sydney

Try these test scenarios:

1. **Summer Europe:** June 1-14, 18-25°C → Should show Barcelona, Rome, Paris
2. **Winter Warmth:** Dec 1-14, 20-28°C → Dubai, Bangkok, Mumbai
3. **Spring Mild:** April 1-14, 15-22°C → Tokyo, Auckland, Amsterdam
4. **Surprise Me:** Random dates and temps for discovery

## Scaling to 500 Cities

When ready to expand:

```bash
cd ../data/scripts
python fetch_climate_data.py worldcities_top500.csv
```

Then add the new cities to `lib/climate-data.json`, one line each. No code changes needed.

## Troubleshooting

**No results returned**
- Try a broader temperature range
- Check the city is in `lib/climate-data.json`

**Build errors**
- Run `npm install` again
- Check Node.js version (needs 18+)
- Delete `.next` folder and rebuild

## Next Steps

- [ ] Add map view of destinations
- [ ] Add precipitation preference filter
- [ ] Add "feels like" temperature
- [ ] Add user accounts and saved searches
- [ ] Add flight/hotel booking links
- [ ] Expand to 500 cities
- [ ] Add seasonal photos for each city

## License

MIT
