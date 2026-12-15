---
name: geospatial-maps-expert
description: Maps and geospatial data: MapLibre GL JS, Mapbox GL JS, Leaflet, deck.gl, and PostGIS. Use when embedding interactive vector maps, implementing location-based radius search, clustering thousands of markers, writing PostGIS spatial SQL (ST_DWithin, ST_MakePoint, ST_Distance), or visualizing GeoJSON datasets, routes, and heatmaps. Not for static map images or address geocoding alone.
---

# Geospatial & Maps Expert

## When to use / When NOT to use
Maps and geospatial data: MapLibre GL JS, Mapbox GL JS, Leaflet, deck.gl, and PostGIS. Use when embedding interactive vector maps, implementing location-based radius search, clustering thousands of markers, writing PostGIS spatial SQL (ST_DWithin, ST_MakePoint, ST_Distance), or visualizing GeoJSON datasets, routes, and heatmaps. Not for static map images or address geocoding alone.

## Description
Expert guide for integrating interactive mapping engines, geospatial vector tiles, and spatial database queries into modern web and mobile applications. Covers MapLibre GL JS (open-source, license-free), Mapbox GL JS v3, Leaflet, Google Maps Platform, deck.gl large-scale visualization, Supercluster client-side marker aggregation, and PostgreSQL/PostGIS spatial query optimization.

## Trigger Conditions
- Embedding interactive vector maps into React, Next.js, or mobile applications.
- Implementing location-based search (*"Find outlets within 5 km"*).
- Managing thousands of map markers with client-side clustering.
- Writing spatial SQL queries using PostGIS (`ST_DWithin`, `ST_MakePoint`, `ST_Distance`).
- Visualizing geospatial GeoJSON datasets, routes, and heatmaps.

## PostGIS Spatial Query Pattern (PostgreSQL)
```sql
CREATE EXTENSION IF NOT EXISTS postgis;
CREATE TABLE IF NOT EXISTS merchant_locations (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name VARCHAR(255) NOT NULL,
  address TEXT,
  geom GEOMETRY(Point, 4326) NOT NULL,
  created_at TIMESTAMPTZ DEFAULT NOW()
);
-- Crucial: GIST Spatial Index for sub-millisecond radius search
CREATE INDEX IF NOT EXISTS idx_merchant_geom ON merchant_locations USING GIST (geom);
-- Find nearest merchants within 5,000 meters (5 km); cast to GEOGRAPHY for true geodesic distance in meters
SELECT id, name, address,
  ST_Y(geom::geometry) AS latitude,
  ST_X(geom::geometry) AS longitude,
  ROUND(ST_Distance(geom::geography, ST_SetSRID(ST_MakePoint(:userLng, :userLat), 4326)::geography)::numeric, 1) AS distance_meters
FROM merchant_locations
WHERE ST_DWithin(geom::geography, ST_SetSRID(ST_MakePoint(:userLng, :userLat), 4326)::geography, 5000)
ORDER BY distance_meters ASC
LIMIT 20;
```

## High-Performance React Map Component (MapLibre GL JS)
Pattern: a client component holding `mapContainer`/`mapRef`, creating `new maplibregl.Map({ container, style: 'https://tiles.openfreemap.org/styles/liberty', center: [lng, lat], zoom: 12 })`, adding `NavigationControl`, and on `load` adding a GeoJSON source with built-in Supercluster (`cluster: true, clusterMaxZoom: 14, clusterRadius: 50`), a cluster circle layer (`filter: ['has', 'point_count']`, stepped `circle-radius`), and an unclustered point layer (`filter: ['!', ['has', 'point_count']]`). Clean up with `map.remove()` on unmount. Container: fixed height, full width, rounded, overflow hidden.

## Hard Guardrails
1. **Mandatory PostGIS Spatial GIST Index**: every column storing geospatial geometry or geography data (`geometry(Point, 4326)` or `geography`) MUST have an explicit GiST index (`CREATE INDEX ... USING GIST (geom)`). Spatial queries without it scan the whole table sequentially.
2. **Cast to GEOGRAPHY for real distances**: to compute true earth distance in meters/kilometers, cast `geom::geography`; geometry distance is in degrees and misleads radius search.
3. **Cluster client-side**: never render thousands of DOM nodes for markers. Use MapLibre's built-in WebGL clustering to keep rendering at 60 FPS.
4. **Parameterize coordinates**: pass user longitude/latitude and radius as bound parameters (`$1, $2, $3`), never string-interpolate them into SQL.
5. **Lazy-load map libraries**: dynamic-import the map component so the map bundle does not slow initial page load (LCP/INP).

## Backend Nearby Search (TypeScript)
```typescript
export async function getNearbyStores(userLat: number, userLng: number, radiusMeters = 5000) {
  const query = `
    SELECT id, name, address, ST_Y(geom) as lat, ST_X(geom) as lng,
      ROUND(ST_Distance(geom::geography, ST_SetSRID(ST_MakePoint($1, $2), 4326)::geography)::numeric, 1) as distance
    FROM merchant_locations
    WHERE ST_DWithin(geom::geography, ST_SetSRID(ST_MakePoint($1, $2), 4326)::geography, $3)
    ORDER BY distance ASC LIMIT 20;`;
  const result = await db.execute(query, [userLng, userLat, radiusMeters]);
  return result.rows;
}
```

## Verification
- Radius search returns only points within the requested meters, ordered by distance, with distances in meters (not degrees).
- `EXPLAIN` shows the GiST index used for the `ST_DWithin` predicate.
- Map renders clustered markers at low zoom and individual points at high zoom without DOM overload.
- Tile style loads (no broken tiles) and controls/popups remain readable and contrasted.

<!-- Source: roedyrustam/vibes-plug, skills/geospatial-maps-expert/SKILL.md, MIT (English section; orchestration/model-cascade sections omitted in text recovery). Text-only recovery via browser 2026-12-11. -->
