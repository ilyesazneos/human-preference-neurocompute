from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Iterable

import numpy as np


@dataclass(frozen=True)
class BehaviorEvent:
    """Consented behavioral trace.

    These are behavioral proxies, not neural measurements.
    """

    time: float
    kind: str
    value: float
    embedding: np.ndarray
    confidence: float = 1.0
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class MyceliumState:
    centroid: np.ndarray
    total_weight: float
    novelty_tolerance: float
    bridge_acceptance: float
    overload_sensitivity: float
    rhythm: float
    layer_weights: dict[str, float]


class MyceliumMemory:
    """Time-compressed behavioral memory.

    Recent traces matter most. Older traces remain as weak fossil layers.
    """

    def __init__(
        self,
        half_life: float = 30.0,
        compression: float = 0.75,
        fossil_floor: float = 0.04,
    ):
        if half_life <= 0:
            raise ValueError("half_life must be positive")
        if not 0 <= fossil_floor < 1:
            raise ValueError("fossil_floor must be in [0, 1)")
        self.half_life = half_life
        self.compression = compression
        self.fossil_floor = fossil_floor
        self.events: list[BehaviorEvent] = []

    def add(self, event: BehaviorEvent) -> None:
        if event.embedding.ndim != 1:
            raise ValueError("event embedding must be a 1D vector")
        self.events.append(event)

    def extend(self, events: Iterable[BehaviorEvent]) -> None:
        for event in events:
            self.add(event)

    def temporal_weight(self, age: float) -> float:
        age = max(age, 0.0)
        decayed = np.exp(-((age / self.half_life) ** self.compression))
        return float(self.fossil_floor + (1.0 - self.fossil_floor) * decayed)

    def layer(self, age: float) -> str:
        if age <= 2:
            return "fresh"
        if age <= 14:
            return "recent"
        if age <= 90:
            return "rooted"
        if age <= 365:
            return "deep"
        return "fossil"

    def summarize(self, now: float | None = None) -> MyceliumState:
        if not self.events:
            return MyceliumState(
                centroid=np.zeros(8),
                total_weight=0.0,
                novelty_tolerance=0.5,
                bridge_acceptance=0.5,
                overload_sensitivity=0.5,
                rhythm=0.0,
                layer_weights={"fresh": 0, "recent": 0, "rooted": 0, "deep": 0, "fossil": 0},
            )

        if now is None:
            now = max(event.time for event in self.events)

        dim = self.events[0].embedding.shape[0]
        centroid = np.zeros(dim, dtype=float)
        total_weight = 0.0
        layer_weights = {"fresh": 0.0, "recent": 0.0, "rooted": 0.0, "deep": 0.0, "fossil": 0.0}

        novelty_signal = 0.0
        bridge_signal = 0.0
        overload_signal = 0.0
        rhythm_signal = 0.0

        for event in self.events:
            age = now - event.time
            w = self.temporal_weight(age) * event.confidence
            centroid += event.embedding * event.value * w
            total_weight += w
            layer_weights[self.layer(age)] += w

            if event.kind in {"save", "rating", "bridge_accept"}:
                novelty_signal += w * max(event.value, 0.0)
            if event.kind == "bridge_accept":
                bridge_signal += w
            if event.kind in {"skip", "bridge_reject"}:
                overload_signal += w * max(event.value, 0.0)
            if event.kind in {"scroll", "dwell"}:
                rhythm_signal += w * event.value

        if total_weight > 0:
            centroid = centroid / total_weight
            novelty_tolerance = float(np.clip(0.35 + 0.25 * novelty_signal / total_weight, 0.0, 1.0))
            bridge_acceptance = float(np.clip(0.35 + 0.65 * bridge_signal / total_weight, 0.0, 1.0))
            overload_sensitivity = float(np.clip(0.25 + 0.75 * overload_signal / total_weight, 0.0, 1.0))
            rhythm = float(rhythm_signal / total_weight)
        else:
            novelty_tolerance = bridge_acceptance = overload_sensitivity = 0.5
            rhythm = 0.0

        return MyceliumState(
            centroid=centroid,
            total_weight=float(total_weight),
            novelty_tolerance=novelty_tolerance,
            bridge_acceptance=bridge_acceptance,
            overload_sensitivity=overload_sensitivity,
            rhythm=rhythm,
            layer_weights={k: float(v) for k, v in layer_weights.items()},
        )
