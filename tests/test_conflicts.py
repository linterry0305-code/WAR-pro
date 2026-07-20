from datetime import datetime

from evidence.extractors.base import make_evidence
from evidence.models import RawRecord
from evidence.resolvers import resolve_conflicts


def test_resolver_preserves_interpretive_conflict() -> None:
    record = RawRecord("TWSE", "price", {"market": "TW", "asset_type": "stock", "symbol": "2330"}, datetime.fromisoformat("2026-07-17T13:30:00+08:00"), {})
    bullish = make_evidence(record, "technical", "趨勢偏多", "bullish", 70, 90)
    bearish = make_evidence(record, "technical", "動能偏弱", "bearish", 60, 90)
    conflicts = resolve_conflicts([bullish, bearish])
    assert conflicts[0]["domain"] == "technical"
    assert conflicts[0]["directions"] == ["bearish", "bullish"]
