# ET-059 - Desktop Validation Workflow and Error Presentation (Work Order)

## 1. Identifier and status

| Field | Value |
|---|---|
| Status | **Proposed — not authorized for execution.** This document confers no execution authority on itself. No product code, test, Catalog edit, Matrix edit, Execution Record, or review has been created by it, and none may be created until a separate, explicit authorization instruction is issued |
| Date | 2026-07-30 |
| Identifier | **ET-059** |
| Identifier basis | `git grep -n "ET-059"` returns eight hits, all of them prohibitive or forward-looking references inside ET-058, GOV-011, IR-059/060/061/062 — no `tasks/ET-059-*` file exists (`git ls-files "tasks/ET-059*"` → empty). `ET-059` is unclaimed |
| Next review identifiers | **IR-063** (session-level) and **IR-064** (organization-independent) — both return no hit anywhere in the tree (`git grep`, `git ls-files "tasks/IR-063*"` / `"tasks/IR-064*"` → empty) |
| Baseline at authoring | Root `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`; branch `main`; HEAD `88b7510f1ecc92d630a499f7c12b0017be11f998`; Parent `f4feaf52d6ed1fe69919ab2c63aa1893ea8333d6`; Subject `docs(ir-062): close gov-011 independent review`; `git status --short` = `?? wheelhouse/` only; `v0.2.0^{}` = `origin/main` = `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`; ahead 15 / behind 0; no tag at HEAD |
| Open governance work | None blocking. GOV-008 Complete (IR-048); GOV-009 Closed; GOV-010 Closed (IR-057, IR-058); GOV-011 **Closed** (IR-061 session-level, IR-062 organization-independent). ET-058 **Closed at source level** (IR-059, IR-060). No governance item is open that this work would collide with |

## 2. Objective

Implement the next unimplemented stage of ADR-0012's Phase K sequence — **Validation and Error Presentation** — on top of the existing, unmodified `AnalysisService`/`ExportService`/`ResourceLocator`/Shell skeleton: a minimal, injectable source-selection seam limited to Raw Records JSON, an explicit user-triggered analysis action that calls `AnalysisService`'s existing single call site, a background-thread execution model so the window stays responsive during a run (ADR-0012 D10, REQ-12221), deterministic success/failure UI state, human-readable validation/runtime-error presentation (ADR-0012 D9, REQ-12207/12208), and a visible (not `stderr`-only) startup fatal-error presentation policy. **This is source-level implementation only.** It builds no report preview, no export interaction, no packaging, and confers no release readiness.

## 3. Architecture context

Reconstructed directly from ADR-0012 Consequences (not from any prior Completion Report): *"those remain separately authorized implementation Work Orders per the Discovery record's Phase K sequence (Application Service Extraction, Resource Locator, Desktop Shell, Validation and Error Presentation, Report Preview and Export, PyInstaller Packaging, Windows Smoke Test, Security and SBOM, Release Candidate and Publication)."*

| # | Phase | State |
|---|---|---|
| 1 | Application Service Extraction | **Complete** (ET-054, `desktop_app/application/analysis_service.py`) |
| 2 | Resource Locator | **Source-level Complete**; frozen binary end-to-end **Pending** (ET-056/ET-057, `desktop_app/resource_locator.py`) |
| 3 | Desktop Shell | **Source-level Complete** (ET-058, `desktop_app/shell/`, `desktop_app/__main__.py`) |
| 4 | **Validation and Error Presentation** | **Not started — this Work Order's candidate scope** |
| 5 | Report Preview and Export Interaction | Not started |
| 6 | PyInstaller Packaging | Not started |
| 7 | Windows Smoke Test | Not started |
| 8 | Security and SBOM | Not started |
| 9 | Release Candidate and Publication | Not started |

Phase 4 is the unique next unimplemented phase; phases 5–9 all depend on phase 4 existing first (a preview needs an analysis result; export needs a completed run; packaging needs a working workflow to package).

## 4. Trigger

GOV-011's closure (IR-062, organization-independent, this same session's Phase A–P audit) discharged the ET-058 registry-reconciliation condition and confirmed REQ-12213 Partial, REQ-12214..12217 Not implemented, and ET-059 Not authorized. With GOV-011 Closed and no governance item open, ADR-0012's Phase K sequence is now free to advance to its next phase, subject to the Scope Gate in §34.

## 5. Authorization boundary

