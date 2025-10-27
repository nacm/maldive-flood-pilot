from fastapi import FastAPI
from .api import router
from . import models
from .database import engine
import os

# create tables if not present (safe for demo)
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Maldives Flood Pilot API")
app.include_router(router)
