"""Service layer for score calculation."""

from typing import List

from ..models.activity import ActivityRecord

# Simple scoring rules – these can be expanded or replaced with a more
# sophisticated algorithm if needed.
# Each activity type has a base score per minute and a multiplier for
# repetitions.
ACTIVITY_SCORES = {
    "jumping_jacks": 10,  # points per minute
    "squats": 8,
    "push_ups": 12,
    "running": 15,
    "cycling": 14,
}

REPETITION_MULTIPLIER = 1.5


def calculate_activity_score(activity: ActivityRecord) -> float:
    """Calculate the score for a single activity record.

    Parameters
    ----------
    activity: ActivityRecord
        The activity record.

    Returns
    -------
    float
        The calculated score.
    """
    base = ACTIVITY_SCORES.get(activity.activity_type, 5)
    score = base * activity.duration_minutes
    if activity.repetitions:
        score *= REPETITION_MULTIPLIER
    return score


def calculate_total_score(activities: List[ActivityRecord]) -> float:
    """Calculate the total score for a list of activities.

    Parameters
    ----------
    activities: List[ActivityRecord]
        List of activity records.

    Returns
    -------
    float
        Total score.
    """
    return sum(calculate_activity_score(a) for a in activities)

# Expose a simple API that could be used by the router
class ScoreService:
    @staticmethod
    def get_score_for_child(child_log: "ChildActivityLog") -> float:
        return calculate_total_score(child_log.activities)

# Import ChildActivityLog for type hinting
from ..models.activity import ChildActivityLog
