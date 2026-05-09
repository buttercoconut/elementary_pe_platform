"""Data models for activity records."""

from datetime import datetime
from typing import List

from pydantic import BaseModel, Field

class ActivityRecord(BaseModel):
    """Represents a single activity performed by a child.

    Attributes
    ----------
    activity_type: str
        The type of activity (e.g., "jumping_jacks", "squats").
    duration_minutes: float
        Duration of the activity in minutes.
    repetitions: int | None
        Number of repetitions for activities that are counted by reps.
    timestamp: datetime
        When the activity was performed.
    """

    activity_type: str = Field(..., description="Type of activity performed")
    duration_minutes: float = Field(..., gt=0, description="Duration in minutes")
    repetitions: int | None = Field(None, ge=0, description="Number of repetitions, if applicable")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Timestamp of the activity")

    class Config:
        orm_mode = True

# Example of a list of activities for a single child
class ChildActivityLog(BaseModel):
    child_id: str
    activities: List[ActivityRecord]

    class Config:
        orm_mode = True
