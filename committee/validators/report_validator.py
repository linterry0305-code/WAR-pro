from __future__ import annotations


def validate_committee_report(payload: dict) -> None:
    required = {"asset", "as_of", "report_type", "initial_posture", "members", "consensus", "disagreements", "evidence_requirements", "disclaimer"}
    missing = required.difference(payload)
    if missing:
        raise ValueError(f"Committee report is missing fields: {sorted(missing)}")
    if len(payload["members"]) != 5:
        raise ValueError("Committee report must contain exactly five framework reviews")
