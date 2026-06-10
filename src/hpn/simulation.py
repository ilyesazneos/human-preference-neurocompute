from __future__ import annotations

import numpy as np

from .content_field import ContentItem, InMemoryContentField
from .mycelium import BehaviorEvent


KINDS = ["rating", "save", "skip", "dwell", "scroll", "bridge_accept", "bridge_reject"]


def synthetic_behavior_events(n: int = 80, dim: int = 8, seed: int = 11) -> list[BehaviorEvent]:
    rng = np.random.default_rng(seed)
    interest = rng.normal(0.0, 1.0, dim)
    interest = interest / (np.linalg.norm(interest) + 1e-9)
    events: list[BehaviorEvent] = []
    for i in range(n):
        kind = str(rng.choice(KINDS, p=[0.22, 0.14, 0.12, 0.18, 0.18, 0.10, 0.06]))
        age_order_time = float(i)
        drift = rng.normal(0.0, 0.25, dim)
        embedding = interest + drift
        if kind == "rating":
            value = float(rng.uniform(0.5, 1.0))
        elif kind in {"save", "bridge_accept"}:
            value = 1.0
        elif kind in {"skip", "bridge_reject"}:
            value = float(rng.uniform(0.3, 1.0))
        else:
            value = float(rng.uniform(0.2, 1.0))
        events.append(
            BehaviorEvent(
                time=age_order_time,
                kind=kind,
                value=value,
                embedding=embedding.astype(float),
                confidence=float(rng.uniform(0.7, 1.0)),
                metadata={"synthetic": True},
            )
        )
    return events


def synthetic_content_field(n: int = 40, dim: int = 8, seed: int = 13) -> InMemoryContentField:
    rng = np.random.default_rng(seed)
    items: list[ContentItem] = []
    for i in range(n):
        embedding = rng.normal(0.0, 1.0, dim)
        preference_quality = float(rng.beta(5, 2))
        manipulation = float(rng.beta(1.5, 8))
        if i % 11 == 0:
            manipulation = float(rng.uniform(0.6, 0.95))
        item = ContentItem(
            content_id=f"content_{i:03d}",
            embedding=embedding,
            preference_quality=preference_quality,
            learning_value=float(rng.beta(3, 2)),
            novelty=float(rng.uniform(0.0, 1.0)),
            difficulty=float(rng.uniform(0.1, 0.9)),
            social_bridge=float(rng.beta(2, 2)),
            echo_distance=float(rng.uniform(0.0, 1.0)),
            overload_risk=float(rng.beta(2, 6)),
            manipulation_risk=manipulation,
            metadata={"title": f"Synthetic candidate {i}"},
        )
        items.append(item)
    return InMemoryContentField(items)
