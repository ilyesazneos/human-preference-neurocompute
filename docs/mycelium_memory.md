# Behavioral mycelium memory

The mycelium memory is a metaphor for time-layered behavioral context.

Recent behavior should strongly influence adaptation. Older behavior should not disappear entirely; it should remain as a faint trace.

## Temporal weighting

The memory uses a compressed exponential decay:

```text
weight(age) = fossil_floor + (1 - fossil_floor) * exp(-((age / half_life) ** compression))
```

Where:

- `age` is the age of the event,
- `half_life` controls how quickly events fade,
- `compression` controls curve shape,
- `fossil_floor` preserves a minimal historical trace.

## Layers

Events can be described as:

```text
fresh   -> very recent behavior
recent  -> short-term pattern
rooted  -> medium-term habit
deep    -> older but meaningful trace
fossil  -> weak historical trace
```

The resulting user state contains:

- weighted preference centroid,
- weighted behavior rhythm,
- novelty tolerance estimate,
- bridge acceptance estimate,
- overload sensitivity estimate.
