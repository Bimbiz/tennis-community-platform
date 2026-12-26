"""Plain Elo: the comparison baseline and fallback for Glicko-2 (verification plan, section 4)."""
from __future__ import annotations

DEFAULT_ELO = 1500.0
DEFAULT_K = 32.0   # fixed on the training window before the final evaluation


def expected_score(rating_a: float, rating_b: float) -> float:
    """Probability that player A beats player B."""
    return 1.0 / (1.0 + 10 ** ((rating_b - rating_a) / 400.0))


def update(rating_a: float, rating_b: float, score_a: float, k: float = DEFAULT_K) -> tuple[float, float]:
    """Return new (rating_a, rating_b) after one game. score_a: 1 win, 0.5 draw, 0 loss for A.

    The two changes are equal and opposite, so the total rating in the system stays the same.
    """
    change = k * (score_a - expected_score(rating_a, rating_b))
    return rating_a + change, rating_b - change