This Work Order authorizes **no** implementation by itself. Execution requires a separate, explicit authorization instruction. It does not authorize, prepare, or imply:

- report preview rendering of any kind;
- export-interaction UI (file/directory chooser for output, overwrite-confirmation dialog, export completion feedback) — the `ExportService` write-side (ET-055) is reused later, not touched here;
- any packaging, `.spec` file, build, `dist/`, binary, checksum, smoke test, security review, or SBOM;
- any new ADR or RCR, or any amendment to ADR-0012 (Accepted) or RCR-007 (Approved);
- any normative requirement text, identifier, numbering, scope, or acceptance-semantic change;
- any edit to the Catalog, the Matrix, or any committed ET/IR/GOV document;
- **ET-060 or any later ET**;
- any push, tag, or GitHub Release;
- any `wheelhouse/` entry, read, hash, stage, or commit;
- any change to `AnalysisService`, `ExportService`, or `ResourceLocator`'s existing public contracts (they are consumed, not modified).

## 6. In scope

1. A minimal, injectable **source-selection seam** limited to Raw Records JSON: a way for the user to designate an input file, factored so the real OS file dialog is swappable for a test double.
2. An explicit **user-triggered analysis action** (e.g. a button) that calls `AnalysisService.analyze_file` — the one existing orchestration call site (REQ-12220) — and no other.
3. **Background-thread execution**: the pipeline call runs off the Tk main thread; results are marshalled back to the UI thread for display (ADR-0012 D10, REQ-12221). The window remains responsive (repaint, closable) during a run.
4. **Deterministic success/failure UI state**: idle → running (busy) → success or failure, with no ambiguous intermediate state.
5. **Validation/runtime-error presentation**: when `AnalysisService` raises (malformed Raw Records, or any `AnalysisError` chained from a pipeline stage), the message is shown to the user, readably, derived from the exception's own text (ADR-0012 D9, REQ-12207/12208) — never swallowed, never replaced by a generic string.
6. **Startup fatal-error presentation policy decision**: ET-058's `report_startup_error` writes only to `stderr` (IR-060 O-10 / RB-12 — invisible in a windowed build with no console). This Work Order requires deciding and implementing a visible presentation for a startup failure (e.g. a minimal `messagebox`/dialog shown before the failed window would have appeared), discharging RB-12 at source level.
7. **Main-thread UI updates**: all Tk widget mutation happens on the main thread; the worker thread communicates results/errors back via a thread-safe hand-off (e.g. a queue polled on the Tk event loop, or `after()`), never touching a widget directly from the worker thread.
8. **Busy/disabled-state minimal seam**: the trigger control is disabled (or otherwise guarded against re-entrant activation) while a run is in progress.

## 7. Out of scope

Explicitly excluded, deferred to a later, separately authorized ET:

- report preview (rendering the Markdown report, or any artifact, for on-screen review);
- export buttons, output-directory chooser, overwrite-confirmation UI, export completion feedback;
- PyInstaller, `.spec` file, binary, checksum, Windows smoke test, security review, SBOM, release work;
- Catalog or Matrix modification;
- ET-060 or any later ET;
- `wheelhouse/` mutation of any kind.

If Repository evidence at execution time shows that source selection and analysis triggering cannot be completed without crossing into preview or export interaction, the executing role **SHALL narrow or stop**, not force the boundary.

## 8. Authorized files

To be finalized by the execution instruction; expected new files, none created by this Work Order itself:

| File | Action |
|---|---|
| `desktop_app/shell/main_window.py` | Modify — add the trigger control, status/state widgets, and error presentation, replacing the static placeholder |
| `desktop_app/shell/composition.py` | Modify — wire the new contracts into `main()`/`build_services()` as needed; startup-error presentation policy |
| `desktop_app/shell/` (new module, e.g. `run_controller.py` or equivalent) | Create — background-thread execution and main-thread result hand-off, factored out of `main_window.py` for headless testability |
| `tests/test_desktop_app_shell.py` | Modify — extend existing coverage for the new contracts |
| `tests/test_desktop_app_shell_run_workflow.py` (or equivalent new module) | Create — dedicated headless tests for the run/validation/error workflow |
| `tasks/ET-059-...-work-order.md` | This file |
| `tasks/ET-059-...-execution-record.md` | Create at execution time |
| `tasks/IR-063-...-review.md` | Create at execution time — session-level review |

**No `.spec`, `build/`, `dist/`, or binary artifact may be created anywhere. No Catalog, Matrix, ADR, or RCR file is authorized.**

