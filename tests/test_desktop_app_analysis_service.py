from __future__ import annotations

from copy import deepcopy
from datetime import datetime
from pathlib import Path

import pytest

from desktop_app.application import AnalysisError, AnalysisResult, AnalysisService, AnalysisStage
from evidence.adapters import JsonFileAdapter

ROOT = Path(__file__).resolve().parents[1]
AS_OF = datetime.fromisoformat("2026-07-18T08:00:00+08:00")


def _service() -> AnalysisService:
    return AnalysisService()


def test_analyze_runs_full_pipeline_and_returns_all_four_artifacts() -> None:
    records = JsonFileAdapter().load(ROOT / "examples" / "2330_v2_input.json")

    result = _service().analyze(records, AS_OF)

    assert isinstance(result, AnalysisResult)
    assert result.evidence_set["asset"]["symbol"] == "2330"
    assert result.decision_brief["asset"]["symbol"] == "2330"
    assert result.committee_report["asset"]["symbol"] == "2330"
    assert len(result.committee_report["members"]) == 5
    assert "# WUZHI AI Radar Pro" in result.morning_report_markdown


def test_analyze_file_matches_analyze_from_preloaded_records() -> None:
    from_file = _service().analyze_file(ROOT / "examples" / "2330_v2_input.json", AS_OF)
    records = JsonFileAdapter().load(ROOT / "examples" / "2330_v2_input.json")
    from_records = _service().analyze(records, AS_OF)

    assert from_file == from_records


def test_analyze_stops_immediately_on_evidence_stage_failure() -> None:
    with pytest.raises(AnalysisError) as excinfo:
        _service().analyze([], AS_OF)

    assert excinfo.value.stage is AnalysisStage.EVIDENCE
    assert isinstance(excinfo.value.__cause__, ValueError)
    assert "RawRecord is required" in str(excinfo.value.__cause__)


def test_analyze_does_not_return_partial_result_when_a_later_stage_fails() -> None:
    records = JsonFileAdapter().load(ROOT / "examples" / "2330_v2_input.json")
    service = _service()

    class _AlwaysFailsDecisionEngine:
        @staticmethod
        def evaluate(evidence_set):
            raise ValueError("simulated decision-stage failure")

    service._decision_engine = _AlwaysFailsDecisionEngine()

    with pytest.raises(AnalysisError) as excinfo:
        service.analyze(records, AS_OF)

    assert excinfo.value.stage is AnalysisStage.DECISION
    assert isinstance(excinfo.value.__cause__, ValueError)
    assert "simulated decision-stage failure" in str(excinfo.value.__cause__)


def test_analyze_does_not_mutate_input_records() -> None:
    records = JsonFileAdapter().load(ROOT / "examples" / "2330_v2_input.json")
    snapshot = deepcopy(records)

    _service().analyze(records, AS_OF)

    assert records == snapshot


def test_analyze_reports_progress_for_all_four_stages_in_order() -> None:
    records = JsonFileAdapter().load(ROOT / "examples" / "2330_v2_input.json")
    seen: list[AnalysisStage] = []

    _service().analyze(records, AS_OF, on_stage=seen.append)

    assert seen == [
        AnalysisStage.EVIDENCE,
        AnalysisStage.DECISION,
        AnalysisStage.COMMITTEE,
        AnalysisStage.REPORT,
    ]


def test_analyze_stops_before_later_stage_progress_callbacks_on_failure() -> None:
    seen: list[AnalysisStage] = []

    with pytest.raises(AnalysisError):
        _service().analyze([], AS_OF, on_stage=seen.append)

    assert seen == [AnalysisStage.EVIDENCE]


@pytest.mark.parametrize(
    "module_path",
    [
        ROOT / "desktop_app" / "__init__.py",
        ROOT / "desktop_app" / "application" / "__init__.py",
        ROOT / "desktop_app" / "application" / "analysis_service.py",
    ],
)
def test_desktop_app_source_contains_no_forbidden_imports(module_path: Path) -> None:
    source = module_path.read_text(encoding="utf-8")
    forbidden = (
        "import requests",
        "import urllib",
        "import socket",
        "import http.client",
        "import war_pro",
        "from war_pro",
    )
    for token in forbidden:
        assert token not in source, f"forbidden token {token!r} found in {module_path}"


def test_importing_desktop_app_does_not_pull_in_gui_network_or_packaging_modules() -> None:
    import importlib
    import sys

    for name in list(sys.modules):
        if name == "desktop_app" or name.startswith("desktop_app."):
            del sys.modules[name]

    before = set(sys.modules)
    importlib.import_module("desktop_app.application")
    newly_imported = set(sys.modules) - before

    forbidden_roots = {"tkinter", "PyInstaller", "requests", "urllib", "socket", "http", "war_pro"}
    offending = {name for name in newly_imported if name.split(".")[0] in forbidden_roots}
    assert offending == set()
