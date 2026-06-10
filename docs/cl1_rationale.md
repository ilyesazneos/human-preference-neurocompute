# CL1-ready rationale

The project includes a CL1-ready backend abstraction, but it does not implement a proprietary hardware API.

## Why not just use a classic recommender?

A classic recommender usually computes a score from stored vectors:

```text
user_embedding + content_embedding -> score
```

That is useful, but it does not directly test closed-loop adaptation dynamics.

This project asks a different question:

```text
preference state -> stimulation -> response -> policy update -> next candidate
```

A closed-loop neurocompute setting is relevant because it can frame recommendation as an adaptive experiment rather than a static ranking computation.

## What might neurocomputing add?

The research hypothesis is that closed-loop neurocomputing may expose useful dynamics around:

- habituation,
- novelty response,
- overload,
- fatigue,
- gradual de-clustering,
- recovery from echo lock-in,
- balance between explicit preference and behavioral impulse.

These are hypotheses to test, not claims of superiority.

## What the project does today

The current implementation provides:

- a local spike-based simulation backend,
- a stimulation encoder,
- an action decoder,
- a placeholder CL1-ready backend that prepares experiment packets.

## What it does not do

It does not:

- connect to Cortical Labs systems,
- emulate proprietary hardware,
- claim biological validity,
- infer a human user's real neural state,
- diagnose or treat cognitive decline.
