from __future__ import annotations

import json
import os
from copy import deepcopy
from datetime import datetime
from pathlib import Path

import pytest

from desktop_app.application import AnalysisResult, AnalysisService
from desktop_app.application.export_service import (
    COMMITTEE_FILENAME,
    DECISION_FILENAME,
    EVIDENCE_FILENAME,
    MORNING_REPORT_FILENAME,
    ExportError,
    ExportResult,
    ExportService,
)
from evidence.adapters import JsonFileAdapter

ROOT = Path(__file__).resolve().parents[1]
AS_OF = datetime.fromisoformat("2026-07-18T08:00:00+08:00")


def _sample_result() -> AnalysisResult:
    return AnalysisResult(
        evidence_set={"asset": {"symbol": "2330"}, "as_of": "2026-07-18T08:00:00+08:00", "note": "中文 unicode 測試 🎯"},
        decision_brief={"asset": {"symbol": "2330"}, "posture": "neutral_watch"},
        committee_report={"asset": {"symbol": "2330"}, "members": []},
        morning_report_markdown="# 晨間報告\n\n中文內容 unicode 測試 🎯\n",
    )


def _real_result() -> AnalysisResult:
    records = JsonFileAdapter().load(ROOT / "examples" / "2330_v2_input.json")
    return AnalysisService().analyze(records, AS_OF)


# 1-2-3-4-5: normal export, fixed filenames, JSON re-parseable, markdown identical, unicode round-trip
def test_export_writes_all_four_fixed_filenames(tmp_path: Path) -> None:
    result = _sample_result()

    exported = ExportService().export(result, tmp_path)

    assert isinstance(exported, ExportResult)
    assert exported.evidence_path == tmp_path / EVIDENCE_FILENAME
    assert exported.decision_path == tmp_path / DECISION_FILENAME
    assert exported.committee_path == tmp_path / COMMITTEE_FILENAME
    assert exported.morning_report_path == tmp_path / MORNING_REPORT_FILENAME
    assert exported.written_file_count == 4
    assert {p.name for p in tmp_path.iterdir()} == {
        EVIDENCE_FILENAME,
        DECISION_FILENAME,
        COMMITTEE_FILENAME,
        MORNING_REPORT_FILENAME,
    }


def test_exported_json_files_are_reparseable_and_unicode_round_trips(tmp_path: Path) -> None:
    result = _sample_result()
    exported = ExportService().export(result, tmp_path)

    evidence = json.loads(exported.evidence_path.read_text(encoding="utf-8"))
    decision = json.loads(exported.decision_path.read_text(encoding="utf-8"))
    committee = json.loads(exported.committee_path.read_text(encoding="utf-8"))

    assert evidence == result.evidence_set
    assert decision == result.decision_brief
    assert committee == result.committee_report
    assert "中文 unicode 測試 🎯" == evidence["note"]
    # ensure_ascii=False: real Unicode characters, not \uXXXX escapes
    assert "\\u" not in exported.evidence_path.read_text(encoding="utf-8")


def test_morning_report_content_matches_input_markdown_exactly(tmp_path: Path) -> None:
    result = _sample_result()
    exported = ExportService().export(result, tmp_path)

    written = exported.morning_report_path.read_text(encoding="utf-8")
    assert written == result.morning_report_markdown


# 6: non-existent output directory is created
def test_export_creates_missing_output_directory(tmp_path: Path) -> None:
    target = tmp_path / "nested" / "output"
    assert not target.exists()

    ExportService().export(_sample_result(), target)

    assert target.is_dir()
    assert (target / EVIDENCE_FILENAME).exists()


def test_export_rejects_output_path_that_is_an_existing_file(tmp_path: Path) -> None:
    not_a_directory = tmp_path / "not_a_dir"
    not_a_directory.write_text("occupied", encoding="utf-8")

    with pytest.raises(ExportError):
        ExportService().export(_sample_result(), not_a_directory)


