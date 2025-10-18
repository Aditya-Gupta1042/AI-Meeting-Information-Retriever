"""Main FastAPI application entrypoint for the Meeting Transcription API."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.api import router as api_router
from app.logging_config import configure_logging
import logging

configure_logging()
logger = logging.getLogger("app")

app = FastAPI(title="Meeting Transcription API", version="1.0")

# Add CORS middleware BEFORE including routers
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Meeting Transcription API"}
