from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class MemberReview:
    member: str
    framework: str
    stance: str
    rationale: list[str]
    evidence_ids: list[str]
    unanswered_questions: list[str]

    def to_dict(self) -> dict[str, Any]:
        return {
            "member": self.member,
            "framework": self.framework,
            "stance": self.stance,
            "rationale": self.rationale,
            "evidence_ids": self.evidence_ids,
            "unanswered_questions": self.unanswered_questions,
        }


@dataclass
class CommitteeReport:
    asset: dict[str, str]
    as_of: str
    initial_posture: str
    members: list[MemberReview]
    consensus: list[str] = field(default_factory=list)
    disagreements: list[str] = field(default_factory=list)
    evidence_requirements: list[str] = field(default_factory=list)
    disclaimer: str = "此報告是公開投資框架的結構化推演，不是五位人物的真實發言，也不構成投資建議。"

    def to_dict(self) -> dict[str, Any]:
        return {
            "asset": self.asset,
            "as_of": self.as_of,
            "report_type": "wuzhi_framework_review_not_investment_advice",
            "initial_posture": self.initial_posture,
            "members": [member.to_dict() for member in self.members],
            "consensus": self.consensus,
            "disagreements": self.disagreements,
            "evidence_requirements": self.evidence_requirements,
            "disclaimer": self.disclaimer,
        }
