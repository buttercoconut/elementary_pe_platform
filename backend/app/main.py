"""FastAPI application entry point."""

from fastapi import FastAPI

from .routes.activity_routes import router as activity_router

app = FastAPI(
    title="Elementary PE Platform API",
    description="API for logging physical activities and calculating scores for elementary school children.",
    version="0.1.0",
)

app.include_router(activity_router)

# Simple health‑check endpoint
@app.get("/health", tags=["health"])
async def health_check():
    return {"status": "ok"}
