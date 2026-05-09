"""
Activity model representing a physical education activity.
"""
from datetime import datetime
from typing import List

class Activity:
    """Simple in‑memory Activity entity.

    Attributes
    ----------
    id: int
        Unique identifier.
    name: str
        Name of the activity (e.g., "줄넘기", "피구").
    description: str
        Short description.
    video_url: str
        URL to demonstration video.
    safety_rules: List[str]
        List of safety rules.
    created_at: datetime
        Timestamp.
    """

    def __init__(
        self,
        id: int,
        name: str,
        description: str,
        video_url: str,
        safety_rules: List[str],
        created_at: datetime | None = None,
    ) -> None:
        self.id = id
        self.name = name
        self.description = description
        self.video_url = video_url
        self.safety_rules = safety_rules
        self.created_at = created_at or datetime.utcnow()

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "video_url": self.video_url,
            "safety_rules": self.safety_rules,
            "created_at": self.created_at.isoformat(),
        }
