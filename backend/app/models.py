from sqlalchemy import Column, Integer, Text, Numeric, ForeignKey, DateTime
from sqlalchemy.sql import func
from geoalchemy2 import Geometry
from .database import Base

class Island(Base):
    __tablename__ = "islands"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(Text)
    geom = Column(Geometry(geometry_type='POLYGON', srid=4326))

class FloodRisk(Base):
    __tablename__ = "flood_risks"
    id = Column(Integer, primary_key=True, index=True)
    island_id = Column(Integer, ForeignKey("islands.id"))
    risk_score = Column(Numeric)
    geom = Column(Geometry(geometry_type='POLYGON', srid=4326))
    recorded_at = Column(DateTime(timezone=True), server_default=func.now())
