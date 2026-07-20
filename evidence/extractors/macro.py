from __future__ import annotations

from typing import Any

from evidence.extractors.base import make_evidence
from evidence.models import Evidence, RawRecord


def extract_macro(record: RawRecord, rules: dict[str, Any]) -> list[Evidence]:
    if record.record_type != "macro":
        return []
    data, policy = record.data, rules["macro"]
    try:
        rate_change, cpi, pmi = float(data["policy_rate_change_bps"]), float(data["cpi_yoy_pct"]), float(data["pmi"])
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError("macro requires policy_rate_change_bps, cpi_yoy_pct, pmi") from exc
    output: list[Evidence] = []
    if rate_change <= float(policy["rate_cut_bps"]):
        output.append(make_evidence(record, "macro", f"政策利率變動 {rate_change:.0f} bps，屬於寬鬆訊號", "bullish", 55, 85, value={"policy_rate_change_bps": rate_change}, tags=["rates", "macro"]))
    elif rate_change >= float(policy["rate_hike_bps"]):
        output.append(make_evidence(record, "macro", f"政策利率變動 +{rate_change:.0f} bps，屬於緊縮訊號", "bearish", 55, 85, value={"policy_rate_change_bps": rate_change}, tags=["rates", "macro"]))
    direction = "bullish" if pmi >= float(policy["pmi_expansion_threshold"]) else "bearish"
    output.append(make_evidence(record, "macro", f"PMI 為 {pmi:.1f}，{'高於' if direction == 'bullish' else '低於'}榮枯線", direction, 58, 90, value={"pmi": pmi, "cpi_yoy_pct": cpi}, tags=["pmi", "macro"]))
    return output
