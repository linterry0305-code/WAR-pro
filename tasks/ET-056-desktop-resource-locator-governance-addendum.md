# ET-056 - Desktop Resource Locator (Governance Addendum)

| Field | Value |
|---|---|
| Document class | **Retrospective governance correction** — recorded after execution, under GOV-009 |
| Status | Complete |
| Date | 2026-07-29 |
| Raised by | IR-051 Condition C2 (`tasks/IR-051-et-056-desktop-resource-locator-closure-review.md`) |
| Governing Work Order | `tasks/GOV-009-desktop-implementation-traceability-and-et-format-remediation-work-order.md` |
| Subject | `tasks/ET-056-desktop-resource-locator-work-order.md` (unmodified), `tasks/ET-056-desktop-resource-locator-execution-record.md` (unmodified), `tasks/IR-050-et-056-desktop-resource-locator-review.md` (unmodified), `tasks/IR-051-...-closure-review.md` (unmodified) |
| Subject commit | `e524ece55fdec6102fda14524bfa0553d60d54cb` (unmodified) |

## Nature and limits of this document

The ET-056 Work Order contains five sections (Purpose, Authorized file scope, Explicit
prohibitions, Scope boundary carried forward from ADR-0012 D7, Traceability). `EDS-ET-001`
requires eleven fields; six were absent: Definition of Done, Runtime Boundary, Backward
Compatibility, Architecture Impact, Validation plan, Regression plan.

This addendum supplies those six fields, subject to the same limits as the ET-055 addendum:

- Every field is **reconstructed from committed evidence** — the ET-056 Execution Record,
  IR-050, IR-051, the commit object `e524ece…`, and the committed source and tests. It is
  **recorded after execution**.
- This is **not evidence that these sections existed before implementation**.
- The original Work Order is not modified, reworded, or replaced.
- No new implementation scope or authorization is created; no committed implementation is
  changed; the ET-056 commit boundary is unchanged.

## 1. Definition of Done (reconstructed from committed evidence)

ET-056's Definition of Done covers the **Resource Locator component only**:

1. Deterministic path resolution that never consults the process's current working
   directory.
2. Source-checkout resolution derived from the module's own location.
3. Editable-layout-compatible resolution — an editable install leaves `desktop_app/` in the
   source tree, so the same derivation applies (argued, not separately tested; the project
   declares no `[build-system]` and is not installable today).
4. PyInstaller `--onedir` candidate support: `sys._MEIPASS`, the executable directory, and
   the executable's `_internal/` subdirectory, each gated on containing `config/`.
5. Fail-closed validation: NUL, empty/whitespace, absolute, and `..` names rejected;
   post-`resolve()` containment enforced; missing directory, missing file, and incomplete
   required-config set all raise `ResourceError`; a frozen runtime never falls back to a
   source-tree path.
6. `tests/test_desktop_app_resource_locator.py` covering the above and passing.
7. Governance records: Work Order, Execution Record, and Independent Review.
8. One commit, with commit-object verification.

**Explicitly outside ET-056's Definition of Done:** `AnalysisService` integration; Desktop
Shell; GUI of any kind; executable build; PyInstaller `.spec` file; frozen end-to-end
acceptance; release readiness. None of these was delivered and none may be inferred as
delivered.

## 2. Runtime Boundary (EDS-RUNTIME-001)

| Capability | Status in ET-056 |
|---|---|
| AI / LLM | Not added |
| Decision / Recommendation / Scoring | Not added — the module resolves paths and performs existence checks only; it reads no config *content* |
| Repository / Search | Not added |
| Scheduler / Background Job | Not added |
| Database / Cache | Not added |
| Network Call / Crawler / External API | Not added |

Verification actually performed: AST analysis showing the module's entire import set is
exactly `{__future__, sys, enum, pathlib}`; a forbidden-token scan (`import requests`,
`import urllib`, `import socket`, `import http.client`, `import subprocess`,
`import webbrowser`, `import tkinter`, `import war_pro`/`from war_pro`, `os.startfile`,
`import PyInstaller`) returning zero hits; and an isolated-import test asserting no module
under those roots newly enters `sys.modules`. IR-051 additionally confirmed the module
performs no write operation (`open(`, `write_text`, `mkdir`, `unlink` all absent).

**Component isolation, stated plainly:** the Resource Locator is a standalone component and
is **not yet wired to any production consumer**. The only importer in the repository is its
own test module. **REQ-12213 is not satisfied end to end** — `desktop_app/application/analysis_service.py`
still derives its default config root from `Path(__file__).resolve().parents[2]`. No record,
including this one, may claim otherwise until a separately authorized task performs that
integration.

## 3. Backward Compatibility

