from pydantic import BaseModel
from datetime import datetime

class Activity(BaseModel):
    id: int
    name: str
    description: str | None = None
    duration_minutes: int
    calories_burned: int
    created_at: datetime
    updated_at: datetime
