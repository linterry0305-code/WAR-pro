from datetime import datetime
from pathlib import Path

from committee import WuzhiReviewCommittee
from decision import DecisionEngine
from evidence.adapters import JsonFileAdapter
from evidence.pipeline import EvidencePipeline


ROOT = Path(__file__).resolve().parents[1]


def test_v2_extracts_valuation_macro_sentiment_and_risk() -> None:
    as_of = datetime.fromisoformat("2026-07-18T08:00:00+08:00")
    records = JsonFileAdapter().load(ROOT / "examples" / "2330_v2_input.json")
    result = EvidencePipeline(ROOT / "config").run(records, as_of).to_dict()

    assert {"valuation", "macro", "sentiment", "risk"}.issubset(result["domains"])
    assert result["conflicts"]
    assert any(item["direction"] == "bearish" for item in result["domains"]["risk"])


def test_v2_unblocks_graham_dalio_and_marks_framework_reviews() -> None:
    as_of = datetime.fromisoformat("2026-07-18T08:00:00+08:00")
    records = JsonFileAdapter().load(ROOT / "examples" / "2330_v2_input.json")
    evidence_set = EvidencePipeline(ROOT / "config").run(records, as_of).to_dict()
    brief = DecisionEngine(ROOT / "config" / "decision_weights.yaml").evaluate(evidence_set).to_dict()
    report = WuzhiReviewCommittee().review(brief, evidence_set).to_dict()
    stances = {item["member"]: item["stance"] for item in report["members"]}

    assert stances["Benjamin Graham"] == "review_required"
    assert stances["Ray Dalio"] == "review_required"
    assert stances["Howard Marks"] == "review_required"
