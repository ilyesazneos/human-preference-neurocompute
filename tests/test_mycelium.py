import numpy as np

from hpn.mycelium import BehaviorEvent, MyceliumMemory


def test_temporal_weight_recent_greater_than_old():
    memory = MyceliumMemory(half_life=10, fossil_floor=0.05)
    assert memory.temporal_weight(1) > memory.temporal_weight(100)
    assert memory.temporal_weight(10000) >= 0.05


def test_summarize_returns_centroid():
    memory = MyceliumMemory()
    memory.add(BehaviorEvent(time=0, kind="rating", value=1.0, embedding=np.ones(8)))
    state = memory.summarize(now=0)
    assert state.centroid.shape == (8,)
    assert state.total_weight > 0


def test_empty_memory_is_safe():
    state = MyceliumMemory().summarize()
    assert state.centroid.shape == (8,)
    assert state.total_weight == 0
