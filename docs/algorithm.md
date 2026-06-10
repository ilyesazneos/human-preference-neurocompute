# Algorithm

The pipeline is intentionally explicit.

## Step 1: Build mycelium memory

Input behavior events are time-weighted and aggregated into a user state.

## Step 2: Retrieve candidates

The vector content field retrieves candidates near the user centroid, with room for safe novelty and social bridge candidates.

## Step 3: Score preference adequacy

Each candidate receives an adequacy score:

```text
adequacy =
    preference_quality
  + 0.25 * mycelium_fit
  + 0.20 * learning_value
  + 0.15 * social_bridge
  + 0.10 * healthy_novelty
  - 0.25 * overload_risk
  - 0.35 * manipulation_risk
  - 0.20 * echo_lock_in_risk
```

Explicit preference quality is the anchor term.

## Step 4: Safety route

If safety risk is high, the system can route the item to `hold` or `review` even when adequacy is high.

## Step 5: Neurocompute loop

The candidate/user state is encoded as a stimulation vector and sent to a backend.

- `LocalSimulationBackend` runs a small spike-based simulation.
- `CL1ReadyBackend` prepares a packet for future authorized closed-loop systems.

## Step 6: Decode action

The system returns:

```text
promote
bridge
hold
review
```
