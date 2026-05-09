"""
Pydantic schemas for Activity.
"""
from datetime import datetime
from typing import List

from pydantic import BaseModel, HttpUrl

class ActivityBase(BaseModel):
    name: str
    description: str
    video_url: HttpUrl
    safety_rules: List[str]

class ActivityCreate(ActivityBase):
    pass

class ActivityRead(ActivityBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True