| Aspect | Status |
|---|---|
| Existing services (`AnalysisService`, `ExportService`) | Not modified — absent from the commit; `git diff --stat` empty |
| Existing import surface | Not modified — the Locator is not re-exported from any `__init__.py`; no existing import path changed |
| Package initialization | Not modified — `desktop_app/__init__.py` and `desktop_app/application/__init__.py` untouched |
| Dependency set | Not modified — no new dependency; `pip check` clean |
| `pyproject.toml` | Not modified — ADR-0008/RCR-001 eight-package closure intact |
| Pre-existing 277-test baseline | Unaffected — all 277 still pass; the suite grew to 319 by addition only |

## 4. Architecture Impact

Establishes a single path-resolution component for the Desktop layer, so that no other
Desktop module needs its own `Path(__file__).resolve().parents[N]` computation. It creates
**no second `AnalysisService` behaviour**: it does not wrap, subclass, replace, or
re-implement the orchestration service, and it computes no analytical value. Consumer
migration — making the Shell (or any runtime caller) construct
`AnalysisService(config_dir=locator.config_dir())` — is deliberately deferred to a
separately authorized task. Until that migration is complete, **a frozen runtime must not be
released**: a binary built today would still resolve `config/` through the pre-existing
`parents[2]` default and fail at runtime.

No ADR or RCR was created, amended, or superseded. No directory was added to v0.3.0's
packaging scope: `schemas/` and `templates/` remain outside it per ADR-0012 D7, resolvable
when present and fail-closed when absent.

## 5. Validation plan (reconstructed from what was executed)

| Check | Executed result |
|---|---|
| Focused tests | `tests/test_desktop_app_resource_locator.py` — **42 passed, 1 skipped** (35 test functions, 43 collected cases) |
| Path rejection | `..` traversal (4 shapes), absolute/drive-anchored names, empty and whitespace-only names (3 shapes), NUL character — all rejected with `ResourceError` |
| No-CWD proof | AST inspection asserting `cwd`, `getcwd`, `chdir` appear in no `Attribute`/`Name` node, plus a behavioural `monkeypatch.chdir` before/after comparison |
| Frozen candidate ordering | `_MEIPASS` resolution; fallback to the executable directory; fallback to `_internal/`; `_MEIPASS` precedence when both are valid; fail-closed when no candidate qualifies; error text asserted not to contain the repository root |
| Required-config completeness | `config_dir()` names the missing file when the set is incomplete |
| Schema / template boundary | schemas absent ⇒ `schema_dir()` fails closed while `config_dir()` still works (ADR-0012 D7) |
| Containment | positive branch asserted for every resolved path; **negative branch verified independently by IR-051** using a Windows directory junction as an equivalent reparse-point escape, outside the repository, with no system setting changed |
| Read-only behaviour | recursive listing snapshot unchanged across a mixed success/failure call sequence |
| Real integration | `AnalysisService(config_dir=locator.config_dir())` runs the real pipeline over `examples/2330_v2_input.json` |
| `pip check` | `No broken requirements found.` |
| `git diff --check` | Pass (staged and re-verified by IR-051) |

## 6. Regression plan (reconstructed from what was executed)

| Item | Value |
|---|---|
| Pre-ET-056 baseline | **277 passed** |
| Post-ET-056 full regression | **319 passed, 1 skipped**, 2 pre-existing `jsonschema.RefResolver` deprecation warnings unrelated to this change |
| Arithmetic | 277 + 42 new passes = 319; the 43rd new case is the disclosed skip |
| Prior Desktop tests | ET-054 (11) and ET-055 (17) re-ran unchanged |
| Independent re-execution | IR-051 re-ran both suites and reproduced every number exactly |

**Nature of the skipped case.** `test_symlink_escaping_the_resource_root_is_rejected` skips
because this Windows 11 host forbids symlink creation without Developer Mode or elevation.
It is an environment permission limitation, **not a program failure and not a pass** — no
record may present it as a passing test. IR-051 closed the resulting evidence gap by
verifying the same containment rejection branch with a directory junction (`mklink /J`,
requiring neither elevation nor Developer Mode), executed outside the repository against the
committed module, with a control case confirming the rejection was caused by the escape
rather than by the nested-path form. Re-running the original symlink case on a POSIX or
Developer-Mode Windows runner remains an open follow-up (IR-051 F-3).

## Traceability

ET-056 (unmodified); IR-050 (unmodified); IR-051 Condition C2 (unmodified); GOV-009
(governing Work Order); ET-055; ET-054; ADR-0012 D7/D8 (Accepted, unmodified); RCR-007
(Approved, unmodified); REQ-12213 (partially implemented), REQ-12211 (read-side support),
REQ-12202, REQ-12203, REQ-12204, REQ-12212; EDS-ET-001, EDS-RUNTIME-001.
