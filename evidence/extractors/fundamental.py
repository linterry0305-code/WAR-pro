from __future__ import annotations

from evidence.extractors.base import make_evidence
from evidence.models import Evidence, RawRecord


def extract_fundamental(record: RawRecord) -> list[Evidence]:
    if record.record_type not in {"monthly_revenue", "quarterly_financial"}:
        return []
    data = record.data
    output: list[Evidence] = []
    if record.record_type == "monthly_revenue":
        try:
            yoy = float(data["revenue_yoy_pct"])
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError("monthly_revenue requires revenue_yoy_pct") from exc
        direction = "bullish" if yoy > 0 else "bearish" if yoy < 0 else "neutral"
        output.append(make_evidence(record, "fundamental", f"月營收年增 {yoy:.1f}%", direction, min(90, 50 + abs(yoy) / 2), 96, value={"revenue_yoy_pct": yoy}, tags=["revenue", "monthly"]))
    else:
        try:
            eps_yoy, gross_margin = float(data["eps_yoy_pct"]), float(data["gross_margin_pct"])
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError("quarterly_financial requires eps_yoy_pct and gross_margin_pct") from exc
        direction = "bullish" if eps_yoy > 0 else "bearish" if eps_yoy < 0 else "neutral"
        output.append(make_evidence(record, "fundamental", f"單季 EPS 年增 {eps_yoy:.1f}%", direction, min(95, 55 + abs(eps_yoy) / 2), 98, value={"eps_yoy_pct": eps_yoy}, tags=["earnings", "quarterly"]))
        margin_direction = "bullish" if gross_margin >= 40 else "neutral"
        output.append(make_evidence(record, "fundamental", f"單季毛利率為 {gross_margin:.1f}%", margin_direction, 55 if gross_margin >= 40 else 30, 98, value={"gross_margin_pct": gross_margin}, tags=["margin", "quarterly"]))
    return output
