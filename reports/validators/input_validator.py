from __future__ import annotations


def validate_report_inputs(evidence_set: dict, decision_brief: dict, committee_report: dict) -> None:
    assets = [payload.get("asset") for payload in (evidence_set, decision_brief, committee_report)]
    if not all(assets) or len({str(asset) for asset in assets}) != 1:
        raise ValueError("All report inputs must describe the same asset")
    required = {
        "evidence": {"summary", "domains", "conflicts", "data_gaps"},
        "decision": {"posture", "confidence", "composite_score", "dimensions", "supporting_evidence", "counter_arguments", "risk_flags", "limitations"},
        "committee": {"members", "consensus", "disagreements", "evidence_requirements", "disclaimer"},
    }
    for name, payload in (("evidence", evidence_set), ("decision", decision_brief), ("committee", committee_report)):
        missing = required[name].difference(payload)
        if missing:
            raise ValueError(f"{name} input is missing fields: {sorted(missing)}")