# 7: relative path does not depend on Repository CWD
def test_relative_output_path_resolves_against_process_cwd_not_repository_root(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    relative_target = Path("relative_output")

    exported = ExportService().export(_sample_result(), relative_target)

    assert exported.output_directory == (tmp_path / "relative_output").resolve()
    assert not (ROOT / "relative_output").exists()


# 8: path containing spaces and non-ASCII characters
def test_output_path_with_spaces_and_non_ascii_characters(tmp_path: Path) -> None:
    target = tmp_path / "輸出 目錄 with spaces 測試"

    exported = ExportService().export(_sample_result(), target)

    assert exported.evidence_path.exists()


# 9: overwrite=False, any existing target blocks all four
def test_overwrite_false_refuses_when_any_target_already_exists(tmp_path: Path) -> None:
    (tmp_path / DECISION_FILENAME).write_text("pre-existing", encoding="utf-8")

    with pytest.raises(ExportError, match=DECISION_FILENAME):
        ExportService().export(_sample_result(), tmp_path, overwrite=False)

    # none of the four official artifacts were written/overwritten
    assert (tmp_path / DECISION_FILENAME).read_text(encoding="utf-8") == "pre-existing"
    assert not (tmp_path / EVIDENCE_FILENAME).exists()
    assert not (tmp_path / COMMITTEE_FILENAME).exists()
    assert not (tmp_path / MORNING_REPORT_FILENAME).exists()


# 10: overwrite=True replaces all four consistently
def test_overwrite_true_replaces_all_four_artifacts(tmp_path: Path) -> None:
    ExportService().export(_sample_result(), tmp_path)
    updated = AnalysisResult(
        evidence_set={"asset": {"symbol": "2454"}},
        decision_brief={"asset": {"symbol": "2454"}},
        committee_report={"asset": {"symbol": "2454"}},
        morning_report_markdown="# updated\n",
    )

    exported = ExportService().export(updated, tmp_path, overwrite=True)

    assert json.loads(exported.evidence_path.read_text(encoding="utf-8"))["asset"]["symbol"] == "2454"
    assert exported.morning_report_path.read_text(encoding="utf-8") == "# updated\n"


# 11: non-JSON-serializable payload fails closed, no default=str
def test_non_serializable_payload_fails_closed_without_default_str(tmp_path: Path) -> None:
    result = AnalysisResult(
        evidence_set={"bad": object()},
        decision_brief={},
        committee_report={},
        morning_report_markdown="",
    )

    with pytest.raises(ExportError):
        ExportService().export(result, tmp_path)

    assert list(tmp_path.iterdir()) == []


# 12-13-14: failure does not return ExportResult, temp files are cleaned up, no truncated artifacts
def test_write_failure_does_not_return_export_result_and_cleans_up_temp_files(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    call_count = {"n": 0}
    real_replace = os.replace

    def _flaky_replace(src, dst):
        call_count["n"] += 1
        if call_count["n"] == 3:
            raise OSError("simulated failure on the third rename")
        return real_replace(src, dst)

    monkeypatch.setattr(os, "replace", _flaky_replace)

    with pytest.raises(ExportError):
        ExportService().export(_sample_result(), tmp_path)

    leftover_temp_files = [p for p in tmp_path.iterdir() if p.name.endswith(".tmp")]
    assert leftover_temp_files == []


def test_no_temp_files_survive_a_successful_export(tmp_path: Path) -> None:
    ExportService().export(_sample_result(), tmp_path)

    assert [p.name for p in tmp_path.iterdir() if ".tmp" in p.name] == []


# 15: does not mutate AnalysisResult or its dicts
def test_export_does_not_mutate_analysis_result_or_its_contents(tmp_path: Path) -> None:
    result = _sample_result()
    snapshot = deepcopy(result)

    ExportService().export(result, tmp_path)

    assert result == snapshot
    assert result.evidence_set == snapshot.evidence_set
    assert result.decision_brief == snapshot.decision_brief
    assert result.committee_report == snapshot.committee_report
    assert result.morning_report_markdown == snapshot.morning_report_markdown


# 16: repeated use of the same service instance is stateless/consistent
def test_repeated_calls_on_same_service_instance_are_consistent(tmp_path: Path) -> None:
    service = ExportService()
    first_dir = tmp_path / "first"
    second_dir = tmp_path / "second"

    first = service.export(_sample_result(), first_dir)
    second = service.export(_sample_result(), second_dir)

    assert json.loads(first.evidence_path.read_text(encoding="utf-8")) == json.loads(
        second.evidence_path.read_text(encoding="utf-8")
    )


# 17-18: no forbidden imports; importing the module pulls in no GUI/network/war_pro modules
@pytest.mark.parametrize(
    "module_path",
    [
        ROOT / "desktop_app" / "application" / "export_service.py",
    ],
)
def test_export_service_source_contains_no_forbidden_imports(module_path: Path) -> None:
    source = module_path.read_text(encoding="utf-8")
    forbidden = (
        "import requests",
        "import urllib",
        "import socket",
        "import http.client",
        "import subprocess",
        "import webbrowser",
        "import tkinter",
        "import war_pro",
        "from war_pro",
        "os.startfile",
    )
    for token in forbidden:
        assert token not in source, f"forbidden token {token!r} found in {module_path}"


def test_importing_export_service_does_not_pull_in_gui_network_or_packaging_modules() -> None:
    import importlib
    import sys

    for name in list(sys.modules):
        if name == "desktop_app" or name.startswith("desktop_app."):
            del sys.modules[name]

    before = set(sys.modules)
    importlib.import_module("desktop_app.application.export_service")
    newly_imported = set(sys.modules) - before

    forbidden_roots = {
        "tkinter",
        "PyInstaller",
        "requests",
        "urllib",
        "socket",
        "http",
        "subprocess",
        "webbrowser",
        "war_pro",
    }
    offending = {name for name in newly_imported if name.split(".")[0] in forbidden_roots}
    assert offending == set()


# 19: real ET-054 integration fixture -> real export
def test_real_analysis_result_exports_successfully(tmp_path: Path) -> None:
    result = _real_result()

    exported = ExportService().export(result, tmp_path)

    committee = json.loads(exported.committee_path.read_text(encoding="utf-8"))
    assert len(committee["members"]) == 5
    assert "# WUZHI AI Radar Pro" in exported.morning_report_path.read_text(encoding="utf-8")
