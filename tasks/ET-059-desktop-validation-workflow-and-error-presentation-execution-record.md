# ET-059 - Desktop Validation Workflow and Error Presentation (Execution Record)

| Field | Value |
|---|---|
| Status | **Complete — independent review pending** |
| Date | 2026-07-30 |
| Work order | `tasks/ET-059-desktop-validation-workflow-and-error-presentation-work-order.md` |
| Review | `tasks/IR-063-et-059-desktop-validation-workflow-and-error-presentation-review.md` — **session-level**, not organizationally independent |
| Discharges | RB-12 (IR-060 O-10) **partially** — the window-construction-failure path gains a visible dialog; a pre-root failure remains stderr-only by design (§13) |
| Does **not** discharge | Any packaging/release blocker; RB-1, RB-3–RB-11 all stand. No report preview, export interaction, or packaging work of any kind |

## 1. Repository baseline (verified before any modification)

| Check | Observed | Expected | Result |
|---|---|---|---|
| Root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` | same | **Match** |
| Branch | `main` | `main` | **Match** |
| HEAD | `88b7510f1ecc92d630a499f7c12b0017be11f998` | same | **Match** |
| Parent | `f4feaf52d6ed1fe69919ab2c63aa1893ea8333d6` | same | **Match** |
| Subject | `docs(ir-062): close gov-011 independent review` | same | **Match** |
| `git status --short` | `?? tasks/ET-059-...-work-order.md`, `?? wheelhouse/` | same | **Match** |
| `v0.2.0^{}` / `origin/main` | both `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` | same | **Match** |
| ahead / behind | ahead 15, behind 0 | same | **Match** |
| Tag at HEAD | none | none | **Match** |

No deviation; no stop condition triggered.

## 2. Authorization source

**The Work Order was authored with Status `Proposed — not authorized for execution`** and was, by its own terms, not self-authorizing. **Execution authority for this record is the ET-059 execution instruction issued on 2026-07-30** (the prompt beginning "ET-059 — Desktop Validation Workflow and Error Presentation Execution"), which audited the Work Order against sixteen required controls (its own Phase B) and, on their all being present, declared itself the formal external execution authorization.

As with GOV-010, ET-058, and GOV-011 before it, **this authorizing instruction is not a Repository-resident artifact**: an auditor working from the Repository alone can confirm the Work Order disclaims self-authorization and that this record names an external authorization, but cannot confirm the instruction's issuance or contents from the Repository alone. This is the same structural limitation IR-058/IR-060/IR-061 recorded as **O-2**, restated here rather than glossed over.

**The Work Order's original `Proposed — not authorized for execution` Status row was not rewritten.** It remains, byte-for-byte, as authored; the executed state is recorded here and in IR-063 only, following the GOV-010/GOV-011 convention.

## 3. Scope executed

Exactly the Work Order's §6 in-scope items, within its §8 authorized-file expectations (§4 below lists the actual paths, which follow the Work Order's expectation with one addition disclosed as **D-1**): source-selection seam, user-triggered analysis, background-thread execution with main-thread delivery, deterministic UI state, validation/runtime error presentation, a visible (root-exists-only) startup fatal-error dialog, busy/disabled state, and headless tests for all of the above. **Not** executed: report preview, export interaction, packaging, any ADR/RCR/Catalog/Matrix change, or ET-060.

## 4. Architecture and existing-contract reconstruction

Read in full before any edit: ADR-0012, RCR-007, the ET-059 Work Order, ET-058's Work Order/Execution Record/IR-059/IR-060, IR-062, and every file in §5 of the Work Order. Confirmed directly from source:

- `AnalysisService.analyze_file` (`desktop_app/application/analysis_service.py`) is the Desktop MVP's single orchestration boundary (REQ-12220) — unmodified, unread-into beyond its existing public method.
- `MainWindow` did not, and does not now, duplicate the V1 pipeline: no `evidence`/`decision`/`committee`/`reports` import anywhere in `desktop_app/shell/` or the new `run_controller.py`.
- `ResourceLocator`'s sanctioned single resolution point (`resource_locator.py:69`) is unchanged; no second `parents[N]` derivation was added anywhere.
- `ExportService` is not called, imported, or referenced by any new or modified `desktop_app/shell/*.py` file (verified by `git grep --untracked` and by a direct test assertion, §12).
- Tkinter remains the only GUI toolkit; `run_controller.py` imports none.
- Import inertness is preserved: importing `run_controller.py`, the modified `main_window.py`, or the modified `composition.py` creates no `Tk` root, no widget, no service, no thread, and runs no analysis (re-verified by the full ET-058 suite, unchanged in outcome, plus new ET-059-specific tests).
- Startup fail-closed behaviour (`STARTUP_FAILURES`, the enumerated exception set) is unchanged in substance; only a second, best-effort visible-presentation layer was added around it (§13).
- All Tk widget mutation stays on the main thread (§13 below); no second error taxonomy was introduced beyond the two already-enumerated failure families (`AnalysisError`; `ValueError`/`OSError`) plus the deliberate absence of any catch-all (§9).

## 5. Files changed

| File | Action | Note |
|---|---|---|
| `desktop_app/shell/main_window.py` | **Modified** | `ShellView` (real widgets), `create_file_dialog`, `show_error_dialog` added; `MainWindow` now builds a `RunController` and wires the two buttons to it; `PLACEHOLDER_TEXT` content updated (source selection is no longer claimed absent; preview/export still are) |
| `desktop_app/shell/composition.py` | **Modified** | `main()` gained a `visible_error_reporter` parameter (default `show_error_dialog`), attempted only when a root already exists at failure time, wrapped so a failure in it cannot suppress the unconditional `stderr` signal |
| `desktop_app/shell/run_controller.py` | **Created** | `RunState`, `ViewState`, `RunController` — GUI-agnostic; imports no toolkit |
| `tests/test_desktop_app_shell.py` | **Modified** | `NEW_PRODUCTION_FILES` extended to include `run_controller.py`, so the existing resource-derivation / import-time / V1-engine-isolation static guards automatically cover it too |
| `tests/test_desktop_app_shell_validation_workflow.py` | **Created** | 34 ET-059-focused tests |
| `tasks/ET-059-...-work-order.md` | **Unchanged content, now committed** | Authored in the prior session; Status row untouched |
| `tasks/ET-059-...-execution-record.md` | **Created** | This file |
| `tasks/IR-063-...-review.md` | **Created** | Session-level review |

**No** `AnalysisService`, `ExportService`, `ResourceLocator`, `pyproject.toml`, Catalog, Matrix, ADR, RCR, or any pre-existing ET/IR/GOV document was modified.

## 6. Source-selection design

`RunController.select_source()` is the only caller of the injected `file_dialog` seam; it is never invoked at construction, at import time, or from any startup path — only in response to `ShellView.select_button`'s command, itself wired only after user activation. Cancellation (`file_dialog()` returning `None`) returns to `IDLE` with whatever source was previously selected (or none); it is not treated as an error. The production seam (`create_file_dialog`, `main_window.py`) wraps `tkinter.filedialog.askopenfilename`, filtered to `*.json` (with an "All files" fallback for user convenience — the filter is advisory; the pipeline's own `JsonFileAdapter.load` is the actual enforcement point for "Raw Records JSON" format, since a filter alone cannot verify JSON *content*). No CWD guess, no directory scan, and no drag-and-drop/recent-files/multi-select was added.

## 7. File-dialog seam

`FileDialog = Callable[[], Path | str | None]`, injected via `RunController.__init__` and, at the `MainWindow` level, via an optional `file_dialog` constructor parameter defaulting to `create_file_dialog`. Verified headless with no display: `test_file_dialog_is_not_invoked_at_construction`, `test_cancelled_selection_returns_to_idle_with_no_error`, `test_valid_selection_records_the_chosen_path`, `test_selecting_while_running_is_a_no_op`.

## 8. User-triggered analysis flow

`RunController.run_analysis()` is a no-op unless `ViewState.action_enabled` (a source is selected and no run is already in flight). On activation it publishes `RUNNING`, then starts a worker (via the injected `thread_starter`) that calls `AnalysisService.analyze_file(source_path, as_of)` **exactly once**. No `analyze`, no direct engine import, no second `ResourceLocator`, no `export` call. Verified: `test_run_analysis_calls_the_injected_service_exactly_once`, `test_repeated_click_while_running_triggers_no_second_call`, `test_run_analysis_without_a_selected_source_is_a_no_op`.

## 9. UI state model

`RunState`: `IDLE`, `SELECTING`, `RUNNING`, `SUCCESS`, `VALIDATION_ERROR`, `RUNTIME_ERROR` — a closed `Enum`, so no state outside this set is representable. `ViewState` is an **immutable, wholesale-replaced** dataclass (never patched field-by-field), so a stale error message cannot survive past the next transition by construction, not by a separate "clear" step. `select_enabled`/`action_enabled` derive deterministically from `state`/`source_path`; no impossible mixed state (e.g. "running with select enabled") is reachable. `SUCCESS` carries only an opaque `AnalysisResult` reference — `main_window.py` never reads `.morning_report_markdown`/`.evidence_set`/`.decision_brief`/`.committee_report` out of it (§17), so success never implies a rendered preview.

## 10. Validation-error presentation

A `ValueError`/`OSError` raised by `AnalysisService.analyze_file` (from `JsonFileAdapter.load`, before any pipeline stage starts) is classified `VALIDATION_ERROR`; the exception's own `str(exc)` becomes `ViewState.error_message`, shown verbatim (no traceback, no generic replacement). No fallback file is substituted, no input is modified, no export is attempted, and the UI returns to a re-triggerable state (`select_enabled`/`action_enabled` both `True`). This is a **classification**, not a second validation-rule engine: the mapping is a two-branch `except`, deterministic and tested (`test_a_value_error_is_a_validation_error`, `test_an_os_error_is_a_validation_error`).

## 11. Runtime-error boundary

Three-way distinction, exactly as Work Order §16 requires:

| Category | Handling |
|---|---|
| Known validation/input failure | `ValueError`/`OSError` from `JsonFileAdapter.load` → `VALIDATION_ERROR` state |
| Known application/runtime failure | `AnalysisError` (a named pipeline stage failed after starting) → `RUNTIME_ERROR` state |
| Unexpected programmer error | Anything else → **not caught at all** in `run_controller.py`; propagates on the worker thread exactly as it would with no controller present. Python's default `threading.excepthook` prints it, unswallowed; the view stays `RUNNING`, never reporting a false success |

No unconditional `except Exception` exists in `run_controller.py`. Verified: `test_an_analysis_error_is_a_runtime_error`, `test_an_unexpected_exception_is_not_swallowed` (asserts `pytest.raises(RuntimeError)` under the synchronous test thread-starter, and that `ViewState.state` is still `RUNNING`, never a false success).

## 12. Startup fatal-error presentation

`composition.main()` gained `visible_error_reporter: Callable[[Any, str], None] = show_error_dialog`, attempted **only when `root is not None` at the point of failure** — i.e. only a window-construction failure, never a pre-root failure (`services_factory`/`root_factory` raising). Rationale, matching the execution instruction's Phase J exactly: no live Tk instance exists before a root is created, and this function never constructs a second, unmanaged root solely to show a dialog. `error_reporter` (`stderr`) remains unconditional and fires in every case with the same message, regardless of whether the visible dialog succeeds; a failure inside `visible_error_reporter` is caught narrowly (`except Exception: pass`) at the call site in `composition.py`, not inside `show_error_dialog` itself, and does not suppress the `stderr` write or change the exit code. No dialog is shown at import time; a startup failure is never converted to exit code `0`; nothing assumes a future PyInstaller windowed build exists.

**Honest gap, disclosed rather than glossed:** the visible dialog covers only the window-construction-failure branch. A pre-root failure (missing/incomplete packaged `config/`, or the root itself failing to construct) remains `stderr`-only — by design, per Phase J, since there is no live root to host a dialog in that case and constructing one solely to report the failure is explicitly forbidden. **RB-12 (IR-060 O-10) is therefore advanced, not fully discharged.**

## 13. Threading / busy-state behaviour

A real background worker is used (`threading.Thread(daemon=True)`, the production default `thread_starter`), not merely a busy-state seam with no actual concurrency. All Tk widget mutation stays on the main thread: the worker never calls `on_state_change`/touches `ViewState` directly — it only calls the injected `after_scheduler` (production default `root.after(0, callback)`), and the *callback* (running on the main thread when Tk drains its event queue) is what actually publishes the new state. Re-entrancy is prevented by `action_enabled`/`select_enabled` both being `False` while `RUNNING`/`SELECTING`. No third-party concurrency library was introduced — only the standard `threading` module.

**REQ-12221 evidence, not assertion:** `test_default_execution_uses_a_real_background_thread_and_does_not_block` uses two `threading.Event`s (no `sleep`, no wall-clock race) to prove the calling thread returns from `run_analysis()` and observes `RUNNING` while the worker is still blocked inside the fake service — i.e. the call genuinely did not block.

**Disclosed gap:** no explicit window-close-triggered cancellation of an in-flight worker was implemented (ADR-0012 D10 names this as one example of "responsive"). The daemon thread does not prevent process exit and is not explicitly joined or cancelled on window close — a residual gap, not a correctness defect (no widget is touched by a thread that outlives the window, since delivery is only ever attempted via `after_scheduler`, which a destroyed root simply never drains). Recorded here rather than silently claimed complete; see §24 REQ-12221 status.

## 14. Import inertness

Re-verified for `run_controller.py`, the modified `main_window.py`, and the modified `composition.py`: no `Tk`/`mainloop`/`Thread` call at module level (`test_run_controller_module_creates_nothing_at_import_time`, and the pre-existing ET-058 import-inertness suite, now also parametrized over `run_controller.py` via the extended `NEW_PRODUCTION_FILES` tuple, all still passing).

## 15. No-auto-analysis

`RunController.__init__` publishes exactly one `IDLE` state and calls no `AnalysisService` method — verified against a service double whose methods raise `AssertionError` if called (`test_construction_calls_no_analysis_service_method`, `test_main_window_construction_calls_no_analysis_service_method`). `MainWindow` construction likewise runs no analysis (the full ET-058 startup suite, unchanged, continues to pass against the same "spy service that raises if called" doubles).

## 16. No-auto-export

`run_controller.py` never imports, references, or calls `ExportService` — verified both structurally (`test_run_controller_never_references_export_service`, an AST-identifier check) and by `git grep --untracked -n "ExportService" -- desktop_app/shell tests`, whose only hits are `composition.py`'s pre-existing, unmodified service-construction wiring and this record's own prose.

## 17. No-preview boundary

`main_window.py` never accesses `.morning_report_markdown`, `.evidence_set`, `.decision_brief`, or `.committee_report` on an `AnalysisResult` — verified by `test_main_window_never_reads_into_the_analysis_result_content` (AST identifier check). `ShellView` has no widget capable of rendering report content (only a status label, an error label, and a source-path label). `RunController.SUCCESS` carries the result reference opaquely; nothing unpacks it.

## 18. No-filesystem-write evidence

`test_a_run_writes_nothing_to_disk` runs a full successful analysis with `monkeypatch.chdir(tmp_path)` and asserts `list(tmp_path.iterdir()) == []` afterward. No `ExportService` call exists in the new code (§16), and the fake `AnalysisService` used elsewhere never touches disk either.

## 19. Headless test strategy

No test creates a real `Tk` root, opens a real file dialog, or enters a real event loop. `RunController` needs no Tk double at all (it imports none). The handful of `MainWindow`-level tests use the same fake-root/fake-widget pattern ET-058's own suite established (`_FakeRoot`, `_FakeContent`, `_FakeButton`, local to the new test module). The one test exercising the *real* production `threading.Thread` default (§13) uses `threading.Event` synchronization, not `sleep`, and is bounded by a `timeout` on every wait.

## 20. Focused test results (re-executed in this session)

| Suite | Result |
|---|---|
| `tests/test_desktop_app_shell_validation_workflow.py` (new) | **34 passed** |
| `tests/test_desktop_app_shell.py` | **115 passed** (was 102; +13 from `run_controller.py` joining the pre-existing `NEW_PRODUCTION_FILES`-parametrized static guards — no existing case's outcome changed) |
| `tests/test_desktop_app_shell_startup_errors.py` | **14 passed** — unchanged |
| `tests/test_desktop_app_analysis_service.py` | **11 passed** — unchanged |
| `tests/test_desktop_app_analysis_service_resource_resolution.py` | **16 passed** — unchanged |
| `tests/test_desktop_app_export_service.py` | **17 passed** — unchanged |
| `tests/test_desktop_app_resource_locator.py` | **42 passed, 1 skipped** — unchanged |

## 21. Existing Desktop regression

All six pre-existing/extended Desktop suites above: **249 passed, 1 skipped** total, with zero change in outcome for any test that existed before this Work Order (the shell suite's count increase is explained in §20, not a masked regression).

## 22. Full regression

`.venv\Scripts\python.exe -m pytest -q -rs`: **498 passed, 1 skipped, 2 warnings** (451 baseline + 34 new focused + 13 new parametrize cases in the extended shell suite = 498, by addition only). The two warnings are the same pre-existing `jsonschema.RefResolver` deprecations from `tests/test_knowledge_repository_runtime.py:7`; no new warning. The single skip is the same pre-existing symlink-escape case. `python -m pip check` → `No broken requirements found.`. `git diff --check` → exit 0.

## 23. Static boundary results

`git grep --untracked` (necessary — the new files were untracked at check time, and a tracked-only `git grep` silently omits them, which is itself worth naming as a Phase-O trap): `parents[` only at `resource_locator.py`'s sanctioned point; no `Path.cwd()`/`os.getcwd()` call; `_MEIPASS`/`sys.frozen` only in `resource_locator.py`'s existing logic and docstring cross-references; no `sys.executable`; no prohibited GUI toolkit import; `ExportService` referenced only by `composition.py`'s pre-existing, unmodified wiring; `threading` genuinely used only in `run_controller.py`; no `.spec`/`build/`/`dist/` path exists (`git ls-files` empty). The full parametrized static-guard suite (toolkit exclusivity, no `war_pro`, no network/process-launch identifiers, no V1-engine import, only `main_window.py` imports `tkinter`) automatically covers `run_controller.py` via `ALL_DESKTOP_APP_SOURCES`'s dynamic filesystem scan, and covers it via the three hardcoded-list guards too, now that `NEW_PRODUCTION_FILES` was extended (§5).

## 24. Requirement impact

| Category | Requirements | Evidence |
|---|---|---|
| **Directly advanced** | REQ-12205 | File-selection filtered to `*.json`; `JsonFileAdapter.load` (unchanged) is the actual format boundary; no pre-built Evidence Set/Decision Brief/Committee Report path exists |
| | REQ-12206 | Every user-triggered run calls `analyze_file`, which unconditionally executes all four stages; no skip path exists in the UI |
| | REQ-12207 | A failing stage halts the run; `RUNTIME_ERROR`/`VALIDATION_ERROR` never present a later stage's output |
| | REQ-12208 | The exception's own message is shown verbatim, never replaced or suppressed |
| | REQ-12221 | A real background thread is used and proven non-blocking (§13); **however, no explicit window-close cancellation was implemented** — recorded as advanced, not fully complete against ADR-0012 D10's full "responsive (repaint, allow cancellation-by-window-close)" phrasing |
| **Preserved (untouched, no promotion claimed)** | REQ-12201, REQ-12202, REQ-12203, REQ-12204, REQ-12213, REQ-12218, REQ-12219, REQ-12220, REQ-12222 | No change to toolkit exclusivity, stack reuse, no-`war_pro`, no-network, resource-resolution single point, Knowledge-Repository exclusion, no-duplicated-logic, single-call-site, or no-unauthorized-launch |
| **Explicitly unsatisfied / out of scope** | REQ-12209, REQ-12210, REQ-12211, REQ-12212, REQ-12214, REQ-12215, REQ-12216, REQ-12217 | No export interaction, no overwrite confirmation, no output-directory constraint enforcement in UI, no packaging, no checksum, no smoke test, no security review, no disclosure — none touched |

**No requirement above is recorded as Satisfied, Verified, or Closed.** REQ-12213 remains exactly `Partially implemented` (untouched by this Work Order — no `.spec`/build/binary was created).

## 25. Explicitly unsatisfied requirements

REQ-12209, REQ-12210, REQ-12211, REQ-12212, REQ-12214, REQ-12215, REQ-12216, REQ-12217 remain not implemented / not satisfied after this execution. No record produced under this Work Order promotes any of them.

## 26. Deviations

| # | Deviation | Disclosure |
|---|---|---|
| **D-1** | The Work Order anticipated authorized files including possibly `desktop_app/shell/composition.py` for "wiring" only; execution also added a new `visible_error_reporter` parameter and its root-exists-only gating logic to `composition.main()`, which is a startup-boundary change beyond pure UI wiring. Justified: this is precisely §6.6/§15 of the Work Order (visible startup-fatal-error presentation), which necessarily touches the function that decides *when* a root exists at failure time — no forbidden file (§9 of the Work Order) was touched | §12 here |
| **D-2** | `PLACEHOLDER_TEXT`'s content was changed (source-selection is no longer described as absent) while its symbol name was kept for import compatibility with the existing `test_desktop_app_shell.py` import statement — a deliberate minimal-diff choice, not an oversight | §5, §9 (Work Order) |
| **D-3** | REQ-12221 is recorded as "directly advanced," not "implemented," because window-close cancellation of an in-flight worker was not built — an honest scope boundary within an already-large Work Order, not a silently dropped requirement | §13, §24 |
| **D-4** | `git grep` without `--untracked` silently omits newly created files not yet staged; this was discovered mid-Phase-O and every static-guard check in §23 was re-run with `--untracked` before being trusted | §23 |

None of the four widened scope beyond the Work Order, weakened a control, touched a forbidden file, or promoted a requirement beyond what §24 evaluates as true.

## 27. Release blockers

| ID | State after ET-059 |
|---|---|
| **RB-1** — frozen binary end-to-end unproven | **Standing** — untouched |
| **RB-2** — no Desktop Shell, GUI, or entry point | **Unaffected by this Work Order** (already advanced at source level by ET-058) |
| **RB-3** through **RB-9, RB-11** | **Standing** — no packaging, checksum, smoke test, security review, SBOM, disclosure, Release Gate, or push/tag/Release work was performed |
| **RB-10** — REQ-12214..REQ-12217 not implemented | **Standing** |
| **RB-12** — no GUI-visible fatal-error surface (IR-060 O-10) | **Advanced, not discharged** — the window-construction-failure path now has a visible dialog; the pre-root-failure path remains `stderr`-only by design (§12) |

**Desktop v0.3.0 remains not release-ready.**

## 28. Final status

```
Complete — independent review pending
```

ET-059 is **not Closed**. All work stayed inside the Work Order's in-scope boundary (§6); no report preview, export interaction, packaging, `.spec`, binary, checksum, smoke test, security review, SBOM, release work, Catalog/Matrix edit, ADR/RCR edit, or ET-060 artifact was created or authorized. The full suite is 498 passed / 1 skipped / 2 warnings, with every pre-existing test's outcome unchanged. Closure requires a session-level review (IR-063, produced below) and, since that review cannot be organizationally independent of this same session, a further organization-independent review (**IR-064**, not authorized here) before ET-059 may be recorded as Closed.

**No push, no tag, no GitHub Release. `wheelhouse/` untouched. ET-060 not authorized, not scoped, not derived, and not started.**

## Traceability

ET-059 (this record); ET-059 Work Order (**Proposed — not authorized for execution**, unedited); IR-063 (**session-level** review, planned); IR-064 (required for organization-independent closure — **not authorized here**); trigger: GOV-011 closure (IR-062, organization-independent, `88b7510f`); ADR-0012 (**Accepted**, unmodified) **D3/D7/D9/D10/D11** and Phase K item 4; RCR-007 (**Approved**, unmodified) REQ-12201..12222; DOC-004 **v1.13.0** (Catalog, **not modified by this Work Order**); `spec/governance/traceability-matrix.md` (GOV-001, **not modified by this Work Order**); GOV-008 (Complete); GOV-009 (Closed); GOV-010 (Closed); GOV-011 (**Closed**, IR-061, IR-062); ET-054 (`d6035e1`, Application Service — unmodified); ET-055 (`936a61d`, Export Service — unmodified, not called by this work); ET-056 (`e524ece`, Resource Locator — unmodified); ET-057 (**Closed**, `eece362`, consumer integration — unmodified); ET-058 (**Closed at source level**, `fd03b4e8`, Desktop Shell skeleton — extended, not replaced); IR-060 **O-10**/**RB-12** (advanced, not discharged, §12/§27); ET-060 (**not authorized, not scoped, not derived, not prepared, not started**); EDS-ET-001, EDS-LC-001, EDS-TRACE-001, EDS-RUNTIME-001, EDS-IR-001.
