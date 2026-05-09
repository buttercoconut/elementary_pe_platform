"""
Service layer for score calculation.
"""
from typing import Dict

# In a real application this would be replaced by a database or external service.
# For demo purposes we keep a simple in‑memory mapping of activity id to base points.
BASE_POINTS: Dict[int, int] = {
    1: 10,  # 줄넘기
    2: 8,   # 피구
    3: 12,  # 축구
}

BONUS_POINTS_PER_LEVEL = 2


def calculate_score(activity_id: int, level: int) -> int:
    """Calculate score for a given activity and difficulty level.

    Parameters
    ----------
    activity_id: int
        Identifier of the activity.
    level: int
        Difficulty level (1‑5). Higher levels give more bonus points.

    Returns
    -------
    int
        Total score.
    """
    base = BASE_POINTS.get(activity_id, 5)
    bonus = min(max(level, 1), 5) * BONUS_POINTS_PER_LEVEL
    return base + bonus
