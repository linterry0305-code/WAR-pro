from datetime import datetime
from pathlib import Path

from committee import WuzhiReviewCommittee
from decision import DecisionEngine
from evidence.adapters import JsonFileAdapter
from evidence.pipeline import EvidencePipeline


ROOT = Path(__file__).resolve().parents[1]


def test_committee_preserves_abstentions_when_required_evidence_is_missing() -> None:
    as_of = datetime.fromisoformat("2026-07-18T08:00:00+08:00")
    records = JsonFileAdapter().load(ROOT / "examples" / "2330_v1_input.json")
    evidence_set = EvidencePipeline(ROOT / "config").run(records, as_of).to_dict()
    brief = DecisionEngine(ROOT / "config" / "decision_weights.yaml").evaluate(evidence_set).to_dict()
    report = WuzhiReviewCommittee().review(brief, evidence_set).to_dict()

    assert len(report["members"]) == 5
    stances = {item["member"]: item["stance"] for item in report["members"]}
    assert stances["Benjamin Graham"] == "abstain_insufficient_evidence"
    assert stances["Ray Dalio"] == "abstain_insufficient_evidence"
    assert stances["Nassim Taleb"] == "caution"
    assert report["evidence_requirements"]


def test_committee_rejects_mismatched_assets() -> None:
    committee = WuzhiReviewCommittee()
    brief = {"asset": {"symbol": "2330"}, "dimensions": [{"name": "fundamental_score", "score": 50}], "posture": "neutral_watch", "as_of": "2026-07-18T08:00:00+08:00"}
    evidence = {"asset": {"symbol": "2454"}, "domains": {}}
    try:
        committee.review(brief, evidence)
    except ValueError as exc:
        assert "same asset" in str(exc)
    else:
        raise AssertionError("Expected mismatched assets to be rejected")
