# IR-063 - ET-059 Desktop Validation Workflow and Error Presentation Review

| Field | Value |
|---|---|
| Status | **Approved with Observation** |
| Date | 2026-07-30 |
| Scope | Review of ET-059: the Work Order, the Execution Record, the diff against HEAD, and re-executed tests |
| Review independence | **Session-level review only.** Produced in the same working session, by the same agent, that authored the ET-059 Work Order and performed this execution. Every claim below was re-verified against files, `git` output, and re-executed tests — but this is **not** organizational independence, and this document does not claim it |

## Independence limitation — read before relying on this review

```
Session-level review only
```

**The ET-059 Work Order §30 requires a further organization-independent review for closure if this one is session-level. It is.** The next independent review identifier is **IR-064**, for which no document exists (`git grep`/`git ls-files "tasks/IR-064*"` → empty). Until IR-064 exists, ET-059's status is `Complete — independent review pending`, never `Closed`. Precedents: IR-055→IR-056, IR-057→IR-058, IR-059→IR-060, IR-061→IR-062.

## 1. Baseline

Re-verified: root, branch `main`, HEAD at execution start `88b7510f1ecc92d630a499f7c12b0017be11f998`, parent `f4feaf52d6ed1fe69919ab2c63aa1893ea8333d6`, subject `docs(ir-062): close gov-011 independent review`, working tree `?? tasks/ET-059-...-work-order.md`, `?? wheelhouse/`, `v0.2.0^{}`/`origin/main` both `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`, ahead 15/behind 0, no tag. **All match.**

## 2. Authorization

