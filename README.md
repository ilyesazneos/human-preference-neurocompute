# Human Preference Neurocompute

**Closed-loop neurocomputing for human preference learning and humane content adaptation.**

Human Preference Neurocompute is a research simulator for studying how explicit human preferences can guide adaptive content selection in a closed-loop neurocomputing setting.

The project combines:

- explicit human preference learning,
- temporal behavioral memory inspired by mycelium-like layering,
- vector content retrieval,
- a local spike-based neurocompute simulation,
- a CL1-ready backend interface for future authorized biological-neural-computing experiments,
- and an ethics-first design frame centered on consent, dignity, transparency, and user control.

This is **not** an engagement-maximization system. It is a research prototype for asking whether recommendation policies can support adequacy, learning, cognitive balance, and gradual de-clustering without optimizing for addiction, controversy, or raw attention.

## Research question

Can explicit human preferences, contextualized by a consented behavioral memory and tested through a closed-loop neurocompute simulation, produce more adequate and less enclosing content-selection policies than classic engagement-driven recommendation systems?

The system is built around one hierarchy:

1. **Explicit human preference is the anchor.** Ratings, pairwise comparisons, saves, corrections, and direct user feedback are primary.
2. **Behavioral mycelium is context, not override.** Scroll speed, dwell time, skips, session rhythm, and cluster movement are compressed into temporal layers to contextualize preference.
3. **Vector retrieval proposes candidates.** A content field retrieves semantically and behaviorally relevant candidates.
4. **Safety and dignity filter the decision.** Manipulation, overload, and echo-lock-in risks can downgrade or route content to review.
5. **The neurocompute loop tests adaptation.** Candidate states are encoded as stimulation patterns, passed through a spike-based backend, and decoded into actions.

## Why neurocomputing / CL1-like?

A normal recommender can compute:

```text
user vector + content vector -> score
```

This project investigates a different research setup:

```text
preference state -> stimulation pattern -> neural response -> adaptive policy -> next candidate
```

The neurocompute layer is not used because it is needed for a simple ranking task. It is included because closed-loop biological-neural-computing platforms are designed around stimulation, response, adaptation, and real-time experimental control.

The project therefore treats CL1/Cortical-Cloud-like systems as a future research target for testing adaptive preference policies under closed-loop dynamics. The included `CL1ReadyBackend` is only an interface placeholder. It is not a Cortical Labs client, not a hardware emulator, and not an unofficial API implementation.

## Core concepts

### Human preference

The system learns from:

- ratings from 0 to 10,
- pairwise comparisons,
- saves and explicit positive signals,
- skips and explicit negative signals,
- user corrections and consented feedback.

Behavioral signals are never treated as direct proof of neural activity. They are only **behavioral proxies**.

### Behavioral mycelium

The mycelium memory compresses user behavior over time. Recent events have more weight, but older events remain as weak fossil traces.

```text
very recent -> high weight
recent      -> medium-high weight
rooted      -> medium weight
deep        -> low weight
fossil      -> minimal residual weight
```

This avoids a brittle model that forgets long-term patterns, while still adapting to current needs.

### Vector content field

The content field contains candidate items with embeddings and research metadata:

- predicted preference quality,
- learning value,
- novelty,
- difficulty,
- social bridge potential,
- echo-chamber distance,
- overload risk,
- manipulation risk.

### Neurocompute loop

The local simulation encodes candidate/user state into virtual stimulation channels, sends them through a simple spike-based network, and decodes an action:

```text
promote -> recommend normally
bridge  -> recommend as a gradual de-clustering bridge
hold    -> wait or ask for more preference evidence
review  -> route to human/safety review
```

## Install

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
pytest
```

## Run examples

```bash
python examples/run_synthetic_user.py
python examples/run_mycelium_memory.py
python examples/run_neuro_loop.py
```

## Repository layout

```text
human-preference-neurocompute/
  README.md
  pyproject.toml
  LICENSE
  docs/
    research_axis.md
    cl1_rationale.md
    ethics.md
    data_model.md
    algorithm.md
    mycelium_memory.md
  src/hpn/
    preferences.py
    mycelium.py
    content_field.py
    neuro_loop.py
    backends.py
    safety.py
    pipeline.py
    simulation.py
  examples/
    run_synthetic_user.py
    run_mycelium_memory.py
    run_neuro_loop.py
  tests/
```

## Ethics and scope

This project is research-only.

It does not claim to diagnose, treat, infer real neural activity, or optimize mental states. It must not be used for covert manipulation, psychological targeting, addiction optimization, or dark-pattern recommendation.

Design commitments:

- consent-first data collection,
- transparency of objectives,
- user control and override,
- no hidden engagement maximization,
- no medical or diagnostic claims,
- dignity-preserving adaptation,
- open-source auditability.

## License

MIT License.
