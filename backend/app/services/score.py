# Placeholder for future score calculation logic
from typing import List

from app.models.activity import Activity


def calculate_total_calories(activities: List[Activity]) -> int:
    return sum(act.calories_burned for act in activities)
