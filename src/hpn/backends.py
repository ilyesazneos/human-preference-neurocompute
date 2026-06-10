from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

import numpy as np

from .neuro_loop import ActionDecoder, LIFNetwork, NeuroPacket, NeuroResponse


class NeuroBackend(Protocol):
    def run(self, packet: NeuroPacket) -> NeuroResponse:
        ...


class LocalSimulationBackend:
    """Local spike-based simulation backend."""

    def __init__(self, seed: int = 7):
        self.network = LIFNetwork(seed=seed)
        self.decoder = ActionDecoder()

    def run(self, packet: NeuroPacket) -> NeuroResponse:
        spikes = self.network.step(packet.stimulation)
        return self.decoder.decode(spikes, str(packet.metadata.get("action_bias", "promote")))


@dataclass(frozen=True)
class CL1ExperimentPacket:
    stimulation: list[float]
    metadata: dict[str, float | str]
    note: str


class CL1ReadyBackend:
    """Placeholder backend for future authorized CL1-like experimentation.

    It does not call external APIs. It simply prepares inspectable experiment packets.
    """

    def __init__(self):
        self.last_packet: CL1ExperimentPacket | None = None

    def prepare_packet(self, packet: NeuroPacket) -> CL1ExperimentPacket:
        experiment = CL1ExperimentPacket(
            stimulation=[float(x) for x in packet.stimulation],
            metadata=dict(packet.metadata),
            note="Research placeholder only. Not a Cortical Labs API call.",
        )
        self.last_packet = experiment
        return experiment

    def run(self, packet: NeuroPacket) -> NeuroResponse:
        self.prepare_packet(packet)
        # Conservative placeholder response: do not promote based on unexecuted hardware.
        return NeuroResponse(spikes=np.zeros(64), action="hold", confidence=1.0)
