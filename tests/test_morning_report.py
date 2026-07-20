from datetime import datetime
from pathlib import Path

import pytest

from committee import WuzhiReviewCommittee
from decision import DecisionEngine
from evidence.adapters import JsonFileAdapter
from evidence.pipeline import EvidencePipeline
from reports import MorningReportBuilder


ROOT = Path(__file__).resolve().parents[1]


def _outputs() -> tuple[dict, dict, dict]:
    as_of = datetime.fromisoformat("2026-07-18T08:00:00+08:00")
    evidence = EvidencePipeline(ROOT / "config").run(JsonFileAdapter().load(ROOT / "examples" / "2330_v2_input.json"), as_of).to_dict()
    decision = DecisionEngine(ROOT / "config" / "decision_weights.yaml").evaluate(evidence).to_dict()
    committee = WuzhiReviewCommittee().review(decision, evidence).to_dict()
    return evidence, decision, committee


def test_morning_report_renders_all_required_sections() -> None:
    report = MorningReportBuilder().build(*_outputs())
    assert "# WUZHI AI Radar Pro" in report
    assert "## 多維研究分數" in report
    assert "## 五智框架審查" in report
    assert "## 免責聲明" in report
    assert "台積電" in report


def test_morning_report_rejects_mismatched_assets() -> None:
    evidence, decision, committee = _outputs()
    committee["asset"] = {"market": "TW", "symbol": "2454"}
    with pytest.raises(ValueError, match="same asset"):
        MorningReportBuilder().build(evidence, decision, committee)
