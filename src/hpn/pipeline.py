from __future__ import annotations

from dataclasses import dataclass

from .backends import NeuroBackend
from .content_field import CandidateScore, InMemoryContentField
from .mycelium import BehaviorEvent, MyceliumMemory, MyceliumState
from .neuro_loop import NeuroEncoder, NeuroResponse
from .safety import SafetyAssessment, SafetyLayer


@dataclass(frozen=True)
class PipelineDecision:
    candidate: CandidateScore
    state: MyceliumState
    safety: SafetyAssessment
    action: str
    confidence: float
    spike_count: float


class HumanPreferenceNeurocomputePipeline:
    """End-to-end research pipeline."""

    def __init__(
        self,
        content_field: InMemoryContentField,
        backend: NeuroBackend,
        memory: MyceliumMemory | None = None,
    ):
        self.content_field = content_field
        self.backend = backend
        self.memory = memory or MyceliumMemory()
        self.safety = SafetyLayer()
        self.encoder = NeuroEncoder()

    def ingest(self, events: list[BehaviorEvent]) -> None:
        self.memory.extend(events)

    def step(self, k: int = 8) -> PipelineDecision:
        state = self.memory.summarize()
        candidates = self.content_field.score_candidates(
            user_centroid=state.centroid,
            novelty_tolerance=state.novelty_tolerance,
            bridge_acceptance=state.bridge_acceptance,
            overload_sensitivity=state.overload_sensitivity,
            k=k,
        )
        candidate = candidates[0]
        safety = self.safety.assess(candidate, state)
        packet = self.encoder.encode(candidate, state, safety)
        response: NeuroResponse = self.backend.run(packet)
        return PipelineDecision(
            candidate=candidate,
            state=state,
            safety=safety,
            action=response.action,
            confidence=response.confidence,
            spike_count=float(response.spikes.sum()),
        )
