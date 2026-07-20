from __future__ import annotations

from evidence.extractors.base import make_evidence
from evidence.models import Evidence, RawRecord


def extract_institutional(record: RawRecord) -> list[Evidence]:
    if record.record_type != "institutional":
        return []
    data = record.data
    try:
        foreign_days, foreign_net = int(data["foreign_net_buy_days"]), float(data["foreign_net_buy"])
        trust_net, dealer_net = float(data["investment_trust_net_buy"]), float(data["dealer_net_buy"])
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError("institutional record has missing required values") from exc
    net_total = foreign_net + trust_net + dealer_net
    direction = "bullish" if net_total > 0 else "bearish" if net_total < 0 else "neutral"
    fact = f"三大法人合計{'買超' if net_total > 0 else '賣超' if net_total < 0 else '持平'} {abs(net_total):,.0f} 張"
    evidence = [make_evidence(record, "institutional_flow", fact, direction, min(90, 50 + abs(net_total) / 1000), 95, value={"net_total": net_total}, tags=["institutional"])]
    if foreign_days >= 3:
        evidence.append(make_evidence(record, "institutional_flow", f"外資連續 {foreign_days} 個交易日買超", "bullish", min(90, 50 + foreign_days * 5), 94, value={"days": foreign_days, "net_buy": foreign_net}, tags=["foreign-investor", "capital-flow"]))
    elif foreign_days <= -3:
        evidence.append(make_evidence(record, "institutional_flow", f"外資連續 {abs(foreign_days)} 個交易日賣超", "bearish", min(90, 50 + abs(foreign_days) * 5), 94, value={"days": abs(foreign_days), "net_sell": foreign_net}, tags=["foreign-investor", "capital-flow"]))
    return evidence
