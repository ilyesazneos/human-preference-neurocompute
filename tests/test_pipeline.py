from hpn.backends import CL1ReadyBackend, LocalSimulationBackend
from hpn.pipeline import HumanPreferenceNeurocomputePipeline
from hpn.simulation import synthetic_behavior_events, synthetic_content_field


def test_local_pipeline_returns_action():
    pipeline = HumanPreferenceNeurocomputePipeline(
        synthetic_content_field(n=10),
        LocalSimulationBackend(seed=1),
    )
    pipeline.ingest(synthetic_behavior_events(n=20))
    decision = pipeline.step(k=5)
    assert decision.action in {"promote", "bridge", "hold", "review"}
    assert decision.candidate.item.content_id.startswith("content_")


def test_cl1_ready_backend_prepares_packet():
    backend = CL1ReadyBackend()
    pipeline = HumanPreferenceNeurocomputePipeline(synthetic_content_field(n=8), backend)
    pipeline.ingest(synthetic_behavior_events(n=20))
    decision = pipeline.step(k=4)
    assert decision.action == "hold"
    assert backend.last_packet is not None
    assert "Not a Cortical Labs API call" in backend.last_packet.note
