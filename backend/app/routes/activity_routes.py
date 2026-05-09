"""API routes for activity and score endpoints."""

from fastapi import APIRouter, HTTPException, status
from typing import List

from ..models.activity import ChildActivityLog, ActivityRecord
from ..services.score_service import ScoreService

router = APIRouter(prefix="/activities", tags=["activities"])

# In-memory store – in a real app this would be a database
_activity_store: dict[str, List[ActivityRecord]] = {}

@router.post("/log", status_code=status.HTTP_201_CREATED)
async def log_activities(log: ChildActivityLog):
    """Store a list of activities for a child.

    The endpoint simply appends the activities to an in‑memory list.  In a
    production system you would persist the data to a database.
    """
    _activity_store.setdefault(log.child_id, []).extend(log.activities)
    return {"message": "Activities logged successfully"}

@router.get("/score/{child_id}")
async def get_score(child_id: str):
    """Return the total score for a child.

    If the child has no recorded activities, a 404 is returned.
    """
    activities = _activity_store.get(child_id)
    if activities is None:
        raise HTTPException(status_code=404, detail="Child not found")
    total_score = ScoreService.get_score_for_child(ChildActivityLog(child_id=child_id, activities=activities))
    return {"child_id": child_id, "total_score": total_score}

# Endpoint to retrieve all logged activities – useful for debugging
@router.get("/list/{child_id}")
async def list_activities(child_id: str):
    activities = _activity_store.get(child_id)
    if activities is None:
        raise HTTPException(status_code=404, detail="Child not found")
    return activities
