# ET-055 - Desktop Export Service and Safe Artifact Writing (Execution Record)

| Field | Value |
|---|---|
| Status | Complete |
| Date | 2026-07-28 |
| Work order | `tasks/ET-055-desktop-export-service-work-order.md` |
| Independent review | `tasks/IR-049-et-055-desktop-export-service-review.md` |

## Files created

| File | Purpose |
|---|---|
| `desktop_app/application/export_service.py` | `ExportService`, `ExportResult`, `ExportError`, fixed filename constants |
| `tests/test_desktop_app_export_service.py` | 17 focused tests |
| `tasks/ET-055-desktop-export-service-work-order.md` | This Work Order's own record |
| `tasks/IR-049-et-055-desktop-export-service-review.md` | Independent review |
| `tasks/ET-055-desktop-export-service-execution-record.md` | This file |

## Files updated

| File | Change |
|---|---|
| `desktop_app/application/__init__.py` | Added `ExportError`, `ExportResult`, `ExportService` to the package's public re-exports |

No other file was created, modified, or deleted. `desktop_app/application/analysis_service.py` and the four existing CLI scripts (`scripts/build_evidence_set.py`, `scripts/build_decision_brief.py`, `scripts/build_committee_report.py`, `scripts/build_morning_report.py`) are confirmed unchanged (`git diff --stat` empty for all of them). `pyproject.toml` is confirmed unchanged.

## Export Service public API

```python
class ExportService:
    def export(self, result: AnalysisResult, output_directory: Path, *, overwrite: bool = False) -> ExportResult: ...
```

No `argparse`, `sys.argv`, `print`, or `sys.exit`; no Tkinter/file-dialog/messagebox import; no dependency on the process's current working directory beyond ordinary `Path.resolve()` semantics for a caller-relative path (verified by a dedicated test that changes CWD and confirms resolution follows it, not any Repository-root assumption).

## Fixed filename contract

`evidence_set.json`, `decision_brief.json`, `committee_report.json`, `morning_report.md` — constants, no asset symbol, UUID, timestamp, or username. Only the output *directory* varies per run.

## Output directory handling

- Missing directory: created via `mkdir(parents=True, exist_ok=True)`, restricted to the directory itself and its parents.
- Existing non-directory path at that location: rejected with `ExportError` before any write.
- Unwritable directory / write failure: surfaces as `ExportError` chained from the underlying `OSError`.
- Relative path: resolved via `Path.resolve()` against the process's actual CWD, not any Repository-root constant (tested with `monkeypatch.chdir`).
- Paths containing spaces and non-ASCII (Chinese) characters: tested directly, succeed.
- `wheelhouse/`: never referenced by this module; all tests write only to `tmp_path`.

## Overwrite policy

Default `overwrite=False`. Before any write, all four target paths are checked; if *any* exists, `ExportError` is raised naming the conflicting path(s) and nothing is written (verified: none of the four files exist afterward, and the pre-existing conflicting file is untouched). `overwrite=True` replaces all four consistently in one call.

## Atomicity and temporary-file strategy

Two-phase, staged temporary-write strategy: (1) every artifact's payload is fully serialized and written to a temporary file (`tempfile.mkstemp`, same directory as its target, `.tmp` suffix, filename never collides with the four fixed names), flushed and `fsync`ed; only after all four temp writes succeed does the service (2) rename each into place with `os.replace` (atomic per file on both POSIX and Windows same-volume renames). A `finally` block unlinks every temp path that still exists after the attempt, on any exception. **This is not four-file transactional atomicity** — a failure between the first and last `os.replace` call could leave some but not all targets replaced; this limitation is documented in the module's own docstring and is not overstated as full transactional safety. What is guaranteed: a failure during serialization or temp-file writing touches zero real target files, and no temporary file is ever left behind (tested by injecting a failure on the third `os.replace` call and confirming zero leftover `.tmp` files).

## Serialization behavior

JSON: `json.dumps(payload, ensure_ascii=False, indent=2, allow_nan=False)`, encoded UTF-8, written in binary mode (no OS-dependent newline translation). A non-JSON-serializable value raises `TypeError`/`ValueError`, wrapped in `ExportError` — **no `default=str` fallback exists anywhere in this module** (verified by a dedicated test with a non-serializable object in the payload, confirming failure and zero files written). Markdown: written byte-for-byte as UTF-8 from `AnalysisResult.morning_report_markdown`, no added heading, timestamp, path, footer, or BOM.

## Error model

`ExportError(message, *, path=None)`, always raised via `raise ExportError(...) from exc` when wrapping an underlying `OSError`/`TypeError`/`ValueError`, preserving the original in `__cause__`. No parallel OS-error taxonomy is invented. No path is silently hidden from a raised message when known.

## Input mutation assessment

`export()` never assigns into `result` or any of its dict fields; `AnalysisResult` is a frozen dataclass and its `dict` fields are only read (`json.dumps`) or referenced by identity, never mutated in place. Verified by a `deepcopy` before/after comparison test. A second `ExportService()` instance (and repeated calls on the same instance, to different output directories) produce byte-identical JSON, confirming no mutable global/instance state affects output.

## No-network and no-process verification

Source text scanned for `import requests`, `import urllib`, `import socket`, `import http.client`, `import subprocess`, `import webbrowser`, `import tkinter`, `import war_pro` / `from war_pro`, and `os.startfile` — none present. A second test independently imports `desktop_app.application.export_service` in isolation and confirms no module under any of those roots (plus `PyInstaller`) newly appears in `sys.modules` as a result.

## Testing Results

`tests/test_desktop_app_export_service.py`: **17 passed** — normal four-file export, fixed filenames, JSON re-parseability, Markdown identity, Unicode round-trip (no `\u` escapes), missing-directory creation, non-directory rejection, CWD-independent relative-path resolution, spaces/non-ASCII path, `overwrite=False` all-or-nothing refusal, `overwrite=True` consistent replacement, non-serializable payload fail-closed (no `default=str`), failed-write leaves no `ExportResult` and no leftover temp file, successful export leaves no temp file, no mutation of `AnalysisResult`/its dicts, repeated calls consistent, source free of forbidden imports, isolated import pulls in no forbidden module, and a real ET-054 `AnalysisResult` (from `examples/2330_v2_input.json`) exports successfully end to end.

`tests/test_desktop_app_analysis_service.py` (ET-054 regression): **11 passed**, unchanged.

## Full Regression

`pytest`: **277 passed** (260 prior baseline + 17 new), 2 pre-existing deprecation warnings unrelated to this change, no failure/error/collection error/unexpected skip.

## pip check

`No broken requirements found.`

## git diff --check

Pass (staged diff), only CRLF autocrlf notices, no whitespace errors.

## Commit Status

Committed — see the commit recorded in the ET-055 completion report delivered alongside this record.

## Traceability

ET-055 (this record); ET-054 (Completed); ADR-0012 (Accepted); RCR-007 (Approved); GOV-008 (Finalized and Commit-Bound); IR-049 (Independent Review).
