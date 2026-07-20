from __future__ import annotations

from typing import Any

from committee.models import CommitteeReport
from committee.reviewers import review_all
from committee.validators import validate_committee_report


class WuzhiReviewCommittee:
    """Review a decision brief using five public investment frameworks."""

    def review(self, decision_brief: dict[str, Any], evidence_set: dict[str, Any]) -> CommitteeReport:
        self._validate_inputs(decision_brief, evidence_set)
        members = review_all(decision_brief, evidence_set)
        abstentions = [member.member for member in members if member.stance == "abstain_insufficient_evidence"]
        cautions = [member.member for member in members if member.stance == "caution"]
        requirements = sorted({question for member in members for question in member.unanswered_questions})
        consensus = ["初步判讀可作為研究線索，但不能替代基本面、估值、總經與尾部風險的完整檢查。"]
        if abstentions:
            consensus.append(f"{len(abstentions)} 位框架因必要證據不足而保留判斷。")
        if cautions:
            consensus.append("尾部風險與資料缺口需要在任何正面結論之前被處理。")
        disagreements = ["目前不是觀點衝突，而是不同框架所需證據尚未齊備；系統不得把沉默誤判為同意。"]
        report = CommitteeReport(decision_brief["asset"], decision_brief["as_of"], decision_brief["posture"], members, consensus, disagreements, requirements)
        validate_committee_report(report.to_dict())
        return report

    @staticmethod
    def _validate_inputs(decision_brief: dict[str, Any], evidence_set: dict[str, Any]) -> None:
        if decision_brief.get("asset") != evidence_set.get("asset"):
            raise ValueError("Decision Brief and Evidence Set must refer to the same asset")
        if not decision_brief.get("dimensions") or "domains" not in evidence_set:
            raise ValueError("Decision Brief or Evidence Set is incomplete")
