from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from decision.models import DecisionBrief, DimensionScore
from decision.scorers import score_dimension
from decision.validators import validate_decision_brief


class DecisionEngine:
    """Transform an Evidence Set into an explainable research posture.

    This engine intentionally has no trading action output. It is the input to a
    later WUZHI review, not a replacement for that review.
    """

    def __init__(self, config_path: Path):
        try:
            self.config = json.loads(config_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise ValueError(f"Cannot load decision config: {config_path}") from exc

    def evaluate(self, evidence_set: dict[str, Any]) -> DecisionBrief:
        self._validate_input(evidence_set)
        domain_map = evidence_set["domains"]
        dimensions: list[DimensionScore] = []
        weighted_score = 0.0
        active_weight = 0.0
        for dimension, specification in self.config["dimensions"].items():
            items = [item for domain in specification["domains"] for item in domain_map.get(domain, [])]
            score, explanation = score_dimension(items)
            weight = float(specification["weight"])
            dimensions.append(DimensionScore(dimension, score, weight, len(items), explanation))
            weighted_score += score * weight
            active_weight += weight
        composite = weighted_score / active_weight if active_weight else 50.0
        coverage = float(evidence_set["summary"]["coverage_score"])
        avg_quality = float(evidence_set["summary"]["average_quality"])
        conflict_penalty = min(20.0, len(evidence_set["conflicts"]) * float(self.config["risk"]["conflict_penalty"]))
        confidence = min(float(evidence_set["summary"]["confidence_cap"]), max(0.0, coverage * 0.55 + avg_quality * 0.45 - conflict_penalty))
        posture = self._posture(composite, confidence)
        all_items = [item for items in domain_map.values() for item in items]
        supporting = self._select(all_items, "bullish")
        opposing = self._select(all_items, "bearish")
        risks = self._risk_flags(evidence_set, opposing)
        limitations = list(evidence_set["data_gaps"])
        limitations.append("此輸出是 Evidence Set 的規則式初步判讀，尚未經五智審查。")
        brief = DecisionBrief(evidence_set["asset"], evidence_set["as_of"], posture, confidence, composite, coverage, dimensions, supporting, opposing, risks, limitations)
        validate_decision_brief(brief.to_dict())
        return brief

    @staticmethod
    def _validate_input(evidence_set: dict[str, Any]) -> None:
        required = {"asset", "as_of", "summary", "domains", "conflicts", "data_gaps"}
        missing = required.difference(evidence_set)
        if missing:
            raise ValueError(f"Evidence Set missing required fields: {sorted(missing)}")

    @staticmethod
    def _posture(composite: float, confidence: float) -> str:
        if confidence < 55:
            return "neutral_watch"
        if composite >= 60:
            return "favorable_for_further_research"
        if composite <= 40:
            return "cautious_wait"
        return "neutral_watch"

    @staticmethod
    def _select(items: list[dict[str, Any]], direction: str) -> list[dict[str, str]]:
        selected = [item for item in items if item["direction"] == direction]
        selected.sort(key=lambda item: item["quality"]["overall_score"] * item["strength"], reverse=True)
        return [{"fact": item["fact"], "domain": item["domain"], "evidence_id": item["evidence_id"]} for item in selected[:3]]

    @staticmethod
    def _risk_flags(evidence_set: dict[str, Any], counter_arguments: list[dict[str, str]]) -> list[str]:
        flags = ["存在偏空證據，需保留反方情境。"] if counter_arguments else []
        if evidence_set["conflicts"]:
            flags.append("證據存在方向衝突，信心已下調。")
        if evidence_set["data_gaps"]:
            flags.append("必要資料不完整，結果僅適合作為待驗證研究線索。")
        return flags
