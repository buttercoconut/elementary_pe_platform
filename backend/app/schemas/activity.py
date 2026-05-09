from pydantic import BaseModel
from datetime import datetime

class ActivityCreate(BaseModel):
    name: str
    description: str | None = None
    duration_minutes: int
    calories_burned: int

class ActivityUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    duration_minutes: int | None = None
    calories_burned: int | None = None
