from datetime import datetime
from pathlib import Path

from decision import DecisionEngine
from evidence.adapters import JsonFileAdapter
from evidence.pipeline import EvidencePipeline


ROOT = Path(__file__).resolve().parents[1]


def test_decision_engine_returns_explainable_research_posture() -> None:
    as_of = datetime.fromisoformat("2026-07-18T08:00:00+08:00")
    records = JsonFileAdapter().load(ROOT / "examples" / "2330_v1_input.json")
    evidence_set = EvidencePipeline(ROOT / "config").run(records, as_of).to_dict()
    result = DecisionEngine(ROOT / "config" / "decision_weights.yaml").evaluate(evidence_set).to_dict()

    assert result["posture"] == "favorable_for_further_research"
    assert result["decision_type"] == "research_posture_not_investment_advice"
    assert len(result["dimensions"]) == 7
    assert result["supporting_evidence"]
    assert "五智審查" in result["limitations"][-1]


def test_low_coverage_cannot_become_favorable_posture() -> None:
    evidence_set = {"asset": {"symbol": "2330"}, "as_of": "2026-07-18T08:00:00+08:00", "summary": {"coverage_score": 33, "average_quality": 100, "confidence_cap": 55}, "domains": {"technical": []}, "conflicts": [], "data_gaps": ["蝻箏? fundamental 霅?"]}
    result = DecisionEngine(ROOT / "config" / "decision_weights.yaml").evaluate(evidence_set).to_dict()
    assert result["posture"] == "neutral_watch"
    assert result["confidence"] <= 55
