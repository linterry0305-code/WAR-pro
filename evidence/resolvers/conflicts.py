from __future__ import annotations

from evidence.models import Evidence


def resolve_conflicts(evidence: list[Evidence]) -> list[dict[str, object]]:
    """Keep interpretive disagreement visible; do not discard valid evidence."""
    by_domain: dict[str, set[str]] = {}
    for item in evidence:
        by_domain.setdefault(item.domain, set()).add(item.direction)
    return [{"type": "interpretation", "domain": domain, "directions": sorted(directions), "message": "同一分析維度存在有效但方向不同的證據。"}
            for domain, directions in by_domain.items() if "bullish" in directions and "bearish" in directions]
