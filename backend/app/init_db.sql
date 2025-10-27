-- create a table for islands and flood risk polygons
CREATE EXTENSION IF NOT EXISTS postgis;
CREATE TABLE IF NOT EXISTS islands (
  id serial PRIMARY KEY,
  name text,
  geom geometry(Polygon, 4326)
);

CREATE TABLE IF NOT EXISTS flood_risks (
  id serial PRIMARY KEY,
  island_id integer REFERENCES islands(id),
  risk_score numeric,
  geom geometry(Polygon, 4326),
  recorded_at timestamptz DEFAULT now()
);

-- sample island
INSERT INTO islands (name, geom)
VALUES (
  'Demo Island',
  ST_SetSRID(ST_GeomFromText('POLYGON((73.495 4.175,73.505 4.175,73.505 4.185,73.495 4.185,73.495 4.175))'),4326)
);
