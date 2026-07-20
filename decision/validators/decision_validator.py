from __future__ import annotations


def validate_decision_brief(payload: dict) -> None:
    required = {"asset", "as_of", "decision_type", "posture", "confidence", "composite_score", "coverage_score", "dimensions", "supporting_evidence", "counter_arguments", "risk_flags", "limitations"}
    missing = required.difference(payload)
    if missing:
        raise ValueError(f"Decision brief is missing fields: {sorted(missing)}")
    if payload["posture"] not in {"favorable_for_further_research", "neutral_watch", "cautious_wait"}:
        raise ValueError("Unsupported decision posture")
    for field in ("confidence", "composite_score", "coverage_score"):
        if not 0 <= float(payload[field]) <= 100:
            raise ValueError(f"{field} must be between 0 and 100")
