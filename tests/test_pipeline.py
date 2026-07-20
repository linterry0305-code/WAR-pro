from datetime import datetime
from pathlib import Path

from evidence.adapters import JsonFileAdapter
from evidence.pipeline import EvidencePipeline
from evidence.validators import validate_evidence_set


ROOT = Path(__file__).resolve().parents[1]
AS_OF = datetime.fromisoformat("2026-07-18T08:00:00+08:00")


def test_pipeline_builds_valid_evidence_set() -> None:
    records = JsonFileAdapter().load(ROOT / "examples" / "2330_v1_input.json")
    payload = EvidencePipeline(ROOT / "config").run(records, AS_OF).to_dict()

    validate_evidence_set(payload)
    assert payload["asset"]["symbol"] == "2330"
    assert payload["summary"]["coverage_score"] == 100
    assert payload["summary"]["bullish_count"] >= 5
    assert set(payload["domains"]) == {"technical", "institutional_flow", "fundamental"}


def test_expired_evidence_has_lower_effective_strength() -> None:
    records = JsonFileAdapter().load(ROOT / "examples" / "2330_v1_input.json")
    result = EvidencePipeline(ROOT / "config").run(records, AS_OF)
    quarterly = next(item for item in result.evidence if item.value.get("eps_yoy_pct") == 35.2)
    assert quarterly.validity["effective_strength"] < quarterly.strength
    assert quarterly.quality["freshness_score"] < 100
