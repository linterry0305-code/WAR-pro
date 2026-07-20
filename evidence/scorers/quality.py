from __future__ import annotations

from datetime import datetime, timedelta

from evidence.models import Evidence


def apply_quality_and_decay(evidence: Evidence, source_scores: dict[str, int], lifetimes: dict[str, int], as_of: datetime) -> Evidence:
    age_hours = max(0, (as_of - evidence.observed_at).total_seconds() / 3600)
    lifetime_hours = lifetimes.get(evidence.domain, 24 * 7)
    freshness = max(0.0, 100 * (1 - age_hours / lifetime_hours))
    source_score = float(source_scores.get(evidence.source["name"].upper(), source_scores.get("DEFAULT", 60)))
    completeness, consistency = 100.0, 100.0
    overall = source_score * .40 + freshness * .25 + completeness * .20 + consistency * .15
    evidence.quality = {"source_score": round(source_score, 2), "freshness_score": round(freshness, 2), "completeness_score": completeness, "consistency_score": consistency, "overall_score": round(overall, 2)}
    effective = evidence.strength * (freshness / 100)
    evidence.validity = {"valid_from": evidence.observed_at.isoformat(), "expires_at": (evidence.observed_at + timedelta(hours=lifetime_hours)).isoformat(), "decay_model": "linear", "effective_strength": round(effective, 2)}
    return evidence
