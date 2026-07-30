# ET-061 - Desktop Report Preview and Export Workflow (Work Order)

## 1. Identifier and status

| Field | Value |
|---|---|
| Status | **Authorized for execution by this session's own instruction** (Engineering Implementation, not planning) |
| Date | 2026-07-30 |
| Identifier | **ET-061** — `git grep`/`git ls-files "tasks/ET-061*"` returned no hit before this file was created; unclaimed |
| Work type | **Engineering Implementation.** Roles: Software Architect; Technical Lead; Senior Python Engineer; Architecture Reviewer; Governance Reviewer; Requirements & Traceability Auditor; Test Engineer |
| Baseline at authoring | Root `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`; branch `main`; HEAD `e6f9325bd14269ffef24925d19ed15576d432206`; Parent `498131c5ccef7dc99bdd892068e3611363bba445`; `git status --short` = `?? wheelhouse/` plus three untracked ET-060/IR-067 files from this session; ahead 19 of `origin/main` / behind 0; no tag at HEAD |
| Origin of scope | ET-060's Execution Record §"ET-060 Scope" (Suggested Successor ET), independently re-verified fresh in this session before execution — not accepted on ET-060's prose alone |

## 2. Repository Reconstruction Gate (re-verified before execution)

Independently re-checked in this session, not copied from ET-060/IR-067:

| Check | Result |
|---|---|
| Repository baseline (HEAD/parent/branch/working tree/tags/`origin/main`) | Matches ET-060's own baseline exactly; re-derived via fresh `git log`/`git status`/`git tag`/`git rev-list` |
| Full regression re-executed before any edit | 498 passed, 1 skipped, 2 warnings — unchanged |
| `ExportService` wiring re-checked by fresh grep | Confirmed still unwired: instantiated in `composition.py`'s composition root only, called from no production path in `shell/` |
| ET-060 / IR-067 | Present, uncommitted (working-tree only); read fresh, not modified |
| ADR-0012 (Accepted) | Re-read in full; Phase K sequence and D1-D12 restated independently |
| Requirements Catalog / Traceability Matrix | Re-read; REQ-12201..12222 classification matches ET-060's own independent classification |

**Verdict: Consistent with ET-060's Scope Derivation. No divergence found. Proceeding to implementation.**

## 3. Objective

Implement the Report Preview and Export workflow: wire the already-built `ExportService` into the Desktop Shell so a completed, successful analysis run can be previewed, exported to a user-chosen directory with explicit overwrite confirmation, and its output folder opened on explicit request — completing Validation → Report Preview → Export → Overwrite Confirmation → Explicit Open Output Action, entirely through the Desktop Shell.

## 4. Authorization boundary

Confined to: `desktop_app/shell/run_controller.py`, `desktop_app/shell/main_window.py`, and their corresponding test modules (`tests/test_desktop_app_shell_validation_workflow.py`, `tests/test_desktop_app_shell.py`). **Forbidden**: `desktop_app/application/analysis_service.py`, `desktop_app/application/export_service.py`, `desktop_app/resource_locator.py`, `desktop_app/shell/composition.py` (verified untouched — no change was needed), `adr/**`, `tasks/RCR-*`, `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md`, `pyproject.toml`, `wheelhouse/**`, any `ET-060` artifact (read-only input, unmodified), any `ET-062` artifact.

## 5. Binding constraints (all verified held, see Execution Record)

| # | Constraint |
|---|---|
| C-1 | `AnalysisService` remains the sole analysis orchestration call site |
| C-2 | `ExportService` remains the sole export boundary; no second export mechanism created |
| C-3 | No duplication of the V1 analysis pipeline in presentation code |
| C-4 | `ResourceLocator` not modified |
| C-5 | ADR-0012 not broken — every D1-D12 decision re-checked against the diff |
| C-6 | All user interaction routed through the Desktop Shell (`RunController` + `MainWindow`) |
| C-7 | No Requirement ID's status promoted in the Requirements Catalog or Traceability Matrix (neither file touched by this ET at all) |
| C-8 | No PyInstaller, packaging, or Release work started |
| C-9 | No `ET-062` artifact created |

## 6. Required test coverage

Preview Flow; Export Flow; Cancel Flow; Overwrite Confirmation; Open Output Action; Error Flow; Static Guards; Architecture Boundary — see Execution Record §"Testing" for the full mapping.

## 7. Definition of Done

1. Full regression suite passes with no reduction in prior pass count.
2. `git diff --name-only -- desktop_app/application desktop_app/resource_locator.py desktop_app/shell/composition.py adr spec/04-requirements-catalog.md spec/governance/traceability-matrix.md pyproject.toml` confirmed empty.
3. No `ET-062` artifact created; no packaging/PyInstaller/Release artifact created.
4. Execution Record documents Files Changed, Workflow Implemented, Requirements evidence (not a Catalog edit), Testing, and Architecture Boundary Check.
5. IR-068 (session-level review) authored.
6. One commit covering exactly ET-061's own authorized scope.

## Traceability

ET-061 (this Work Order); origin: ET-060 Execution Record's Suggested Successor ET; ET-060 (Complete — independent review pending, unmodified by this ET); IR-067 (session-level, unmodified); GOV-012 (Closed, IR-066); ADR-0012 (Accepted, unmodified); DOC-004 **v1.14.0** (unmodified); `spec/governance/traceability-matrix.md` (unmodified); ET-062 (**not authorized, not created**).
