from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

import numpy as np


def cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    denom = (np.linalg.norm(a) * np.linalg.norm(b)) + 1e-9
    return float(np.dot(a, b) / denom)


@dataclass(frozen=True)
class ContentItem:
    content_id: str
    embedding: np.ndarray
    preference_quality: float
    learning_value: float = 0.5
    novelty: float = 0.5
    difficulty: float = 0.5
    social_bridge: float = 0.5
    echo_distance: float = 0.5
    overload_risk: float = 0.2
    manipulation_risk: float = 0.0
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class CandidateScore:
    item: ContentItem
    similarity: float
    mycelium_fit: float
    healthy_novelty: float
    echo_lock_in_risk: float
    adequacy: float


class InMemoryContentField:
    """Small inspectable vector content field."""

    def __init__(self, items: list[ContentItem]):
        self.items = list(items)
        if not self.items:
            raise ValueError("content field must contain at least one item")

    def search(self, user_centroid: np.ndarray, k: int = 10) -> list[tuple[ContentItem, float]]:
        scored = [(item, cosine_similarity(user_centroid, item.embedding)) for item in self.items]
        scored.sort(key=lambda x: x[1], reverse=True)
        return scored[:k]

    def score_candidates(
        self,
        user_centroid: np.ndarray,
        novelty_tolerance: float,
        bridge_acceptance: float,
        overload_sensitivity: float,
        k: int = 10,
    ) -> list[CandidateScore]:
        results: list[CandidateScore] = []
        for item, similarity in self.search(user_centroid, k=k):
            mycelium_fit = (similarity + 1.0) / 2.0
            novelty_gap = abs(item.novelty - novelty_tolerance)
            healthy_novelty = float(np.clip(1.0 - novelty_gap, 0.0, 1.0))
            echo_lock_in_risk = float(np.clip((1.0 - item.echo_distance) * (1.0 - item.social_bridge), 0.0, 1.0))
            bridge_bonus = item.social_bridge * bridge_acceptance
            overload_penalty = item.overload_risk * (0.5 + overload_sensitivity)

            adequacy = (
                item.preference_quality
                + 0.25 * mycelium_fit
                + 0.20 * item.learning_value
                + 0.15 * bridge_bonus
                + 0.10 * healthy_novelty
                - 0.25 * overload_penalty
                - 0.35 * item.manipulation_risk
                - 0.20 * echo_lock_in_risk
            )
            results.append(
                CandidateScore(
                    item=item,
                    similarity=float(similarity),
                    mycelium_fit=float(mycelium_fit),
                    healthy_novelty=healthy_novelty,
                    echo_lock_in_risk=echo_lock_in_risk,
                    adequacy=float(adequacy),
                )
            )
        results.sort(key=lambda x: x.adequacy, reverse=True)
        return results
