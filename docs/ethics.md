# Ethics and human dignity

This repository is research-only and must be used with explicit consent, transparency, and user control.

## Core commitments

1. **Consent-first**: behavioral traces should only be used with clear consent.
2. **Preference-first**: explicit human preference remains the anchor.
3. **No covert manipulation**: the system must not be used for hidden persuasion or psychological targeting.
4. **No medical claims**: the system does not diagnose, treat, or measure neural activity.
5. **User agency**: users should be able to understand and override recommendation objectives.
6. **Transparency**: model objectives and major parameters should be understandable.
7. **Data minimization**: collect the minimum needed for research.
8. **Auditability**: logs should allow researchers to inspect why actions were selected.

## Behavioral proxies

Signals like scroll speed, dwell time, skip behavior, rating rhythm, and cluster movement can provide context, but they are not biomarkers in a clinical sense. They should be described as behavioral proxies.

## Human preference does not mean paternalism

The project must not claim to know what is good for a person against their will. It can test candidate policies that support learning, diversity, and cognitive balance, but these policies must remain transparent and user-controllable.

## Safety routing

When overload, manipulation, or integrity risk is high, the system should prefer conservative actions such as `hold` or `review`.
