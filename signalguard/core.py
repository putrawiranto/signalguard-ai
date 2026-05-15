from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Dict, Any


@dataclass(frozen=True)
class SignalDecision:
    label: str
    decision: str
    confidence: float
    size_fraction: float
    reason: str

    def to_dict(self) -> Dict[str, Any]:
        data = asdict(self)
        data["confidence"] = round(data["confidence"], 4)
        data["size_fraction"] = round(data["size_fraction"], 4)
        return data


def _clamp_score(value: float) -> float:
    if not isinstance(value, (int, float)):
        raise TypeError("signal scores must be numeric")
    if value < 0 or value > 1:
        raise ValueError("signal scores must be between 0 and 1")
    return float(value)


def _has_conflict(trend: float, confirmation: float, risk: float) -> bool:
    spread = max(trend, confirmation, risk) - min(trend, confirmation, risk)
    return spread >= 0.35


def _position_size(confidence: float) -> float:
    if confidence >= 0.93:
        return 0.50
    if confidence >= 0.85:
        return 0.35
    if confidence >= 0.70:
        return 0.10
    return 0.0


def evaluate_signal(
    trend: float,
    confirmation: float,
    risk: float,
    label: str = "unnamed signal",
) -> SignalDecision:
    """Evaluate whether an autonomous system should act.

    The model is intentionally conservative: final confidence is the weakest
    core signal, not the average. This prevents one strong metric from hiding
    a weak risk or confirmation score.
    """
    trend = _clamp_score(trend)
    confirmation = _clamp_score(confirmation)
    risk = _clamp_score(risk)
    confidence = min(trend, confirmation, risk)

    if _has_conflict(trend, confirmation, risk):
        return SignalDecision(label, "SKIP", confidence, 0.0, "Core signals conflict too strongly; action blocked.")

    if risk < 0.70:
        return SignalDecision(label, "SKIP", confidence, 0.0, "Risk score is below safety threshold.")

    if confidence < 0.70:
        return SignalDecision(label, "SKIP", confidence, 0.0, "Final confidence is below minimum threshold.")

    if confidence < 0.85:
        return SignalDecision(label, "WAIT", confidence, _position_size(confidence), "Signal is acceptable but not strong enough for autonomous action.")

    return SignalDecision(label, "ACT", confidence, _position_size(confidence), "All core signals passed threshold; action allowed with capped size.")
