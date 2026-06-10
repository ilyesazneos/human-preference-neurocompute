from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .content_field import CandidateScore
from .mycelium import MyceliumState
from .safety import SafetyAssessment


@dataclass(frozen=True)
class NeuroPacket:
    stimulation: np.ndarray
    metadata: dict[str, float | str]


@dataclass(frozen=True)
class NeuroResponse:
    spikes: np.ndarray
    action: str
    confidence: float


class NeuroEncoder:
    """Encodes research state into virtual stimulation channels."""

    def encode(self, candidate: CandidateScore, state: MyceliumState, safety: SafetyAssessment) -> NeuroPacket:
        item = candidate.item
        stimulation = np.zeros(16, dtype=float)
        stimulation[0] = item.preference_quality
        stimulation[1] = candidate.mycelium_fit
        stimulation[2] = item.learning_value
        stimulation[3] = candidate.healthy_novelty
        stimulation[4] = item.social_bridge
        stimulation[5] = item.echo_distance
        stimulation[6] = 1.0 - item.overload_risk
        stimulation[7] = 1.0 - item.manipulation_risk
        stimulation[8] = state.novelty_tolerance
        stimulation[9] = state.bridge_acceptance
        stimulation[10] = 1.0 - state.overload_sensitivity
        stimulation[11] = min(1.0, state.total_weight / 50.0)
        stimulation[12] = candidate.adequacy
        stimulation[13] = 1.0 - safety.risk
        stimulation[14] = 1.0 if safety.action_bias == "bridge" else 0.0
        stimulation[15] = 1.0 if safety.action_bias == "review" else 0.0
        stimulation = np.clip(stimulation, 0.0, 1.0)
        return NeuroPacket(
            stimulation=stimulation,
            metadata={
                "content_id": item.content_id,
                "adequacy": float(candidate.adequacy),
                "safety_risk": float(safety.risk),
                "action_bias": safety.action_bias,
            },
        )


class LIFNetwork:
    """Tiny local leaky integrate-and-fire network for research simulation."""

    def __init__(self, n_neurons: int = 64, seed: int = 7):
        self.rng = np.random.default_rng(seed)
        self.n_neurons = n_neurons
        self.v = np.zeros(n_neurons, dtype=float)
        self.last_spikes = np.zeros(n_neurons, dtype=float)
        self.input_weights = self.rng.normal(0.12, 0.04, size=(n_neurons, 16))
        self.recurrent = self.rng.normal(0.0, 0.015, size=(n_neurons, n_neurons))
        np.fill_diagonal(self.recurrent, 0.0)
        self.decay = 0.86
        self.threshold = 0.85

    def step(self, stimulation: np.ndarray, steps: int = 8) -> np.ndarray:
        total_spikes = np.zeros(self.n_neurons, dtype=float)
        for _ in range(steps):
            current = self.input_weights @ stimulation + self.recurrent @ self.last_spikes
            self.v = self.decay * self.v + current
            spikes = (self.v >= self.threshold).astype(float)
            self.v[spikes == 1.0] = 0.0
            self.last_spikes = spikes
            total_spikes += spikes
        return total_spikes


class ActionDecoder:
    def decode(self, spikes: np.ndarray, safety_bias: str) -> NeuroResponse:
        promote_activity = spikes[0:16].sum()
        bridge_activity = spikes[16:32].sum()
        hold_activity = spikes[32:48].sum()
        review_activity = spikes[48:64].sum()
        activities = {
            "promote": promote_activity,
            "bridge": bridge_activity,
            "hold": hold_activity,
            "review": review_activity,
        }
        if safety_bias in {"hold", "review"}:
            activities[safety_bias] += 3.0
        elif safety_bias == "bridge":
            activities["bridge"] += 1.5

        action = max(activities, key=activities.get)
        total = sum(activities.values()) + 1e-9
        confidence = float(activities[action] / total)
        return NeuroResponse(spikes=spikes, action=action, confidence=confidence)
