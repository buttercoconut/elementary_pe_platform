"""
FastAPI application entry point.
"""
from fastapi import FastAPI

from app.routes.activity import router as activity_router

app = FastAPI(
    title="Elementary PE Platform API",
    description="API for elementary physical education activities and score calculation.",
    version="0.1.0",
)

app.include_router(activity_router)

# Simple health‑check endpoint
@app.get("/health")
async def health_check():
    return {"status": "ok"}
