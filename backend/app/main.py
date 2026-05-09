from fastapi import FastAPI
from .routes.activity import router as activity_router

app = FastAPI(title="Elementary PE Platform API")
app.include_router(activity_router, prefix="/activities", tags=["activities"])

# Future routers can be included here
