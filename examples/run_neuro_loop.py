from hpn.backends import CL1ReadyBackend, LocalSimulationBackend
from hpn.pipeline import HumanPreferenceNeurocomputePipeline
from hpn.simulation import synthetic_behavior_events, synthetic_content_field


def main():
    events = synthetic_behavior_events(n=80)
    field = synthetic_content_field(n=30)

    local = HumanPreferenceNeurocomputePipeline(field, LocalSimulationBackend(seed=9))
    local.ingest(events)
    decision = local.step()
    print("=== Local neurocompute simulation ===")
    print("content:", decision.candidate.item.content_id)
    print("action:", decision.action)
    print("spikes:", decision.spike_count)

    cl1 = CL1ReadyBackend()
    cl1_pipeline = HumanPreferenceNeurocomputePipeline(field, cl1)
    cl1_pipeline.ingest(events)
    cl1_decision = cl1_pipeline.step()
    print("\n=== CL1-ready placeholder ===")
    print("action:", cl1_decision.action)
    print("prepared_packet_note:", cl1.last_packet.note if cl1.last_packet else None)


if __name__ == "__main__":
    main()
