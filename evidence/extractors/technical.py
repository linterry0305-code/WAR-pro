from __future__ import annotations

from evidence.extractors.base import make_evidence
from evidence.models import Evidence, RawRecord


def extract_technical(record: RawRecord) -> list[Evidence]:
    if record.record_type != "price":
        return []
    data = record.data
    try:
        close, ma20, ma60, volume, avg_volume = (float(data[key]) for key in ("close", "ma20", "ma60", "volume", "avg_volume_20"))
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError("price record requires close, ma20, ma60, volume, avg_volume_20") from exc
    output: list[Evidence] = []
    if close > ma20 > ma60:
        output.append(make_evidence(record, "technical", "收盤價位於 20 日與 60 日均線之上，且短均線高於長均線", "bullish", 72, 92, value={"close": close, "ma20": ma20, "ma60": ma60}, tags=["trend", "moving-average"]))
    elif close < ma20 < ma60:
        output.append(make_evidence(record, "technical", "收盤價位於 20 日與 60 日均線之下，且短均線低於長均線", "bearish", 72, 92, value={"close": close, "ma20": ma20, "ma60": ma60}, tags=["trend", "moving-average"]))
    if avg_volume > 0 and volume / avg_volume >= 1.5:
        direction = "bullish" if close >= ma20 else "bearish"
        output.append(make_evidence(record, "technical", f"成交量為 20 日均量的 {volume / avg_volume:.2f} 倍", direction, min(85, 50 + 15 * volume / avg_volume), 88, value={"volume": volume, "avg_volume_20": avg_volume}, tags=["volume"]))
    return output
