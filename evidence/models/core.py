from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Literal

Direction = Literal["bullish", "bearish", "neutral"]


@dataclass(frozen=True)
class RawRecord:
    source: str
    record_type: str
    asset: dict[str, str]
    observed_at: datetime
    data: dict[str, Any]
    record_id: str | None = None


@dataclass
class Evidence:
    evidence_id: str
    asset: dict[str, str]
    domain: str
    fact: str
    direction: Direction
    strength: float
    confidence: float
    source: dict[str, Any]
    observed_at: datetime
    value: dict[str, Any] = field(default_factory=dict)
    tags: list[str] = field(default_factory=list)
    quality: dict[str, float] = field(default_factory=dict)
    validity: dict[str, Any] = field(default_factory=dict)
    raw_reference: dict[str, str | None] = field(default_factory=dict)
    conflict_group: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "evidence_id": self.evidence_id, "asset": self.asset, "domain": self.domain,
            "fact": self.fact, "value": self.value, "direction": self.direction,
            "strength": round(self.strength, 2), "confidence": round(self.confidence, 2),
            "source": self.source, "observed_at": self.observed_at.isoformat(),
            "quality": self.quality, "validity": self.validity, "tags": self.tags,
            "raw_reference": self.raw_reference, "conflict_group": self.conflict_group,
        }


@dataclass
class EvidenceSet:
    asset: dict[str, str]
    as_of: datetime
    evidence: list[Evidence]
    conflicts: list[dict[str, Any]] = field(default_factory=list)
    data_gaps: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        counts = {key: 0 for key in ("bullish", "bearish", "neutral")}
        domains: dict[str, list[dict[str, Any]]] = {}
        for item in self.evidence:
            counts[item.direction] += 1
            domains.setdefault(item.domain, []).append(item.to_dict())
        quality = sum(x.quality.get("overall_score", 0) for x in self.evidence) / len(self.evidence) if self.evidence else 0
        expected = {"technical", "institutional_flow", "fundamental"}
        coverage = round(100 * len(expected.intersection(domains)) / len(expected), 2)
        return {
            "asset": self.asset, "as_of": self.as_of.isoformat(),
            "summary": {**{f"{key}_count": value for key, value in counts.items()},
                        "average_quality": round(quality, 2), "coverage_score": coverage,
                        "confidence_cap": 100 if coverage >= 67 else 55},
            "domains": domains, "conflicts": self.conflicts, "data_gaps": self.data_gaps,
        }
