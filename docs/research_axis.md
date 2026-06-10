# Research axis

Human Preference Neurocompute studies a narrow question:

> How can explicit human preferences guide adaptive content selection when they are contextualized by time-compressed behavioral memory and evaluated through a closed-loop neurocompute simulation?

The project is not a general social-network ranking engine. It is a research simulator.

## What is optimized?

The core objective is **preference adequacy**:

```text
adequacy(user, content) =
    explicit_preference
  + behavioral_context_fit
  + learning_value
  + healthy_novelty
  + social_bridge_value
  - overload_risk
  - manipulation_risk
  - echo_lock_in_risk
```

The explicit human preference term remains the anchor. Behavioral signals contextualize and constrain the choice, but they should not silently override clear user preference.

## What is not optimized?

The project does not optimize:

- time spent,
- infinite scrolling,
- rage bait,
- controversy,
- impulsive engagement,
- psychological dependency,
- social isolation,
- covert persuasion.

## Why this direction?

Classic recommenders often confuse behavioral intensity with preference. A user may spend time on a stressful item without actually preferring it. Conversely, a user may rate a difficult learning item highly even if it produces lower immediate engagement.

This project separates explicit preference from behavioral context and tests whether closed-loop adaptation can help select better next steps.