## 9. Forbidden files

`spec/04-requirements-catalog.md`; `spec/governance/traceability-matrix.md`; every `adr/**` file; every `RCR-*` file; every pre-existing `tasks/**` document without exception (in particular every `ET-054` through `ET-058`, `GOV-008` through `GOV-011`, and `IR-048` through `IR-062` document); `pyproject.toml`; `wheelhouse/**`; `evidence/**`; `decision/**`; `committee/**`; `reports/**`; `war_pro/**`; `desktop_app/application/analysis_service.py`; `desktop_app/application/export_service.py`; `desktop_app/resource_locator.py` (all three are consumed as-is, not modified); any `.spec`, `build/`, or `dist/` path.

## 10. GUI framework boundary

Tkinter only (ADR-0012 D3, REQ-12201), unchanged. No new import of `PySide`, `PyQt`, `wxPython`, `Kivy`, `Electron`, a web framework, or `WebView` anywhere. `pyproject.toml`'s eight-package closure stays exactly eight packages — the source-selection dialog uses `tkinter.filedialog` (stdlib) and any startup-error dialog uses `tkinter.messagebox` (stdlib); no third-party dependency is introduced.

## 11. Service boundary

`AnalysisService` and `ExportService` are consumed through their existing public methods only (`AnalysisService.analyze_file`, `AnalysisService.analyze`). No new method is added to either service, no business logic (scoring, validation rules) is reimplemented in the Shell (REQ-12219), and `AnalysisService.analyze_file` remains the Desktop MVP's only orchestration/application-service call site (REQ-12220) — this Work Order adds a *caller* of that site from the UI, not a second site.

## 12. File-selection contract

- Accepts exactly one Raw Records JSON file path per run (REQ-12205 — no Evidence Set, Decision Brief, or Committee Report accepted as a substitute starting point).
- The real OS file dialog (`tkinter.filedialog.askopenfilename` or equivalent) is constructed only from a factory seam injectable at the composition/controller boundary, mirroring ET-058's `root_factory`/`window_factory` pattern, so the whole selection path is testable with no display attached.
- Selecting no file (dialog cancelled) leaves the application in its prior idle state; it does not trigger an analysis run and does not raise.

## 13. User-triggered analysis contract

