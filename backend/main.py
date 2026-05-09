from fastapi import FastAPI
from .app.routes import activity

app = FastAPI(title="Elementary PE Platform API")

app.include_router(activity.router)
