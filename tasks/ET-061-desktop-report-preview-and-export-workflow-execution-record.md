# ET-061 - Desktop Report Preview and Export Workflow (Execution Record)

| Field | Value |
|---|---|
| Status | **Complete — independent review pending** |
| Date | 2026-07-30 |
| Type | Engineering Implementation |
| Discharges | ET-060's Suggested Successor ET |

## 1. Files changed

| File | Action | Notes |
|---|---|---|
| `desktop_app/shell/run_controller.py` | Modified | Added `ExportState` enum; extended `ViewState` with `export_state`/`output_directory`/`export_result`/`export_error_message` and their derived properties (`preview_visible`, `report_preview_text`, `export_enabled`, `export_status_text`, `export_error_visible`, `open_output_enabled`); added `RunController.export()`, `_run_export()`, `open_output()`; extended constructor with `export_service`, `directory_dialog`, `confirm_overwrite`, `open_output` |
| `desktop_app/shell/main_window.py` | Modified | Added `create_directory_dialog`, `confirm_overwrite_dialog`, `open_output_folder` production seams; extended `ShellView` with a preview `Text` widget, export/open-output buttons, export status/error labels; extended `MainWindow` construction and wiring; updated `PLACEHOLDER_TEXT` and module/class docstrings to stay truthful about the new scope |
| `desktop_app/shell/composition.py` | **Untouched** | `build_services()` already constructed `ExportService()`; no change was needed — confirmed by empty diff |
| `desktop_app/application/*.py`, `desktop_app/resource_locator.py` | **Untouched** | Confirmed by empty diff — `AnalysisService`, `ExportService`, `ResourceLocator` all unmodified |
| `tests/test_desktop_app_shell_validation_workflow.py` | Modified | 34 → 63 focused cases (+29): new `_RecordingExportService` fake; updated `_controller()` helper and one direct `RunController(...)` construction to supply the new required export seams (all ~30 pre-existing call sites needed no change, since the helper absorbs the new parameters via defaults); replaced the now-inapplicable `test_run_controller_never_references_export_service` with two correctly-scoped guards; renamed and clarified (assertion unchanged) `test_main_window_never_reads_into_the_analysis_result_content` → `test_main_window_never_reads_analysis_result_fields_directly`; added the full Preview/Export/Cancel/Overwrite/Open-Output/Error/Static-Guard/Architecture-Boundary coverage (§ Testing) |
| `tests/test_desktop_app_shell.py` | Modified (one test) | `test_no_desktop_module_launches_an_external_program` narrowed from a blanket `startfile` prohibition to allow exactly one disclosed exception (`main_window.py`, ADR-0012 D11); `Popen`/`system`/`spawnl`/`execv` remain prohibited everywhere including `main_window.py`; no other test in this file needed a change (`ApplicationServices(analysis=..., export=None/"e"/object())` call sites remain valid unmodified, since `RunController` never calls `export_service` at construction time) |
| `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md`, `adr/**`, `pyproject.toml`, `desktop_app/resource_locator.py` | **Not touched** | Verified by `git diff --name-only` restricted to these paths: empty |

## 2. Workflow implemented

`Validation → Report Preview → Export → Overwrite Confirmation → Explicit Open Output Action`, entirely through `RunController`/`MainWindow` (the Desktop Shell):

