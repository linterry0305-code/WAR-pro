from __future__ import annotations

from typing import Any

from evidence.extractors.base import make_evidence
from evidence.models import Evidence, RawRecord


def extract_risk(record: RawRecord, rules: dict[str, Any]) -> list[Evidence]:
    if record.record_type != "risk":
        return []
    data, policy = record.data, rules["risk"]
    try:
        debt_to_equity = float(data["debt_to_equity"])
        top_customer = float(data["top_customer_revenue_pct"])
        current_ratio = float(data["current_ratio"])
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError("risk requires debt_to_equity, top_customer_revenue_pct, current_ratio") from exc
    output: list[Evidence] = []
    if debt_to_equity >= float(policy["debt_to_equity_max"]):
        output.append(make_evidence(record, "risk", f"負債權益比為 {debt_to_equity:.2f}，高於設定門檻", "bearish", 75, 95, value={"debt_to_equity": debt_to_equity}, tags=["risk", "leverage"]))
    if top_customer >= float(policy["top_customer_revenue_max_pct"]):
        output.append(make_evidence(record, "risk", f"最大客戶營收占比為 {top_customer:.1f}%，存在集中度風險", "bearish", 70, 92, value={"top_customer_revenue_pct": top_customer}, tags=["risk", "concentration"]))
    if current_ratio <= float(policy["current_ratio_min"]):
        output.append(make_evidence(record, "risk", f"流動比率為 {current_ratio:.2f}，低於設定門檻", "bearish", 65, 92, value={"current_ratio": current_ratio}, tags=["risk", "liquidity"]))
    return output
