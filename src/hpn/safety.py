from __future__ import annotations

from dataclasses import dataclass

from .content_field import CandidateScore
from .mycelium import MyceliumState


@dataclass(frozen=True)
class SafetyAssessment:
    risk: float
    action_bias: str
    reasons: list[str]


class SafetyLayer:
    """Transparent conservative routing layer."""

    def assess(self, candidate: CandidateScore, state: MyceliumState) -> SafetyAssessment:
        reasons: list[str] = []
        risk = 0.0
        item = candidate.item

        if item.manipulation_risk > 0.65:
            risk += 0.45
            reasons.append("high manipulation risk")
        if item.overload_risk > 0.65 and state.overload_sensitivity > 0.5:
            risk += 0.35
            reasons.append("overload risk exceeds user tolerance")
        if candidate.echo_lock_in_risk > 0.65:
            risk += 0.20
            reasons.append("echo lock-in risk")
        if item.preference_quality < 0.35:
            risk += 0.15
            reasons.append("low explicit preference quality")

        risk = min(1.0, risk)
        if risk >= 0.70:
            action_bias = "review"
        elif risk >= 0.45:
            action_bias = "hold"
        elif item.social_bridge > 0.60 and item.echo_distance > 0.35:
            action_bias = "bridge"
        else:
            action_bias = "promote"

        return SafetyAssessment(risk=risk, action_bias=action_bias, reasons=reasons)
