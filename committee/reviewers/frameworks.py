from __future__ import annotations

from typing import Any

from committee.models import MemberReview


def _evidence_ids(items: list[dict[str, Any]]) -> list[str]:
    return [item["evidence_id"] for item in items]


def _items(evidence_set: dict[str, Any], *domains: str) -> list[dict[str, Any]]:
    return [item for domain in domains for item in evidence_set["domains"].get(domain, [])]


def _score(brief: dict[str, Any], name: str) -> float:
    return float(next(item["score"] for item in brief["dimensions"] if item["name"] == name))


def review_buffett(brief: dict[str, Any], evidence_set: dict[str, Any]) -> MemberReview:
    fundamentals = _items(evidence_set, "fundamental")
    unanswered = ["缺少護城河、自由現金流、資本報酬率與管理層品質的可驗證資料。"]
    if _score(brief, "fundamental_score") < 45:
        stance = "concern"
        rationale = ["基本面訊號偏弱，尚不足以支撐長期生意品質的正面推論。"]
    else:
        stance = "abstain_insufficient_evidence"
        rationale = ["營收／獲利證據偏正面，但短期財務表現不能替代護城河與長期現金流判斷。"]
    return MemberReview("Warren Buffett", "business_quality_and_circle_of_competence", stance, rationale, _evidence_ids(fundamentals), unanswered)


def review_graham(brief: dict[str, Any], evidence_set: dict[str, Any]) -> MemberReview:
    valuation = _items(evidence_set, "valuation")
    if not valuation:
        return MemberReview("Benjamin Graham", "margin_of_safety_and_valuation_discipline", "abstain_insufficient_evidence", ["沒有估值或內在價值區間，不能判斷安全邊際。"], [], ["需要本益比、本淨比、自由現金流或可驗證的內在價值區間。"])
    return MemberReview("Benjamin Graham", "margin_of_safety_and_valuation_discipline", "review_required", ["已有估值證據，仍應確認估值假設與保守情境。"], _evidence_ids(valuation), ["需要估值假設的來源與有效日期。"])


def review_dalio(brief: dict[str, Any], evidence_set: dict[str, Any]) -> MemberReview:
    macro = _items(evidence_set, "macro")
    if not macro:
        return MemberReview("Ray Dalio", "macro_cycle_and_systems_thinking", "abstain_insufficient_evidence", ["目前資料沒有利率、通膨、匯率或景氣循環證據，無法判讀外部機器是順風或逆風。"], [], ["需要與標的相關的利率、匯率、產業需求及景氣循環資料。"])
    return MemberReview("Ray Dalio", "macro_cycle_and_systems_thinking", "review_required", ["已有總經證據，但仍需比較歷史週期位置與傳導機制。"], _evidence_ids(macro), ["需要說明總經變數如何傳導至公司營收與估值。"])


def review_marks(brief: dict[str, Any], evidence_set: dict[str, Any]) -> MemberReview:
    market = _items(evidence_set, "valuation", "sentiment")
    if not market:
        return MemberReview("Howard Marks", "cycle_positioning_and_second_level_thinking", "abstain_insufficient_evidence", ["沒有估值分位、情緒或擁擠交易資料，不能判斷市場是否已把樂觀情境定價。"], [], ["需要估值歷史分位、市場情緒、持倉集中度或風險偏好資料。"])
    return MemberReview("Howard Marks", "cycle_positioning_and_second_level_thinking", "review_required", ["已有市場定位資料，但需要區分好公司與已被充分定價的好股票。"], _evidence_ids(market), ["需要確認市場共識與反向情境。"])


def review_taleb(brief: dict[str, Any], evidence_set: dict[str, Any]) -> MemberReview:
    flags = brief["risk_flags"]
    questions = ["需要槓桿、客戶／供應商集中度、流動性及最大可承受損失資料。"]
    if flags or evidence_set["data_gaps"]:
        return MemberReview("Nassim Taleb", "tail_risk_and_antifragility", "caution", ["資料缺口與未觀測到的尾部風險不能被正面證據抵銷。", *flags], [], questions)
    return MemberReview("Nassim Taleb", "tail_risk_and_antifragility", "caution", ["即使目前資料完整，歷史證據也不足以排除肥尾事件。"], [], questions)


def review_all(brief: dict[str, Any], evidence_set: dict[str, Any]) -> list[MemberReview]:
    return [review_buffett(brief, evidence_set), review_graham(brief, evidence_set), review_dalio(brief, evidence_set), review_marks(brief, evidence_set), review_taleb(brief, evidence_set)]
