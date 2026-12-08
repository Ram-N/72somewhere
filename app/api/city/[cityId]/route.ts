import { NextRequest, NextResponse } from 'next/server';
import { climateRows } from '@/lib/climate';

export async function GET(
  _request: NextRequest,
  { params }: { params: Promise<{ cityId: string }> }
) {
  const { cityId } = await params;
  const months = climateRows
    .filter((r) => r.city_id === cityId)
    .map(({ month, avg_high_temp_c, avg_low_temp_c, avg_precip_mm }) => ({ month, avg_high_temp_c, avg_low_temp_c, avg_precip_mm }));
  return NextResponse.json({ months });
}
