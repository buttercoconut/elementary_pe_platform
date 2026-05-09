from pydantic import BaseModel
from typing import List, Optional

class Activity(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    video_url: Optional[str] = None
    safety_rules: Optional[List[str]] = None

    class Config:
        orm_mode = True
