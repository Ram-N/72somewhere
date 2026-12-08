import climateData from './climate-data.json';

// Monthly climate per city, exported once from Supabase's seventy_two.climate (2026-12-08).
// The file is bundled with the API routes; to add cities, add lines to climate-data.json.
type CityClimate = {
  city_id: string;
  city_name: string;
  country: string;
  region: string;
  sub_region: string;
  high: number[]; // avg high °C, January first
  low: number[]; // avg low °C
  precip: number[]; // avg daily precipitation, mm
};

export type ClimateRow = {
  city_id: string;
  city_name: string;
  country: string;
  region: string;
  sub_region: string;
  month: number;
  avg_high_temp_c: number;
  avg_low_temp_c: number;
  avg_precip_mm: number;
};

// One row per city and month, the shape the old climate table had.
export const climateRows: ClimateRow[] = (climateData as CityClimate[]).flatMap((c) =>
  c.high.map((_, i) => ({
    city_id: c.city_id,
    city_name: c.city_name,
    country: c.country,
    region: c.region,
    sub_region: c.sub_region,
    month: i + 1,
    avg_high_temp_c: c.high[i],
    avg_low_temp_c: c.low[i],
    avg_precip_mm: c.precip[i],
  })),
);
