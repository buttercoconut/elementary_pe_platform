from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.activity import router as activity_router

app = FastAPI(title="Elementary PE Platform API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(activity_router, prefix="/activities", tags=["activities"])

@app.get("/health")
async def health_check():
    return {"status": "ok"}
