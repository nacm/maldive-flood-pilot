from pydantic import BaseModel
from typing import Optional, List, Any
from datetime import datetime

class RiskSummary(BaseModel):
    id: int
    island_id: int
    risk_score: float
    recorded_at: datetime
    # geom as geojson
    geom: Any

class TimeSeriesPoint(BaseModel):
    ts: datetime
    value: float
