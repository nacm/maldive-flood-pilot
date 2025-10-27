from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .database import SessionLocal
from . import models, schemas
from sqlalchemy import text
from shapely.geometry import mapping
import json

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/health")
def health():
    return {"status": "ok"}

@router.get("/api/risk/geojson")
def get_risk_geojson(db: Session = Depends(get_db)):
    """
    Returns a GeoJSON FeatureCollection of flood_risks.
    If no rows exist, return a sample polygon (computed from islands).
    """
    q = db.execute(text("""
      SELECT id, island_id, risk_score, ST_AsGeoJSON(geom) as geomjson, recorded_at
      FROM flood_risks
      ORDER BY recorded_at DESC
      LIMIT 100;
    """))
    rows = q.fetchall()
    features = []
    if rows:
        for r in rows:
            geom = json.loads(r.geomjson)
            features.append({
                "type":"Feature",
                "properties": {
                    "id": r.id,
                    "island_id": r.island_id,
                    "risk_score": float(r.risk_score) if r.risk_score is not None else None,
                    "recorded_at": r.recorded_at.isoformat() if r.recorded_at else None
                },
                "geometry": geom
            })
    else:
        # fallback: create simple feature from islands table
        q2 = db.execute(text("SELECT id, name, ST_AsGeoJSON(geom) as geomjson FROM islands LIMIT 10;"))
        for r in q2:
            geom = json.loads(r.geomjson)
            features.append({
                "type":"Feature",
                "properties": {"id": r.id, "name": r.name, "risk_score": 0.1},
                "geometry": geom
            })
    return {"type":"FeatureCollection", "features": features}

@router.get("/api/sensor/series")
def sensor_series(db: Session = Depends(get_db)):
    """
    Returns sample time-series for tide / rainfall for demo purposes.
    Real implementation should query TimescaleDB or sensors table.
    """
    from datetime import datetime, timedelta
    now = datetime.utcnow()
    points = []
    for i in range(48):
        points.append({"ts": (now - timedelta(hours=47-i)).isoformat(), "value": 0.2*i % 6 + (i%5)/5.0})
    return {"series": points}
