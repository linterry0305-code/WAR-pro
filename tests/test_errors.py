from datetime import datetime
from pathlib import Path

import pytest

from evidence.models import RawRecord
from evidence.pipeline import EvidencePipeline


def test_pipeline_rejects_multiple_assets() -> None:
    now = datetime.fromisoformat("2026-07-18T08:00:00+08:00")
    first = RawRecord("TWSE", "price", {"symbol": "2330"}, now, {"close": 1, "ma20": 1, "ma60": 1, "volume": 1, "avg_volume_20": 1})
    second = RawRecord("TWSE", "price", {"symbol": "2454"}, now, {"close": 1, "ma20": 1, "ma60": 1, "volume": 1, "avg_volume_20": 1})
    with pytest.raises(ValueError, match="one asset"):
        EvidencePipeline(Path(__file__).resolve().parents[1] / "config").run([first, second], now)
