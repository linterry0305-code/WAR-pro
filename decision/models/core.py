from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class DimensionScore:
    name: str
    score: float
    weight: float
    evidence_count: int
    explanation: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "score": round(self.score, 2),
            "weight": self.weight,
            "evidence_count": self.evidence_count,
            "explanation": self.explanation,
        }


@dataclass
class DecisionBrief:
    asset: dict[str, str]
    as_of: str
    posture: str
    confidence: float
    composite_score: float
    coverage_score: float
    dimensions: list[DimensionScore]
    supporting_evidence: list[dict[str, str]] = field(default_factory=list)
    counter_arguments: list[dict[str, str]] = field(default_factory=list)
    risk_flags: list[str] = field(default_factory=list)
    limitations: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "asset": self.asset,
            "as_of": self.as_of,
            "decision_type": "research_posture_not_investment_advice",
            "posture": self.posture,
            "confidence": round(self.confidence, 2),
            "composite_score": round(self.composite_score, 2),
            "coverage_score": round(self.coverage_score, 2),
            "dimensions": [dimension.to_dict() for dimension in self.dimensions],
            "supporting_evidence": self.supporting_evidence,
            "counter_arguments": self.counter_arguments,
            "risk_flags": self.risk_flags,
            "limitations": self.limitations,
        }
