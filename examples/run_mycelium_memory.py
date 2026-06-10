from hpn.mycelium import MyceliumMemory
from hpn.simulation import synthetic_behavior_events


def main():
    memory = MyceliumMemory(half_life=25, compression=0.75, fossil_floor=0.05)
    memory.extend(synthetic_behavior_events(n=120))
    state = memory.summarize()
    print("=== Behavioral mycelium memory ===")
    print("total_weight:", round(state.total_weight, 3))
    print("novelty_tolerance:", round(state.novelty_tolerance, 3))
    print("bridge_acceptance:", round(state.bridge_acceptance, 3))
    print("overload_sensitivity:", round(state.overload_sensitivity, 3))
    print("layer_weights:")
    for layer, weight in state.layer_weights.items():
        print(f"  {layer}: {weight:.3f}")


if __name__ == "__main__":
    main()
