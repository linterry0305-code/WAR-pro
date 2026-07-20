from __future__ import annotations

from typing import Any

from evidence.extractors.base import make_evidence
from evidence.models import Evidence, RawRecord


def extract_sentiment(record: RawRecord, rules: dict[str, Any]) -> list[Evidence]:
    if record.record_type != "sentiment":
        return []
    data, policy = record.data, rules["sentiment"]
    try:
        sentiment, crowded = float(data["sentiment_score"]), float(data["crowded_position_pct"])
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError("sentiment requires sentiment_score and crowded_position_pct") from exc
    output: list[Evidence] = []
    if sentiment >= float(policy["euphoria_score"]):
        output.append(make_evidence(record, "sentiment", f"市場情緒分數為 {sentiment:.0f}，達到過熱門檻", "bearish", 62, 70, value={"sentiment_score": sentiment}, tags=["sentiment", "euphoria"], conflict_group="sentiment_vs_momentum"))
    elif sentiment <= float(policy["fear_score"]):
        output.append(make_evidence(record, "sentiment", f"市場情緒分數為 {sentiment:.0f}，達到恐慌門檻", "bullish", 55, 70, value={"sentiment_score": sentiment}, tags=["sentiment", "fear"], conflict_group="sentiment_vs_momentum"))
    if crowded >= float(policy["crowded_position_pct"]):
        output.append(make_evidence(record, "sentiment", f"擁擠度為 {crowded:.0f}%，高於設定門檻", "bearish", 68, 78, value={"crowded_position_pct": crowded}, tags=["sentiment", "crowding"], conflict_group="sentiment_vs_momentum"))
    return output
