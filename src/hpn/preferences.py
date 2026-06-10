from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

import numpy as np


def sigmoid(x: float | np.ndarray) -> float | np.ndarray:
    return 1.0 / (1.0 + np.exp(-x))


@dataclass(frozen=True)
class RatingEvent:
    """Explicit rating on a 0..10 scale.

    `None` means not rated. A rating of 0 is a real rating.
    """

    content_id: str
    rating: float | None
    weight: float = 1.0

    def normalized(self) -> float | None:
        if self.rating is None:
            return None
        if not 0 <= self.rating <= 10:
            raise ValueError("rating must be between 0 and 10, or None")
        return self.rating / 10.0


@dataclass(frozen=True)
class PairwisePreference:
    """Pairwise human preference: winner preferred over loser."""

    winner_id: str
    loser_id: str
    weight: float = 1.0


class PreferenceModel:
    """Small explicit-preference model.

    It combines direct 0..10 ratings with Bradley-Terry pairwise updates.
    This model is intentionally simple and inspectable.
    """

    def __init__(self, learning_rate: float = 0.05, prior: float = 0.5):
        self.learning_rate = learning_rate
        self.prior = prior
        self._scores: dict[str, float] = {}
        self._rating_weight: dict[str, float] = {}

    def score(self, content_id: str) -> float:
        return self._scores.get(content_id, self.prior)

    def scores(self) -> dict[str, float]:
        return dict(self._scores)

    def update_rating(self, event: RatingEvent) -> None:
        normalized = event.normalized()
        if normalized is None:
            return
        old_weight = self._rating_weight.get(event.content_id, 0.0)
        old_score = self._scores.get(event.content_id, self.prior)
        new_weight = old_weight + event.weight
        new_score = (old_score * old_weight + normalized * event.weight) / max(new_weight, 1e-9)
        self._scores[event.content_id] = float(new_score)
        self._rating_weight[event.content_id] = float(new_weight)

    def update_pairwise(self, event: PairwisePreference) -> None:
        winner = self.score(event.winner_id)
        loser = self.score(event.loser_id)
        p = float(sigmoid(winner - loser))
        error = (1.0 - p) * event.weight
        self._scores[event.winner_id] = float(winner + self.learning_rate * error)
        self._scores[event.loser_id] = float(loser - self.learning_rate * error)

    def fit(self, ratings: Iterable[RatingEvent] = (), pairs: Iterable[PairwisePreference] = ()) -> None:
        for rating in ratings:
            self.update_rating(rating)
        for pair in pairs:
            self.update_pairwise(pair)
