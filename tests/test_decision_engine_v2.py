from datetime import datetime
from pathlib import Path

from decision import DecisionEngine
from evidence.adapters import JsonFileAdapter
from evidence.pipeline import EvidencePipeline


ROOT = Path(__file__).resolve().parents[1]


def test_v2_includes_all_seven_explainable_dimensions() -> None:
    as_of = datetime.fromisoformat("2026-07-18T08:00:00+08:00")
    records = JsonFileAdapter().load(ROOT / "examples" / "2330_v2_input.json")
    evidence_set = EvidencePipeline(ROOT / "config").run(records, as_of).to_dict()
    result = DecisionEngine(ROOT / "config" / "decision_weights.yaml").evaluate(evidence_set).to_dict()

    dimensions = {item["name"]: item for item in result["dimensions"]}
    assert set(dimensions) == {
        "fundamental_score", "momentum_score", "capital_flow_score", "valuation_score",
        "macro_score", "sentiment_score", "risk_score",
    }
    assert dimensions["valuation_score"]["score"] < 50
    assert dimensions["macro_score"]["score"] > 50
    assert dimensions["sentiment_score"]["score"] < 50
    assert dimensions["risk_score"]["score"] < 50


def test_v2_risk_and_overheating_reduce_composite_score() -> None:
    as_of = datetime.fromisoformat("2026-07-18T08:00:00+08:00")
    pipeline = EvidencePipeline(ROOT / "config")
    engine = DecisionEngine(ROOT / "config" / "decision_weights.yaml")
    v1 = engine.evaluate(pipeline.run(JsonFileAdapter().load(ROOT / "examples" / "2330_v1_input.json"), as_of).to_dict()).to_dict()
    v2 = engine.evaluate(pipeline.run(JsonFileAdapter().load(ROOT / "examples" / "2330_v2_input.json"), as_of).to_dict()).to_dict()

    assert v2["composite_score"] < v1["composite_score"]
    assert "存在偏空證據" in v2["risk_flags"][0]