1. **Report Preview** — `ViewState.report_preview_text` exposes the completed run's `morning_report_markdown` once `state == SUCCESS`; `MainWindow`'s `ShellView` renders it into a read-only `tk.Text` widget. `main_window.py` never references a raw `AnalysisResult` field name (`morning_report_markdown`/`evidence_set`/`decision_brief`/`committee_report`) — it reads only `ViewState.report_preview_text`, preserving the presentation layer's existing ignorance of `AnalysisResult`'s shape.
2. **Export** — `RunController.export()` opens the injected `directory_dialog`; a cancelled selection returns silently to `ExportState.NOT_STARTED`. It reads (never writes) the target directory to check whether any of `ExportService`'s own four fixed filenames already exist there.
3. **Overwrite Confirmation** (ADR-0012 D8) — if any of the four fixed target files already exists, `ExportState.CONFIRMING_OVERWRITE` is published and the injected `confirm_overwrite` seam is asked, with the exact conflicting paths; declining returns to `NOT_STARTED` with **zero** bytes written and the pre-existing file(s) left byte-for-byte unchanged; confirming proceeds to `_run_export(..., overwrite=True)`.
4. **The actual write** is always `ExportService.export(...)` — `RunController` never opens a file for writing; its own filesystem touch is `Path.exists()` only.
5. **Explicit Open Output Action** (ADR-0012 D11) — `RunController.open_output()` is enabled only once `ExportState.EXPORTED`, and calls the injected `open_output` seam (production: `os.startfile`, confined to `main_window.py`'s `open_output_folder` alone) with the just-exported directory — never automatically, never before an export has actually completed.

**Design decision — export runs synchronously, not threaded**: ADR-0012 D10 requires only the four-stage analysis pipeline call to run off the Tk main thread; writing four already-computed artifacts to a local directory is a small, fast operation, not a scoring computation. Reusing the `thread_starter`/`after_scheduler` machinery for export would add a second concurrency path for no disclosed requirement. This is a scoping decision, not a gap — recorded here for a reviewer to assess, not hidden.

## 3. Requirements — evidence found (not a Catalog edit; Catalog and Matrix untouched by this ET)

| Requirement | Evidence this ET adds | Not claimed |
|---|---|---|
| REQ-12209/12211 (automatic four-artifact output; real-directory-only output) | `ExportService`'s already-implemented write-side mechanics now have a real caller (`RunController.export`/`_run_export`), exercised by `test_export_with_no_conflicts_calls_export_service_with_overwrite_false` and `test_a_successful_export_writes_exactly_the_four_fixed_artifacts` (the latter against the *real* `ExportService`, not a fake) | Not a release or binary claim; no packaging evidence added |
| REQ-12210 (overwrite confirmation) | User-confirmation surface now exists and is exercised (`test_existing_target_file_triggers_confirm_overwrite_with_the_conflicting_path`, `test_confirmed_overwrite_calls_export_service_with_overwrite_true`, `test_declining_the_overwrite_confirmation_returns_to_not_started_with_no_export_call`) | Not claimed end-to-end/binary-verified — source-level only, same evidence class as ET-057/058/059 |
| REQ-12212 | An explicit "open output folder" action now exists and is test-guarded to fire only after a completed export, only on direct user action, never automatically | Only one such action was implemented (open the output folder); no "open report" variant was added — kept to the narrowest interpretation satisfying ADR-0012 D11's own example |
| REQ-12213, REQ-12214..12217 | **Unchanged** — no `.spec`, build, binary, checksum, smoke test, or offline security review exists; this ET does not touch packaging/release | — |
| REQ-12218 (no Knowledge Repository/TWSE/network claim), REQ-12201..12204/12219/12220/12222 | **Unchanged**, re-verified not regressed by the new code (no `war_pro` import, no network import, single `AnalysisService`/`ExportService` orchestration/export site, no unauthorized launch outside the one disclosed exception) | — |

This table is evidence for a future GOV reconciliation (a "GOV-013," following the GOV-009..GOV-012 precedent) to independently re-derive and register in the Catalog/Matrix — **it is not itself a Requirement-state promotion**, since this ET is expressly forbidden from touching either registry.

## 4. Testing

Full new/changed-behavior coverage lives in `tests/test_desktop_app_shell_validation_workflow.py`'s new "ET-061: Report Preview and Export Workflow" section (29 new cases) plus one narrowed guard in `tests/test_desktop_app_shell.py`:

| Required category | Representative test(s) |
|---|---|
| Preview Flow | `test_view_state_report_preview_text_reads_the_completed_result`, `test_view_state_report_preview_text_is_empty_before_success`, `test_main_window_never_reads_analysis_result_fields_directly` |
| Export Flow | `test_export_with_no_conflicts_calls_export_service_with_overwrite_false`, `test_export_transitions_through_selecting_then_exporting_then_exported`, `test_export_populates_output_directory_and_export_result_on_success`, `test_export_uses_the_exact_injected_export_service_instance`, `test_export_enabled_is_false_only_while_a_directory_or_confirmation_prompt_is_pending` |
| Cancel Flow | `test_cancelling_the_directory_dialog_returns_to_not_started_with_no_export_call`, `test_declining_the_overwrite_confirmation_returns_to_not_started_with_no_export_call` |
| Overwrite Confirmation | `test_existing_target_file_triggers_confirm_overwrite_with_the_conflicting_path`, `test_confirmed_overwrite_calls_export_service_with_overwrite_true`, `test_no_conflict_never_invokes_confirm_overwrite` |
| Open Output Action | `test_open_output_is_a_no_op_before_export_completes`, `test_open_output_calls_the_injected_seam_with_the_exported_directory`, `test_open_output_is_never_invoked_by_export_itself` |
| Error Flow | `test_export_error_transitions_to_the_error_state_with_the_original_message`, `test_an_unexpected_exception_during_export_is_not_swallowed`, `test_retry_after_an_export_error_can_succeed` |
| Static Guards | `test_run_controller_constructs_no_second_export_or_analysis_service`, `test_run_controller_imports_export_service_but_never_resource_locator`, `test_run_controller_still_imports_no_gui_toolkit`, `test_startfile_appears_only_in_main_window_open_output_folder` (AST-based, not text-based), narrowed `test_no_desktop_module_launches_an_external_program` |
| Architecture Boundary | `test_a_plain_analysis_run_never_calls_export`, `test_export_conflict_check_never_writes_a_file_of_its_own`, `test_export_flow_never_calls_analyze_file`, `test_a_successful_export_writes_exactly_the_four_fixed_artifacts` (real `ExportService`, proving no re-implementation), `test_main_window_wires_the_export_and_open_output_buttons_to_the_controller` |

Additionally, a headless end-to-end smoke run (fake `Tk` root/widgets, **real** `AnalysisService`/`ExportService`, the repository's own `examples/2330_v2_input.json` fixture) was executed outside the committed test suite as an extra sanity check: select → run → SUCCESS → preview text populated → export → `EXPORTED` with all four fixed files written → re-export (overwrite path) → `open_output` invoked with the correct directory. Not committed as a test (redundant with the committed suite above); recorded here for transparency.

## 5. Architecture Boundary Check

| Constraint | Status |
|---|---|
| `AnalysisService` sole analysis orchestration | Held — `run_controller.py` still calls `analyze_file` exactly once per run; `export()` never calls it (`test_export_flow_never_calls_analyze_file`) |
| `ExportService` sole export boundary | Held — the only write path is `ExportService.export(...)`; `RunController`'s own filesystem touch is read-only `Path.exists()` (`test_export_conflict_check_never_writes_a_file_of_its_own`) |
| No second Export mechanism | Held — no file-write call (`open(...,"w")`, `json.dump`, etc.) exists in `run_controller.py`/`main_window.py` outside the delegated `ExportService` call |
| No Analysis Pipeline duplication | Held — no `evidence`/`decision`/`committee`/`reports` import or engine class reference added (pre-existing static guard `test_shell_code_imports_no_v1_engine_directly`, parametrized over the same file set, re-passed unmodified) |
| `ResourceLocator` unmodified | Held — file untouched; no new `ResourceLocator()` construction added (pre-existing `test_new_production_code_holds_no_resource_derivation` re-passed unmodified) |
| ADR-0012 not broken | Held — D1 (V1-stack-only, unchanged), D2 (unchanged), D3 (Tkinter-only; `main_window.py` remains the sole `tkinter` importer, pre-existing `test_only_the_window_module_imports_the_gui_toolkit` re-passed unmodified), D6 (no network import added), D7 (no new resource-derivation identifier, re-checked), D8 (overwrite confirmation — implemented), D9 (export errors classified narrowly, not swallowed), D10 (analysis threading unchanged; export's synchronous design explicitly reasoned in §2), D11 (the one narrow, disclosed exception — implemented exactly as authorized), D12 (not touched; out of this ET's scope) |
| All user interaction via the Desktop Shell | Held — every new action (`export`, `open_output`) is a `RunController` method reachable only through a `MainWindow`-wired button click |
| No Requirement status promoted | Held — `spec/04-requirements-catalog.md` and `spec/governance/traceability-matrix.md` both confirmed byte-identical to HEAD by empty `git diff` |
| No Packaging/PyInstaller/Release started | Held — no `.spec`, `dist/`, `build/`, or `pyproject.toml` change; pre-existing `test_no_packaging_artifact_was_introduced`/`test_pyproject_declares_no_gui_or_packaging_dependency` re-passed unmodified |
| No `ET-062` created | Held |

## 6. Verification

| Check | Result |
|---|---|
| `git diff --name-only -- desktop_app/application desktop_app/resource_locator.py desktop_app/shell/composition.py adr spec/04-requirements-catalog.md spec/governance/traceability-matrix.md pyproject.toml` | Empty |
| Desktop-scoped suite (`-k desktop`) | 278 passed, 1 skipped (up from 249 passed, 1 skipped before this ET) |
| Full regression suite | **527 passed, 1 skipped, 2 pre-existing warnings** (up from 498 passed, 1 skipped, 2 warnings — +29, additions only, no prior test's outcome changed) |
| `test_desktop_app_shell_validation_workflow.py` case count | 34 → 63 (+29) |
| `test_desktop_app_shell.py` case count | 115 → 115 (unchanged; one existing test's body narrowed, none added/removed) |
| `ET-062` artifact created | None |
| Packaging/PyInstaller/Release artifact created | None |

## Final status

```
Complete — independent review pending
```

## Traceability

ET-061 (this record); ET-061 Work Order (this session); origin: ET-060 Execution Record's Suggested Successor ET; ET-060 (Complete — independent review pending, unmodified); IR-067 (session-level, unmodified); GOV-012 (Closed, IR-066, unmodified); ADR-0012 (Accepted, unmodified); DOC-004 **v1.14.0** (unmodified); `spec/governance/traceability-matrix.md` (unmodified); IR-068 (required for this record's own review — session-level, produced next); a future **GOV-013** (post-ET-061 requirements/traceability reconciliation, not authorized or created here) is the expected next governance-track step before any ET-062 candidate derivation, mirroring GOV-009 through GOV-012's own precedent; ET-062 (**not authorized, not created**).
