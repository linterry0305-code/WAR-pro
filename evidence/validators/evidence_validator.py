from __future__ import annotations


def validate_evidence_set(payload: dict) -> None:
    required = {"asset", "as_of", "summary", "domains", "conflicts", "data_gaps"}
    missing = required.difference(payload)
    if missing:
        raise ValueError(f"Evidence set is missing fields: {sorted(missing)}")
    for domain_items in payload["domains"].values():
        for item in domain_items:
            for key in ("evidence_id", "fact", "direction", "strength", "confidence", "source", "observed_at", "quality"):
                if key not in item:
                    raise ValueError(f"Evidence item is missing '{key}'")
            if item["direction"] not in {"bullish", "bearish", "neutral"}:
                raise ValueError("Evidence direction must be bullish, bearish, or neutral")