| Check | Result |
|---|---|
| Work Order authored `Proposed — not authorized for execution` | **Pass** — and its Status row was not edited |
| Authorization source recorded and external | **Pass** — Execution Record §2 names the 2026-07-30 execution instruction, disclosed as not Repository-verifiable |
| Sixteen Work Order controls present (per the execution instruction's own Phase B) | **Pass** — verified against the 268-line Work Order itself: identifier ET-059, title matches, Status Proposed, scope matches (source selection / user-triggered analysis / AnalysisService invocation / deterministic UI states / validation-runtime error presentation / startup fatal-error strategy / busy-disabled state / main-thread-safe updates / headless tests), out-of-scope list matches (preview/export/packaging/.spec/binary/frozen-binary-verification/smoke-test/security/SBOM/release), Tkinter-only, no new dependency, no Catalog/Matrix edit, no normative-requirement edit, no ET-060, REQ-12213 stays Partial, REQ-12214..12217 stay Not implemented, Execution Record required, session-level review required, further organization-independent review required, original Proposed status not retroactively rewritten |

## 3. Commit scope (pre-commit staging plan verified against the diff)

`git status --short` before staging shows exactly: `M desktop_app/shell/composition.py`, `M desktop_app/shell/main_window.py`, `M tests/test_desktop_app_shell.py`, `?? desktop_app/shell/run_controller.py`, `?? tasks/ET-059-...-execution-record.md`, `?? tasks/ET-059-...-work-order.md` (pre-existing untracked), `?? tests/test_desktop_app_shell_validation_workflow.py`, `?? tasks/IR-063-...-review.md`, `?? wheelhouse/`.

| Exclusion | Verification | Result |
|---|---|---|
| No Catalog/Matrix edit | `git diff --name-only -- spec` → empty | **Pass** |
| No ADR/RCR edit | `git diff --name-only -- adr tasks/RCR-007*.md` → empty | **Pass** |
| No `AnalysisService`/`ExportService`/`ResourceLocator` edit | `git diff --name-only -- desktop_app/application desktop_app/resource_locator.py` → empty | **Pass** |
| No `pyproject.toml` edit | `git diff --name-only -- pyproject.toml` → empty | **Pass** |
| No packaging artifact | `git ls-files "*.spec" "build/*" "dist/*"` → empty | **Pass** |
| No ET-060 artifact | no such file exists | **Pass** |
| No pre-existing ET/IR/GOV document edited | `git diff --name-only -- tasks` shows only the three new/pre-existing-untracked ET-059/IR-063 paths | **Pass** |
| `wheelhouse/` | not staged, remains `??` | **Pass** |

## 4. Work Order compliance

All of Work Order §6 (in scope) executed; §7 (out of scope) respected — no preview, export interaction, packaging, or `.spec`/binary/checksum/smoke-test/security/SBOM/release work exists anywhere in the diff. §9 (forbidden files) respected. §10–§23 contracts (GUI boundary, service boundary, file-selection/analysis/validation/runtime/startup-error/UI-state/threading/fail-closed/import-inertness/headless-test contracts) verified against the actual diff and tests, item by item, in §6–§23 of the Execution Record — independently spot-checked here by re-reading `run_controller.py` and the modified sections of `main_window.py`/`composition.py` directly, not accepted from the Execution Record's prose alone.

## 5. Tkinter boundary

`run_controller.py` imports no `tkinter`; only `main_window.py` does (unchanged property, re-verified by the existing `test_only_the_window_module_imports_the_gui_toolkit`, which is dynamic over `ALL_DESKTOP_APP_SOURCES` and therefore automatically covers the new file). **Pass.**

## 6. Source-selection behaviour

Verified by direct code read: `RunController.select_source` is the sole caller of `file_dialog`; the dialog is never called at construction (confirmed by `test_construction_calls_no_analysis_service_method`'s sibling, `test_file_dialog_is_not_invoked_at_construction`, re-executed and passing). Cancellation returns to `IDLE` without an error. **Pass.**

## 7. Analysis trigger / service identity

`run_analysis()` calls `AnalysisService.analyze_file` exactly once per activation, on the exact injected instance (`test_run_analysis_uses_the_exact_injected_instance`, re-executed). No second orchestration path exists — `run_controller.py` imports no V1 engine and no second `AnalysisService`/`ResourceLocator` is constructed anywhere in the diff (`git grep --untracked` re-run independently, confirms only `composition.py`'s pre-existing single construction site). **Pass.**

## 8. No-auto-analysis / no-auto-export

Re-verified independently: `RunController.__init__` calls no service method (spy-based test, re-executed); `run_controller.py` contains no `ExportService` reference at all (AST check re-executed; `git grep --untracked` corroborates). **Pass.**

## 9. UI state transitions / repeated-click prevention

`RunState` is a closed six-member enum; `ViewState` is frozen and always replaced wholesale. Re-executed: `test_running_state_disables_select_and_run`, `test_repeated_click_while_running_triggers_no_second_call` (asserts exactly one thread started despite three `run_analysis()` calls), `test_selecting_while_running_is_a_no_op`. **Pass — no impossible mixed state observed, and re-entrancy is genuinely blocked, not merely documented.**

## 10. Validation / runtime / unexpected-exception handling

Re-executed: `test_a_value_error_is_a_validation_error`, `test_an_os_error_is_a_validation_error`, `test_an_analysis_error_is_a_runtime_error`, `test_an_unexpected_exception_is_not_swallowed`. Direct source read of `run_controller.py` confirms exactly two `except` clauses in the worker (`AnalysisError`; `(ValueError, OSError)`) and no third, catch-all clause — matching the Execution Record's §11 claim precisely, not merely trusting it. **Pass.**

## 11. Startup error presentation

Re-read `composition.py`'s modified `main()` directly. Confirmed the root-exists gating: `visible_error_reporter` is invoked inside `if root is not None:`, before `root.destroy()`, wrapped in its own `try/except Exception: pass`; `error_reporter` (`stderr`) remains unconditional, called after, with the same `message` variable — so the reported text cannot diverge between the two paths. Re-executed: `test_visible_error_reporter_is_not_called_before_a_root_exists`, `test_visible_error_reporter_is_called_once_when_the_root_already_exists`, `test_a_failing_visible_error_reporter_does_not_prevent_the_stderr_signal`. All fourteen pre-existing ET-058 startup-error tests still pass unchanged, none of them needing to know about the new parameter (all pass `error_reporter=...` explicitly and never assert on `visible_error_reporter`'s absence). **Pass**, with the Execution Record's own honestly-disclosed gap (pre-root failures remain `stderr`-only) confirmed accurate rather than glossed — this reviewer independently confirms that gap is real, not overstated caution: `services_factory`/`root_factory` failures genuinely reach no dialog code path at all.

## 12. Main-thread UI rule

Re-read `run_controller.py`'s worker function: it calls `self._deliver(...)`, i.e. `self._after_scheduler(...)`, and **never** calls `self._on_state_change`/`self._publish` directly from inside `worker()`. `test_result_delivery_goes_through_the_after_scheduler_not_directly` independently proves this by using a *recording, non-executing* `after_scheduler` and asserting the view stays `RUNNING` until the recorded callback is manually invoked. **Pass — the main-thread contract is structurally enforced, not just documented.**

## 13. Busy-state behaviour

`select_enabled`/`action_enabled` are both `False` exactly during `SELECTING`/`RUNNING`, re-verified against the `ViewState` property implementations directly (not merely the tests). **Pass.**

## 14. Import inertness

Re-executed the full ET-058 import-inertness test group (now also covering `run_controller.py` via the extended `NEW_PRODUCTION_FILES` tuple) plus the new `test_run_controller_module_creates_nothing_at_import_time`. **Pass — no regression, and the new file is genuinely covered, not merely assumed covered** (confirmed by reading the extended tuple in `test_desktop_app_shell.py` directly).

## 15. No preview

`test_main_window_never_reads_into_the_analysis_result_content` re-executed; independently confirmed by reading `main_window.py`'s full text for any of the four `AnalysisResult` field names — none appear outside this review's and the Execution Record's own prose. `ShellView` has no widget capable of displaying report content. **Pass.**

## 16. No filesystem writes

`test_a_run_writes_nothing_to_disk` re-executed. Independently confirmed no `ExportService`/`open(`/`Path.write` call exists in `run_controller.py` or the modified `main_window.py` sections (`git grep --untracked -n "ExportService\|write_text\|write_bytes" -- desktop_app/shell` → no hit). **Pass.**

## 17. Test adequacy

34 new focused tests span every one of Work Order §22's minimum areas (file-selection cancel/select, single invocation, no-auto-analysis, no-auto-export, running-state disable, success, validation error, runtime error, unexpected-exception non-swallowing, startup-error visibility strategy, no preview, no filesystem writes, service-identity injection, main-thread delivery, REQ-12221 background-execution evidence) plus MainWindow-level wiring tests. No test depends on `sleep`, a real display, or a screenshot; the one test exercising the real `threading.Thread` default uses bounded `threading.Event.wait(timeout=...)` calls, not an unbounded wait or a fixed sleep. **Pass.**

## 18. Static guards

Independently re-run, with `--untracked` (the Execution Record's own **D-4** disclosure — that a plain `git grep` silently omits new, unstaged files — is verified accurate: a first, tracked-only re-run by this reviewer reproduced the same blind spot before switching to `--untracked`). `parents[` only at the sanctioned point; no `Path.cwd()`/`os.getcwd()`/`sys.executable`; `_MEIPASS`/`sys.frozen` only in `resource_locator.py`'s existing logic and cross-referencing docstrings; no prohibited GUI toolkit; `ExportService` referenced only by `composition.py`'s pre-existing wiring; `threading` genuinely used only in `run_controller.py`; `git ls-files "*.spec" "build/*" "dist/*"` empty. **Pass.**

## 19. Regression counts

Re-executed independently, matching the Execution Record exactly:

| Suite | Recorded | **Re-executed** |
|---|---|---|
| `test_desktop_app_shell_validation_workflow.py` | 34 passed | **34 passed** |
| `test_desktop_app_shell.py` | 115 passed | **115 passed** |
| `test_desktop_app_shell_startup_errors.py` | 14 passed | **14 passed** |
| `test_desktop_app_analysis_service.py` | 11 passed | **11 passed** |
| `test_desktop_app_analysis_service_resource_resolution.py` | 16 passed | **16 passed** |
| `test_desktop_app_export_service.py` | 17 passed | **17 passed** |
| `test_desktop_app_resource_locator.py` | 42 passed, 1 skipped | **42 passed, 1 skipped** |
| Full regression | 498 passed, 1 skipped, 2 warnings | **498 passed, 1 skipped, 2 warnings** |
| `pip check` | clean | **`No broken requirements found.`** |
| `git diff --check` | exit 0 | **exit 0** |

**The shell suite's +13 is explained** (§20 of the Execution Record) and independently confirmed to come from parametrization width alone (`NEW_PRODUCTION_FILES` gaining one entry, multiplied across the pre-existing identifier/resource/engine-import guards), not from any weakened assertion. **Pass.**

## 20. Requirement-state accuracy

Cross-checked Execution Record §24 against RCR-007's normative text directly (re-read, not assumed): REQ-12205/12206/12207/12208 advancement claims match what the code actually does; REQ-12221's **"directly advanced, not implemented"** framing is verified accurate — the code demonstrably uses a real background thread with proven non-blocking behaviour (§13 above), but genuinely has no window-close cancellation wired, so the more conservative label is the correct one, not an understatement chosen for safety alone. REQ-12213 untouched (no `.spec`/build/binary exists — `git ls-files` re-confirmed empty). REQ-12214..12217 untouched. **Pass.**

## 21. Release-boundary preservation

RB-1, RB-3–RB-11 all confirmed standing; RB-12 confirmed **advanced, not discharged**, with the specific remaining gap (pre-root failures) independently re-verified in §11 above, not merely repeated from the Execution Record. **Pass.**

## 22. ET-060 prohibition

No `tasks/ET-060*` file exists; nothing in the diff scopes, derives, or prepares report-preview, export-interaction, or packaging work. **Pass.**

## 23. No push / tag / Release

Not performed. `main` remains ahead of `origin/main`'s `v0.2.0` tag with no push authorization granted anywhere. **Pass.**

## 24. Findings

**Blocking findings:** None. **Defects:** None. **Conditions:** None.

**Non-blocking observations:**

| ID | Observation |
|---|---|
| **O-1** | **Independence limitation.** This review is session-level: the same agent authored the Work Order, performed the execution, and wrote this review. **IR-064** is required before ET-059 may be recorded as Closed |
| **O-2** | **RB-12 is only partially discharged** — a pre-root startup failure remains `stderr`-only. This is a disclosed, deliberate design choice (Phase J's own instruction), not an oversight, but a future packaging-stage ET should confirm whether a windowed (console-less) build needs a different pre-root failure story (e.g. a minimal bootstrap dialog before `ResourceLocator` runs) |
| **O-3** | **REQ-12221 has no window-close cancellation.** The daemon worker thread is not explicitly joined or cancelled when the window closes mid-run. No correctness defect follows (delivery only ever reaches a live `after_scheduler`), but this is worth tracking as the natural companion of any future stage that adds a "Cancel" affordance |
| **O-4** | **The file-selection filter is advisory, not enforced.** `RAW_RECORDS_FILETYPES` includes an "All files" option; the actual Raw-Records-format enforcement is `JsonFileAdapter.load`'s own parsing, which is correct and sufficient, but a user could still pick an arbitrary `.txt` file via "All files" and see a validation error rather than being prevented from choosing it in the first place. Cosmetic, not a boundary violation |
| **O-5** | **`ShellView`'s own `ttk` statements are not directly covered by the automated suite**, the same category of gap ET-058's `build_placeholder_content` already disclosed (IR-060 O-3) — real widget construction and layout require a live display. `RunController`, which holds the actual branching logic, is fully covered |

## 25. Decision

```
Approved with Observation
```

ET-059 implemented exactly its authorized scope: a source-selection seam, a user-triggered analysis trigger calling the existing single orchestration site, a real background-thread execution model with a proven non-blocking main thread, a closed six-state UI model, validation/runtime error classification with no catch-all, a root-exists-only visible startup-error dialog layered on top of the unconditional `stderr` signal, and 34 new headless tests plus an extension of three existing static guards to cover the new production file. No report preview, export interaction, packaging, Catalog/Matrix, ADR/RCR, or ET-060 artifact was touched. The full regression suite is 498 passed / 1 skipped / 2 pre-existing warnings, with every pre-existing test's outcome unchanged and the +13/+34 increases fully explained. Five observations are recorded; none is blocking. The one that matters for closure is O-1.

| Assessment | Verdict |
|---|---|
| Authorization compliance | **Pass** |
| Scope confinement | **Pass** |
| Tkinter boundary | **Pass** |
| Source-selection / analysis-trigger contracts | **Pass** |
| No-auto-analysis / no-auto-export | **Pass** |
| UI state / repeated-click prevention | **Pass** |
| Validation / runtime / unexpected-exception handling | **Pass** |
| Startup error presentation | **Pass** |
| Main-thread UI rule | **Pass** |
| Import inertness | **Pass** |
| No preview / no filesystem writes | **Pass** |
| Test adequacy | **Pass** |
| Static guards | **Pass** |
| Regression counts | **Pass** |
| Requirement-state accuracy | **Pass** |
| Release-boundary preservation | **Pass** |
| No ET-060 | **Pass** |
| No push / tag / Release | **Pass** |
| Organization-independent review | **Not satisfied** — see O-1 |

## 26. Status statements

| Item | Status |
|---|---|
| ET-059 | **Complete — independent review pending.** Not Closed |
| REQ-12213 | **Partially implemented** — unchanged |
| REQ-12221 | **Directly advanced** — real background execution, no window-close cancellation |
| REQ-12214..REQ-12217 | **Not implemented** |
| ET-058 | **Closed at source level** (unchanged) |
| GOV-011 | **Closed** (unchanged) |
| ET-060 | **Not authorized, not scoped, not derived, not started** |
| Desktop v0.3.0 release | **Not ready** — RB-1, RB-3–RB-11 standing; RB-12 advanced, not discharged |
| Push / Tag / GitHub Release | **Not ready** — not performed |

## 27. Required follow-up

| ID | Item | Owner |
|---|---|---|
| **F-1** | **IR-064** — organization-independent review of ET-059, required to close it (O-1) | A separate reviewer |
| **F-2** | RB-12's remaining pre-root-failure gap (O-2) | A future packaging-stage ET |
| **F-3** | Window-close cancellation for REQ-12221 (O-3) | A future ET, likely alongside export interaction or packaging |
| **F-4** | `ShellView`'s uncovered `ttk` statements (O-5) | Whichever future stage next touches the widget tree |

## Traceability

IR-063 (this review, **session-level, not organizationally independent**); IR-064 (required for organization-independent closure — **not authorized here**); ET-059 Work Order (**Proposed — not authorized for execution**, unedited) and ET-059 Execution Record (**Complete — independent review pending**), both treated as objects under review; trigger: GOV-011 closure (IR-062); ADR-0012 (**Accepted**, unmodified) **D3/D7/D9/D10/D11**; RCR-007 (**Approved**, unmodified) REQ-12201..12222; DOC-004 **v1.13.0** (Catalog, **not modified**); `spec/governance/traceability-matrix.md` (GOV-001, **not modified**); GOV-011 (**Closed**, IR-061, IR-062); ET-058 (**Closed at source level**, `fd03b4e8`) — production modules unmodified; ET-060 (**not authorized, not scoped, not derived, not prepared, not started**).
