from hpn.backends import LocalSimulationBackend
from hpn.pipeline import HumanPreferenceNeurocomputePipeline
from hpn.simulation import synthetic_behavior_events, synthetic_content_field


def main():
    events = synthetic_behavior_events(n=100)
    field = synthetic_content_field(n=60)
    pipeline = HumanPreferenceNeurocomputePipeline(field, LocalSimulationBackend(seed=5))
    pipeline.ingest(events)
    decision = pipeline.step(k=12)

    print("=== Human Preference Neurocompute synthetic run ===")
    print("candidate:", decision.candidate.item.content_id)
    print("adequacy:", round(decision.candidate.adequacy, 3))
    print("preference_quality:", round(decision.candidate.item.preference_quality, 3))
    print("learning_value:", round(decision.candidate.item.learning_value, 3))
    print("social_bridge:", round(decision.candidate.item.social_bridge, 3))
    print("safety_risk:", round(decision.safety.risk, 3), decision.safety.reasons)
    print("action:", decision.action)
    print("confidence:", round(decision.confidence, 3))
    print("spike_count:", round(decision.spike_count, 3))


if __name__ == "__main__":
    main()
