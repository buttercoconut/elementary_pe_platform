# Core logic for score calculation
from typing import Dict

# Example scoring rules: each activity has a base score, and bonus points can be added
BASE_SCORES = {
    1: 10,  # Jump rope
    2: 15,  # Dodgeball
    3: 20,  # Running
}


def calculate_score(activity_id: int, attempts: int, correct: int) -> int:
    """Calculate score for a student.

    Parameters
    ----------
    activity_id: int
        Identifier of the activity.
    attempts: int
        Number of attempts made.
    correct: int
        Number of correct completions.

    Returns
    -------
    int
        Total score.
    """
    base = BASE_SCORES.get(activity_id, 0)
    # Simple formula: base * correct - penalty per attempt
    penalty = attempts - correct
    score = base * correct - penalty * 2
    return max(score, 0)
