# IR-049 - ET-055 Desktop Export Service Review

| Field | Value |
|---|---|
| Status | Approved with Observation |
| Date | 2026-07-28 |
| Scope | Independent review of ET-055's `desktop_app/application/export_service.py`, its `__init__.py` export update, and `tests/test_desktop_app_export_service.py` |
| Reviewer role | Independent Reviewer (distinct from the ET-055 authoring role) |

## Output-only responsibility check

Read `export_service.py` in full. `ExportService.export()` calls no `EvidencePipeline`, `DecisionEngine`, `WuzhiReviewCommittee`, or `MorningReportBuilder` method, and does not import `AnalysisService`, `analyze`, or `analyze_file` anywhere — it imports only `AnalysisResult` (a plain data container) from `analysis_service.py`. No score, posture, confidence, or committee stance is recomputed; every value written is read verbatim from the `AnalysisResult` fields already produced elsewhere. **Pass.**

## No business logic / no second analysis path check

The only logic in this module concerns filesystem safety (directory creation, existence checks, temp-file staging, atomic rename, JSON serialization) — none of it interprets or judges the analytical content. No Raw Records are read or accepted anywhere in this module (its only inputs are `AnalysisResult` and `output_directory`). **Pass.**

## No GUI / Resource Locator / PyInstaller check

`git status --short` (re-run independently) shows only `desktop_app/application/export_service.py` (new), `desktop_app/application/__init__.py` (modified), `tests/test_desktop_app_export_service.py` (new), plus this Work Order's own three governance files, beyond the pre-existing `?? wheelhouse/`. No `desktop_app/presentation/`, no `desktop_app/__main__.py`, no `main.py`, no `resource_locator.py`, no `.spec` file, no `build/`, no `dist/` exists anywhere in the working tree. **Pass.**

## No network / no external process check

Independently re-grepped `export_service.py` for `import requests`, `import urllib`, `import socket`, `import subprocess`, `import webbrowser`, `import tkinter`, `http.client`, `os.startfile`, `import war_pro`/`from war_pro` — zero matches. The module opens no socket, launches no process, and does not offer any "open output folder" helper (correctly deferred to a future GUI/platform-integration task, per the module's own scope). **Pass.**

## Overwrite protection fail-closed check

Read the `export()` method's overwrite branch directly: when `overwrite=False`, all four target paths are checked for existence *before* any temporary file is written; if any exists, `ExportError` is raised immediately and the function returns via exception, never reaching the write phase. This is verified by `test_overwrite_false_refuses_when_any_target_already_exists`, which additionally asserts the pre-existing file's content is untouched and that none of the other three files were created — i.e., not merely fail-closed in principle but independently demonstrated to produce zero side effects on refusal. **Pass.**

## JSON serialization check (no `default=str`)

Independently re-grepped `export_service.py` for `default=str` — zero matches. `_json_bytes` calls `json.dumps(payload, ensure_ascii=False, indent=2, allow_nan=False)` with no `default` argument at all, so a non-serializable value raises `TypeError` naturally, caught and re-raised as `ExportError`. `test_non_serializable_payload_fails_closed_without_default_str` confirms this and additionally asserts zero files exist in the output directory afterward. **Pass.**

## No partial success check

`ExportResult` is constructed only at the final line of `export()`, after both the temp-write loop and the rename loop complete without exception — there is no code path that returns an `ExportResult` while any of the four targets is missing or only partially written. `test_write_failure_does_not_return_export_result_and_cleans_up_temp_files` independently forces a failure on the third rename via monkeypatching `os.replace` and confirms the call raises (never returns) and leaves no leftover `.tmp` file. **Pass.**

## Temporary-file handling check

The `finally` block in `export()` unconditionally attempts to unlink every temp path recorded so far, and `_write_temp` additionally cleans up its own temp file if the write/flush/fsync itself fails before the path is even returned to the caller — covering both "failed to create the temp file's content" and "temp file written, but a later stage failed" cases. The Execution Record's own disclosure — that this is per-file atomicity, not four-file transactional atomicity — matches what the code actually does; it does not overstate the guarantee. **Approved with Observation**: if a future GUI wants a stronger four-file guarantee (e.g., writing to a fully separate staging subdirectory and swapping the whole directory in one rename), that would be a reasonable enhancement for a later task, but is not required for this MVP scope and its absence is disclosed, not hidden.

## No modification to ET-054 API or Runtime engine check

`git diff --stat -- desktop_app/application/analysis_service.py` (independently re-run) returns empty — confirmed unchanged. `git diff --stat` for all four existing CLI scripts (`scripts/build_evidence_set.py`, `scripts/build_decision_brief.py`, `scripts/build_committee_report.py`, `scripts/build_morning_report.py`) also returns empty. No Runtime engine (`evidence/`, `decision/`, `committee/`, `reports/`, `war_pro/`) file appears in `git status --short`. **Pass.**

## Test coverage of the real integration path check

`test_real_analysis_result_exports_successfully` builds an `AnalysisResult` via the real `AnalysisService().analyze(...)` call over `examples/2330_v2_input.json` (the same fixture ET-054's own tests use), then exports it and asserts on the real committee-member count and morning-report heading — this is not a synthetic-only test suite; it exercises the true ET-054 → ET-055 boundary. **Pass.**

## `wheelhouse/` untouched check

`git status --porcelain=v1` (independently re-run) shows `?? wheelhouse/` as the only entry not part of this Work Order's authorized file list. No test in `tests/test_desktop_app_export_service.py` references `wheelhouse` in any path. **Pass.**

## Findings

**Blocking Findings:** None.

**Non-blocking Observations:**
1. Four-file replacement is per-file atomic, not transactionally atomic across all four files; this is disclosed accurately in the module docstring and Execution Record, and is an accepted, reasonable limitation for this MVP scope rather than a defect.
2. Binary-mode temp-file writing avoids OS-dependent newline translation, so exported JSON on Windows will be LF-terminated rather than the CRLF the existing CLI scripts' text-mode `write_text` calls would currently produce on the same platform. This is a deliberate, disclosed choice for deterministic output and does not affect JSON re-parseability; it is noted here only so it is not mistaken for an unexamined inconsistency.

## Decision

```
Approved with Observation
```

## Traceability

ET-055; ET-054 (Completed); ADR-0012 (Accepted); RCR-007 (Approved); GOV-008 (Finalized and Commit-Bound); REQ-12209, REQ-12210, REQ-12211.
