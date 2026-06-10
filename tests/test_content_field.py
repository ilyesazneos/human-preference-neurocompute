from hpn.simulation import synthetic_behavior_events, synthetic_content_field
from hpn.mycelium import MyceliumMemory


def test_content_field_scores_candidates():
    memory = MyceliumMemory()
    memory.extend(synthetic_behavior_events(n=10))
    state = memory.summarize()
    field = synthetic_content_field(n=12)
    scored = field.score_candidates(
        state.centroid,
        state.novelty_tolerance,
        state.bridge_acceptance,
        state.overload_sensitivity,
        k=5,
    )
    assert len(scored) == 5
    assert scored[0].adequacy >= scored[-1].adequacy
