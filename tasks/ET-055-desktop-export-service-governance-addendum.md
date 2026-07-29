# ET-055 - Desktop Export Service (Governance Addendum)

| Field | Value |
|---|---|
| Document class | **Retrospective governance correction** — recorded after execution, under GOV-009 |
| Status | Complete |
| Date | 2026-07-29 |
| Raised by | IR-051 Condition C2 (`tasks/IR-051-et-056-desktop-resource-locator-closure-review.md`) |
| Governing Work Order | `tasks/GOV-009-desktop-implementation-traceability-and-et-format-remediation-work-order.md` |
| Subject | `tasks/ET-055-desktop-export-service-work-order.md` (unmodified), `tasks/ET-055-desktop-export-service-execution-record.md` (unmodified), `tasks/IR-049-et-055-desktop-export-service-review.md` (unmodified) |
| Subject commit | `936a61db8e1efa43be42b0e78631070abcaea75a` (unmodified) |

## Nature and limits of this document

The ET-055 Work Order contains four sections (Purpose, Authorized file scope, Explicit
prohibitions, Traceability). `EDS-ET-001` requires eleven fields; six were absent:
Definition of Done, Runtime Boundary, Backward Compatibility, Architecture Impact,
Validation plan, Regression plan.

This addendum supplies those six fields. It is explicitly **not** evidence that these
sections existed before implementation:

- Every field below is **reconstructed from committed evidence** — the ET-055 Execution
  Record, IR-049, the commit object `936a61d…`, and the committed source and tests. It is
  **recorded after execution**.
- The original Work Order is **not** modified, reworded, or replaced, and this document
  does not claim it ever contained these sections.
- No new implementation scope, authorization, or permission is created. No committed
  implementation is changed. The ET-055 commit boundary is unchanged.
- Where the original Work Order stated no plan, this document reconstructs what the
  execution and review evidence shows was actually done — it does not invent a plan that
  was never written and does not present reconstruction as foresight.

## 1. Definition of Done (reconstructed from committed evidence)

ET-055 is done when, and only when:

1. `desktop_app/application/export_service.py` exists and writes one `AnalysisResult` to a
   caller-supplied output directory as exactly four fixed-name artifacts
   (`evidence_set.json`, `decision_brief.json`, `committee_report.json`,
   `morning_report.md`).
2. Overwrite protection is fail-closed and all-or-nothing with `overwrite=False` as the
   default.
3. Writing is staged through temporary files and completed with `os.replace`, with
   temporary files cleaned up on every exception path.
4. No partial-success return value exists: any failure raises `ExportError`, never an
   `ExportResult`.
5. `desktop_app/application/__init__.py` re-exports `ExportError`, `ExportResult`,
   `ExportService`.
6. `tests/test_desktop_app_export_service.py` covers the above and passes.
7. Full regression and `pip check` pass; `git diff --check` is clean.
8. Work Order, Execution Record, and IR-049 exist, and the work is committed as one commit.

Explicitly **not** in ET-055's Definition of Done: any GUI, Resource Locator, Desktop
Shell, `main.py`, "open output folder" helper, PyInstaller `.spec`/build/binary, REQ-12210's
user-confirmation surface (ET-055 delivers only its fail-closed precondition), or any
change to `AnalysisService` or a Runtime engine.

## 2. Runtime Boundary (EDS-RUNTIME-001)

| Capability | Status in ET-055 |
|---|---|
| AI / LLM | Not added |
| Decision / Recommendation / Scoring | Not added — the module recomputes no score, posture, confidence, or stance; every written value is read verbatim from `AnalysisResult` |
| Repository / Search | Not added |
| Scheduler / Background Job | Not added |
| Database / Cache | Not added |
| Network Call / Crawler / External API | Not added |

Verification actually performed (Execution Record + IR-049): source scanned for
`import requests`, `import urllib`, `import socket`, `import http.client`,
`import subprocess`, `import webbrowser`, `import tkinter`, `import war_pro`/`from war_pro`,
`os.startfile` — zero hits; plus an isolated-import test asserting no module under those
roots (or `PyInstaller`) newly appears in `sys.modules`. The module launches no process and
provides no "open folder" helper.

## 3. Backward Compatibility

No Contract, Schema, API, wire format, or CLI surface changed. The four existing
`scripts/*.py` CLI scripts and every Runtime engine were confirmed unchanged
(`git diff --stat` empty for each). `pyproject.toml` and its ADR-0008/RCR-001 eight-package
closure were untouched; no dependency was added. The only public-surface change is additive:
three new names re-exported from `desktop_app.application`.

One disclosed behavioural difference, recorded by IR-049 as an observation rather than a
regression: exported JSON is written in binary mode and is therefore LF-terminated on
Windows, where the pre-existing CLI scripts' text-mode `write_text` would produce CRLF. This
affects no consumer of ET-055's own output and does not alter any existing script's
behaviour.

## 4. Architecture Impact

Adds one output-layer component with a single responsibility. It introduces no second
analysis path: `export_service.py` imports only `AnalysisResult` from
`analysis_service.py` and calls no engine. Per-file atomicity — not four-file transactional
atomicity — is the deliberate, disclosed guarantee; IR-049 recorded a stronger
whole-directory swap as a reasonable future enhancement, not a defect. No architecture
decision was made, amended, or superseded; ADR-0012 remained Accepted and unmodified.

## 5. Validation plan (reconstructed from what was executed)

| Check | Executed result |
|---|---|
| Focused tests | `tests/test_desktop_app_export_service.py` — **17 passed** |
| Fixed-filename and content fidelity | JSON re-parseability, Markdown byte identity, Unicode round-trip without `\u` escapes |
| Directory handling | missing directory created; existing non-directory rejected; CWD-relative resolution; spaces and non-ASCII paths |
| Overwrite semantics | `overwrite=False` refuses when any target exists, writing nothing; `overwrite=True` replaces all four |
| Fail-closed serialization | non-serializable payload raises, zero files written, no `default=str` anywhere |
| Atomicity / cleanup | failure injected on the third `os.replace`: no `ExportResult`, no leftover `.tmp` |
| Input non-mutation | `deepcopy` before/after comparison |
| Runtime boundary | forbidden-token scan plus isolated-import scan |
| Real integration | a genuine `AnalysisService().analyze()` result over `examples/2330_v2_input.json` exported end to end |
| `pip check` | `No broken requirements found.` |
| `git diff --check` | Pass (staged) |

## 6. Regression plan (reconstructed from what was executed)

Pre-ET-055 baseline: **260 passed**. Post-ET-055 full regression: **277 passed**
(260 + 17 new), with 2 pre-existing `jsonschema.RefResolver` deprecation warnings unrelated
to the change, and no failure, error, collection error, or unexpected skip. ET-054's
`tests/test_desktop_app_analysis_service.py` re-ran unchanged at **11 passed**. Any movement
in the pre-existing 260 would have been a stop-and-investigate condition, not a number to
re-baseline.

## Traceability

ET-055 (unmodified); IR-049 (unmodified); IR-051 Condition C2; GOV-009 (governing Work
Order); ET-054; ET-056; ADR-0012 (Accepted, unmodified); RCR-007 (Approved, unmodified);
REQ-12209, REQ-12210, REQ-12211; EDS-ET-001, EDS-RUNTIME-001.