- A single control (e.g. a button) becomes actionable only once a source file is selected.
- Activating it calls `AnalysisService.analyze_file` exactly once per activation, off the Tk main thread.
- No analysis runs on startup, on file selection alone, on a timer, or on any path other than this explicit user activation (no auto-analysis, preserving the ET-058 Shell's existing "no auto-analysis" property).
- Re-activation while a run is already in progress is prevented by the busy/disabled-state seam (§6.8).

## 14. Validation-error presentation contract

- A `ValueError` raised directly by `JsonFileAdapter.load` (malformed Raw Records, before any pipeline stage starts) is presented with its own message, readably, with no stage label implied.
- An `AnalysisError` raised from `AnalysisService.analyze` (a named pipeline stage failed) is presented with its own message and, where useful, the failing stage name — never re-worded, replaced, or summarized into a generic string (ADR-0012 D9, REQ-12207/12208).
- No partial or degraded result is presented as though it were a success (REQ-12207).

## 15. Startup-error presentation contract

- Replaces or supplements ET-058's `stderr`-only `report_startup_error` with a presentation visible in a windowed (console-less) build — e.g. a `tkinter.messagebox.showerror` shown before any main window would otherwise appear, or an equivalent minimal dialog.
- The enumerated `STARTUP_FAILURES` set (`ResourceError`, `ValueError`, `OSError`, `TclError`) and the fail-closed exit-code contract (`0`/`1`) established by ET-058 are preserved unless a concrete evidence-based reason requires extending the set — any such extension is disclosed, not silent.
- Discharges RB-12 (IR-060 O-10) at source level; does not itself constitute a packaged-binary verification of that behavior (that remains a later, packaging-stage concern).

## 16. Runtime-error boundary

Distinguishes, and keeps distinguished: (a) startup failures (composition/window construction, §15) from (b) run-time validation/analysis failures occurring after the window is already showing (§14). The two use different presentation surfaces and different failure-type sets; neither is collapsed into the other, and no bare `except`/`except Exception` catch-all is introduced anywhere in `desktop_app/`.

## 17. UI state contract

Deterministic states: **Idle** (no file selected, or file selected but no run in progress) → **Running** (busy, trigger disabled) → **Success** (result available; no preview rendering, per §7) or **Failure** (error message shown; return to a re-triggerable idle state). No state is skipped, and no ambiguous "maybe running" state is representable.

## 18. Threading rule

The pipeline call (`AnalysisService.analyze_file`) executes on a worker thread (Python standard `threading` module, per ADR-0012 D10, which mandates no specific library). All Tk widget access happens on the main thread only; the worker thread communicates its result or exception back via a thread-safe hand-off polled from the main loop (e.g. `queue.Queue` drained via `Tk.after`), never by calling a widget method directly from the worker thread. The window remains responsive (event loop keeps pumping, close is possible) for the run's duration.

## 19. Fail-closed rules

No new catch-all exception handler is introduced. Every failure path (startup, file selection, analysis, thread hand-off) either raises to an already-enumerated boundary or is presented as a failure — never silently discarded, never presented as a success. Consistent with ADR-0012 D9 and the existing `STARTUP_FAILURES` discipline in `desktop_app/shell/composition.py`.

## 20. Import-inertness rules

Importing any new or modified `desktop_app.shell.*` module continues to create no `Tk` root, no widget, no service, no worker thread, and to run no analysis — exactly the property ET-058 established and verified. This Work Order extends that property to any new module it introduces; it does not weaken it for existing modules.

## 21. Headless-test strategy

All new behavior is tested with the real Tk toolkit's headless-safe patterns already established by ET-058 (fake root / injected factories, no real event loop entered by a test, no real file dialog invoked by a test). The worker-thread execution path is tested by injecting a synchronous or controllable fake in place of the real threading primitive, so no test depends on wall-clock timing or a live GUI display.

## 22. Required tests

At minimum: file-selection seam (dialog cancelled vs. file chosen); trigger enabled/disabled transitions; single analysis call per activation; re-entrancy guard while running; worker-thread result hand-off reaching the main thread; validation-error presentation for a malformed Raw Records file; each of the four pipeline stages' failure presented distinctly reachable; startup-error visible-presentation path; no-auto-analysis on import and on file selection alone; no widget mutation from the worker thread (verifiable via the injected fake). Every new test module name and count is determined at execution time, not asserted here.

## 23. Static guards

Extend ET-058's AST-style static-guard pattern (already covering "Tkinter is the sole GUI toolkit" and "no `war_pro` import") to also cover: no new third-party GUI import; no direct widget mutation call from within the worker-thread execution function (by structural/textual convention, not a runtime instrumentation); no second `AnalysisService`/`ExportService` construction site introduced.

## 24. Requirement mapping

| Category | Requirements | Rationale |
|---|---|---|
| **Directly advanced (not yet satisfied — evaluated, not pre-recorded)** | REQ-12205, REQ-12206, REQ-12207, REQ-12208, REQ-12221 | File-selection seam constrains input to Raw Records JSON (12205); the user-triggered call exercises the existing unconditional four-stage sequencing (12206); stage-failure halting and human-readable presentation are newly exercised end-to-end from the UI (12207/12208); the threading/background-execution contract (§18) is squarely REQ-12221's subject matter — **this Work Order's own independent judgment departs from treating REQ-12221 as out of scope**, since a responsive-during-run window is a direct deliverable of §6.3/§18, not a byproduct |
| **Preserved (untouched, no promotion claimed)** | REQ-12201, REQ-12202, REQ-12203, REQ-12204, REQ-12213, REQ-12218, REQ-12219, REQ-12220, REQ-12222 | Toolkit, stack-reuse, no-`war_pro`, no-network, resource-resolution, no-Knowledge-Repository, no-duplicated-logic, single-call-site, and no-unauthorized-launch properties are all consumed as-is; none is modified or reclassified by this candidate |
| **Explicitly out of scope / remains unsatisfied** | REQ-12209, REQ-12210, REQ-12211, REQ-12212, REQ-12214, REQ-12215, REQ-12216, REQ-12217 | Auto-write of artifacts, overwrite confirmation, output-directory constraints, and packaging/release requirements all belong to Phase 5/6 (Report Preview and Export, PyInstaller Packaging) and are not touched |

**No requirement above may be recorded as `Satisfied`, `Verified`, or `Closed` by this Work Order — only as a candidate for advancement, to be assessed truthfully at execution time.**

## 25. Explicitly unsatisfied requirements

REQ-12209, REQ-12210, REQ-12211, REQ-12212, REQ-12214, REQ-12215, REQ-12216, REQ-12217 SHALL remain recorded as not implemented / not satisfied through and after this Work Order's execution, if executed. No record produced under this Work Order may promote any of them.

## 26. Release-boundary preservation

Every item below SHALL be preserved, unweakened, at execution time (no Catalog/Matrix edit is authorized here, so this binds any future reconciliation, not a live registry today):

| Item | Required state |
|---|---|
| Complete user workflow (selection through export) | **Not complete** — export interaction absent |
| Report preview | **Not implemented** |
| Export interaction UI | **Not implemented** |
| Packaging | **Not started** |
| Frozen binary end-to-end | **Pending** |
| SHA-256 checksum, Windows smoke test, security review, SBOM, SmartScreen disclosure | **Not produced / not performed** |
| v0.3.0 Release Gate | **Does not exist** |
| REQ-12213 | **Partially implemented** (unchanged) |
| REQ-12214..12217 | **Not implemented** (unchanged) |
| Release blocking | **Yes** |
| Desktop v0.3.0 | **Not release-ready** |

## 27. Validation commands

| # | Command | Expected (to be re-derived at execution time, not asserted here) |
|---|---|---|
| 1 | `git rev-parse --show-toplevel`, `git branch --show-current`, `git rev-parse HEAD`, `git show -s --format="%H%n%P%n%s" HEAD` | Baseline re-verified before any edit |
| 2 | `.venv\Scripts\python.exe -m pytest tests/test_desktop_app_shell.py tests/test_desktop_app_shell_startup_errors.py -q -rs` and any new ET-059 test module | All passing, counts re-executed and recorded, not copied |
| 3 | The four pre-existing non-Shell Desktop suites | Unchanged from their ET-058-era counts |
| 4 | `.venv\Scripts\python.exe -m pytest -q -rs` | Full regression; no existing test's outcome changes |
| 5 | `.venv\Scripts\python.exe -m pip check` | `No broken requirements found.` |
| 6 | `git diff --name-status` | Exactly the §8 paths; no path from §9 |
| 7 | `git diff --check` | exit 0 |
| 8 | `git grep -n "PySide\|PyQt\|wxPython\|Kivy\|Electron\|WebView\|customtkinter" -- desktop_app pyproject.toml` | Only the existing `main_window.py` docstring reference |
| 9 | `git ls-files "*.spec" "build/*" "dist/*"` | Empty |
| 10 | `git status --short` | `?? wheelhouse/` plus only the §8 paths |

## 28. Execution Record requirement

`tasks/ET-059-...-execution-record.md`, if execution is separately authorized, SHALL contain: the verified baseline before modification; the authorization source, stated explicitly and not self-authorizing; the complete changed-file list matching the commit object; a section-by-section disposition against §6–§23 of this Work Order; the requirement-state table per §24, with no range-level claim and no promotion beyond what §24 evaluates as true; re-executed validation results for every §27 command; a Deviations section covering any departure at the point it occurs; explicit statements that the Catalog, Matrix, ADR-0012, RCR-007, and every pre-existing ET/IR/GOV document were not touched; and Final Status `Complete — independent review pending` (never `Closed` from the Execution Record itself).

## 29. Session-level review requirement

`tasks/IR-063-...-review.md`, if produced, SHALL verify every §27 check and every Definition-of-Done item directly against the Repository and the commit object, re-execute the full suite rather than accept any reported count, confirm no forbidden file (§9) was touched, confirm no requirement was overclaimed, and record its own independence status truthfully (session-level, most likely, per the established precedent).

## 30. Organization-independent review requirement

Following the IR-055→IR-056, IR-057→IR-058, IR-059→IR-060, and IR-061→IR-062 precedent: if the session-level review (IR-063) is not organizationally independent, a further organization-independent review (**IR-064**) by a separate party is required before ET-059 may be recorded as Closed. **IR-064 is not authorized by this Work Order.**

## 31. Commit boundary

If executed: one commit containing exactly the authorized paths determined at execution time (§8), each staged individually — `git add -A`/`git add .` prohibited. No amend, squash, or rebase of any existing commit.

## 32. Push/Tag/Release prohibition

**No push. No tag. No GitHub Release.** `main` is ahead 15 / behind 0 of `origin/main` (`e8e906e`, tag `v0.2.0`). No push authorization exists anywhere in the Repository, and this Work Order grants none. RB-1 through RB-12 all stand; this Work Order, even if executed, discharges at most RB-12 at source level (§6.6) — it cannot discharge RB-1 (frozen binary), RB-3 (packaging), or any other packaging/release blocker.

## 33. ET-060 prohibition

**ET-060 is not authorized, not scoped, not derived, not prepared, and not started.** Nothing in this Work Order may be read as authorizing, scoping, or implying Report Preview and Export Interaction (ADR-0012 Phase K item 5), PyInstaller Packaging (item 6), or any later phase.

## 34. Stop conditions

Execution SHALL stop and report — not improvise — if any of the following occurs:

| # | Stop condition |
|---|---|
| S-1 | The baseline at execution time does not match §1 |
| S-2 | Source selection and user-triggered analysis cannot be completed without crossing into report preview or export interaction |
| S-3 | Any focused or full-regression test count differs unexpectedly, or any existing test's outcome changes |
| S-4 | A new architecture decision is required (e.g. a threading library beyond the standard library, a change to the GUI toolkit, or a change to the resource-resolution or export boundary) — raise an RCR/ADR instead of proceeding |
| S-5 | Reconciliation would require editing the Catalog, the Matrix, or any committed ET/IR/GOV document |
| S-6 | Reconciliation would require modifying `AnalysisService`, `ExportService`, or `ResourceLocator`'s existing public contract |
| S-7 | Any correction would promote REQ-12213 beyond Partially implemented, or advance REQ-12209..12217 |
| S-8 | `ET-059`, `IR-063`, or `IR-064` is found to be already claimed |
| S-9 | Any instruction is encountered to push, tag, create a Release, touch `wheelhouse/`, or begin ET-060 |

## 35. Definition of Done

1. §6's in-scope items implemented exactly, within §8's authorized paths, with no additional edit or "while I was here" change.
2. Every §27 check holds, with counts re-executed at execution time.
3. §24's requirement mapping holds with no requirement recorded beyond what is evaluated true; §25's explicitly-unsatisfied set is preserved.
4. Every statement in §26 is preserved unweakened.
5. RCR-007 and the Catalog's Normative Requirements table remain untouched (this Work Order authorizes no Catalog/Matrix edit at all — see §9).
6. Every deviation from §6–§23 is disclosed at the point it occurs.
7. The Execution Record discloses its authorization source and does not claim this Work Order self-authorized.
8. A session-level review (IR-063) is produced and states its own independence status truthfully; if session-level, ET-059 remains `Complete — independent review pending` and IR-064 is required for closure.
9. One commit, if executed. No push, no tag, no GitHub Release.
10. No ADR, RCR, GOV Work Order, Catalog edit, or Matrix edit is created by this work.

## Traceability

ET-059 (this Work Order, **Proposed — not authorized for execution**); trigger: GOV-011 closure (IR-062, organization-independent); ADR-0012 (**Accepted**, unmodified) Consequences (Phase K sequence) and **D3/D7/D9/D10/D11**; RCR-007 (**Approved**, unmodified) REQ-12201..12222, in particular REQ-12205/12206/12207/12208/12213/12220/12221; DOC-004 **v1.13.0** (Catalog, read-only, not authorized for edit here); `spec/governance/traceability-matrix.md` (GOV-001, read-only, not authorized for edit here); GOV-008 (Complete, IR-048); GOV-009 (Closed); GOV-010 (Closed, IR-057, IR-058); GOV-011 (**Closed**, IR-061 session-level, IR-062 organization-independent); ET-054 (`d6035e1`, Application Service — consumed unmodified); ET-055 (`936a61d`, IR-049, Export Service — consumed unmodified, its interaction UI deferred); ET-056 (`e524ece`, IR-050, IR-051, Resource Locator — consumed unmodified); ET-057 (**Closed**, `eece362`, IR-055, IR-056, consumer integration — consumed unmodified); ET-058 (**Closed at source level**, `fd03b4e8`, IR-059, IR-060, Desktop Shell skeleton — extended, not replaced, by this candidate); IR-060 **O-10**/**RB-12** (the startup-error visibility gap this candidate addresses at source level); IR-061 **O-1**; IR-062 (organization-independent GOV-011 closure, `88b7510f1ecc92d630a499f7c12b0017be11f998`); ET-060 (**not authorized, not scoped, not derived, not prepared, not started**); EDS-ET-001, EDS-LC-001, EDS-TRACE-001, EDS-RUNTIME-001, EDS-IR-001.
