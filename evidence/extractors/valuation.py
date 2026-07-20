from __future__ import annotations

from typing import Any

from evidence.extractors.base import make_evidence
from evidence.models import Evidence, RawRecord


def extract_valuation(record: RawRecord, rules: dict[str, Any]) -> list[Evidence]:
    if record.record_type != "valuation":
        return []
    data, policy = record.data, rules["valuation"]
    try:
        pe, pb, fcf_yield = float(data["pe_ratio"]), float(data["pb_ratio"]), float(data["fcf_yield_pct"])
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError("valuation requires pe_ratio, pb_ratio, fcf_yield_pct") from exc
    output: list[Evidence] = []
    if pe >= float(policy["pe_high_threshold"]):
        output.append(make_evidence(record, "valuation", f"本益比為 {pe:.1f}，高於設定的高估值門檻", "bearish", 72, 90, value={"pe_ratio": pe}, tags=["valuation", "pe"], conflict_group="valuation_vs_growth"))
    elif pe <= float(policy["pe_low_threshold"]):
        output.append(make_evidence(record, "valuation", f"本益比為 {pe:.1f}，低於設定的低估值門檻", "bullish", 60, 88, value={"pe_ratio": pe}, tags=["valuation", "pe"]))
    if pb >= float(policy["pb_high_threshold"]):
        output.append(make_evidence(record, "valuation", f"股價淨值比為 {pb:.1f}，高於設定的高估值門檻", "bearish", 60, 88, value={"pb_ratio": pb}, tags=["valuation", "pb"], conflict_group="valuation_vs_growth"))
    if fcf_yield >= float(policy["fcf_yield_min_pct"]):
        output.append(make_evidence(record, "valuation", f"自由現金流殖利率為 {fcf_yield:.1f}%", "bullish", 68, 92, value={"fcf_yield_pct": fcf_yield}, tags=["valuation", "fcf-yield"]))
    return output
