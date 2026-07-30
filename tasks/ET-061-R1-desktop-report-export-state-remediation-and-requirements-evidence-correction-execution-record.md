# ET-061-R1 — Desktop Report Export State Remediation and Requirements Evidence Correction (Execution Record)

| Field | Value |
|---|---|
| Status | **Complete — organization-independent review pending** |
| Date | 2026-07-30 |
| Type | Engineering Remediation (narrow) |
| Governing Work Order | `tasks/ET-061-R1-desktop-report-export-state-remediation-and-requirements-evidence-correction-work-order.md` |
| Authorized by | IR-070 Conditions **C-1** and **C-2** |
| Session independence | **None.** The same session and agent instance designed this Work Order, executed it, wrote this record, and wrote the accompanying review record (IR-071). This is **not** an organization-independent review chain and is not offered as one. |

## 1. Baseline

Re-derived in this session before any modification was made.

| Check | Observed value |
|---|---|
| Repository root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` |
| Current branch | `main` |
| HEAD (full SHA) | `61c7c469e49b786d87e97bb1c522e6335201c985` |
| HEAD parent | `e6f9325bd14269ffef24925d19ed15576d432206` |
| HEAD subject | `feat(desktop): add report preview and export workflow` |
| HEAD author / date | `linterry0305-code`, Thu Jul 30 20:23:27 2026 +0800 |
| Remote | `origin` → `https://github.com/linterry0305-code/WAR-pro.git` |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` |
| Ahead / behind vs `origin/main` | **ahead 20, behind 0** |
| Local tags | `v0.1.0`, `v0.2.0` — neither at HEAD |
| Staged files | **None** |
| Modified / deleted tracked files | **None** |
| Untracked entries | 6: ET-060 Work Order, ET-060 Execution Record, IR-067, IR-069, **IR-070**, `wheelhouse/` |
| Git operation in progress | **None** — no `MERGE_HEAD`, `rebase-merge`, `rebase-apply`, `CHERRY_PICK_HEAD`, `REVERT_HEAD`, `BISECT_LOG`, or `sequencer` in `.git/` |
| `tasks/IR-070-...md` exists | **Yes** |
| `tasks/IR-070-...md` tracked | **No — untracked**, and untracked before this session began |
| Requirements Catalog | `spec/04-requirements-catalog.md`, **v1.14.0**, blob `842bbaffbba6cbecd03ae4f9b3bd00ce5005e8b3` |
| Traceability Matrix | `spec/governance/traceability-matrix.md`, blob `2fdbfdd939f5ee062ac5026b5b4c087f2eaf6e34` |
| **Baseline regression** | **527 passed, 1 skipped, 2 warnings** in 2.18 s (`python -m pytest -q`) — reproduced exactly, matching the lead supplied |

The baseline is clean and coherent. No stop condition was triggered. Proceeding was
therefore authorized under the Work Order §14.

## 2. Scope Verification

Every lead supplied to this session was re-verified against the repository rather than
accepted. Results:

| Lead | Verdict |
|---|---|
| HEAD is `61c7c46...` | **Confirmed** |
| Parent is `e6f9325...` | **Confirmed** |
| ET-061 commit subject | **Confirmed** verbatim |
| `tasks/IR-070-...md` exists and is untracked | **Confirmed** |
| ET-060 (WO+ER), IR-067, IR-069 still untracked | **Confirmed** |
| `wheelhouse/` still untracked | **Confirmed** |
| Baseline is `527 passed, 1 skipped, 2 warnings` | **Confirmed exactly** |
| IR-070's F-1 description | **Confirmed, and re-derived from source** — see §3 |
| IR-070's F-2 description | **Confirmed, and re-derived from source** — see §5 |
| IR-070's F-3 description | **Confirmed, and re-derived from RCR-007 and ADR-0012** — see §7 |
| "ET-061-R1" already in use | **No** — the only pre-existing occurrence in the Repository was IR-070 §16's recommendation to create it |

No lead conflicted with the repository. **No stop condition (ST-1..ST-10) was reached at any
point during execution.**

## 3. F-1 Root Cause

Re-derived from `desktop_app/shell/run_controller.py` at HEAD, not copied from IR-070.

**Cause 1 — inverted ordering.** ET-061's `export()` read:

```python
chosen = self._directory_dialog()
self._publish(
    dataclasses.replace(self._view, export_state=ExportState.SELECTING_DIRECTORY)
)
```

The blocking modal picker is opened *first*; `SELECTING_DIRECTORY` is published only after
it closes, and is then immediately superseded within the same callback. The state is
therefore structurally unobservable. Its sibling `select_source()` does the opposite and is
correct — it publishes `RunState.SELECTING`, *then* calls `self._file_dialog()`. The third
dialog seam, `confirm_overwrite`, also follows the correct order. Two of three correct, one
inverted, is an oversight rather than a design choice, and unlike the synchronous-export
decision it is nowhere disclosed.

**Cause 2 — no return to the event loop.** `_run_export` published `EXPORTING` and then
called `ExportService.export(...)` synchronously on the Tk main thread inside a single
event-handler callback, with no `update_idletasks()` and no return to the event loop. Tk
cannot repaint between the publish and the completion, so `"Exporting report..."` was
equally unreachable — for a different structural reason than Cause 1.

Consequence: two of the five entries in `_EXPORT_STATUS_TEXT` were dead strings no user
could ever see, in a state machine whose own docstrings present them as live feedback.

**Test-design cause.** `test_export_transitions_through_selecting_then_exporting_then_exported`
asserted the published *sequence* `[NOT_STARTED, SELECTING_DIRECTORY, EXPORTING, EXPORTED]`
and passed, because the fake `directory_dialog` was a synchronous lambda and the test never
related publish order to dialog-call order. It provided false assurance about exactly the
property that was broken.

This matches IR-070's description. **No scope expansion was required (ST-8 not triggered).**

## 4. F-1 Remediation

| Change | File | Rationale |
|---|---|---|
| Added the `UiRefresh` seam type with an inert default `_default_ui_refresh` | `run_controller.py` | Keeps `run_controller.py` GUI-agnostic (C-A9): the controller asks for a repaint through a `Callable[[], None]`, exactly as it already does for `after_scheduler` and `thread_starter`. The no-op default means every headless test and any non-Tk host behaves precisely as before. |
| Added `ui_refresh` keyword parameter to `RunController.__init__` | `run_controller.py` | Injected, defaulted, and never constructed by the controller itself. |
| Added `_publish_then_refresh(view)` | `run_controller.py` | One named method encodes the whole discipline: publish, then repaint, then block. |
| `export()` now publishes `SELECTING_DIRECTORY` and refreshes **before** `self._directory_dialog()` | `run_controller.py` | Directly fixes Cause 1, mirroring `select_source()`. |
| `export()` now publishes `CONFIRMING_OVERWRITE` and refreshes **before** `self._confirm_overwrite(...)` | `run_controller.py` | Already correctly ordered; the refresh makes the discipline uniform across all three blocking steps rather than leaving one implicit. |
| `_run_export()` now publishes `EXPORTING` and refreshes **before** `ExportService.export(...)` | `run_controller.py` | Directly fixes Cause 2 without threading the export. |
| `MainWindow` injects `ui_refresh` defaulting to `lambda: root.update_idletasks()` | `main_window.py` | The production repaint. |

**Why `update_idletasks` and not `update`.** This is the load-bearing choice.
`update_idletasks()` flushes pending redraws only; it does **not** pump user or timer
events. Consequently it can deliver no second button click and can run no `after`-scheduled
callback, so it introduces **no re-entrancy** and **no new concurrency path**. `update()`
would have done both. The published state becomes visible and nothing else changes.

**Constraints held.** Export remains synchronous on the Tk main thread exactly as ET-061
disclosed. No thread, task, or executor was added (C-A4). ADR-0012 **D10 is not violated**:
it constrains only the four-stage pipeline call, which is untouched (C-A5).
`AnalysisService` orchestration is unchanged (C-A1). No second export pipeline exists
(C-A3).

**Side benefit, recorded not claimed as scope.** Because both states are now genuinely
observable, IR-070's Observation **O-a** (two dead user-facing strings) is resolved by
making the strings reachable rather than by deleting them — the option IR-070 listed first.

## 5. F-2 Root Cause

Re-derived from source. ET-061's export transitions each rewrote `export_state`
unconditionally, with no capture of the pre-attempt value, and patched **one field at a
time** through `dataclasses.replace`:

| Branch | ET-061 behaviour | Resulting inconsistency |
|---|---|---|
| Dialog cancelled | `export_state` → `NOT_STARTED` | `export_result` still non-`None` while state says nothing was started |
| Overwrite declined | `export_state` → `NOT_STARTED`, and `output_directory` had **already** been overwritten with the new, never-exported directory | `output_directory` points at a directory nothing was written to |
| `ExportError` raised | `export_state` → `ERROR`, `output_directory` = the failed directory | `export_result` is the *previous, successful* result while `output_directory` is the *failed* target — the two disagree |

`open_output_enabled` was gated on `export_state == EXPORTED`, so all three branches
disabled "Open Output Folder" for an export whose four artifacts remained byte-intact on
disk.

**The real defect is not the disabled button.** It is that `ViewState` carried a single
undifferentiated bag of four export fields in which `output_directory` served two
incompatible roles at once — the *in-flight attempt's* target, and the *last successful
export's* location. Patching one field at a time then made states reachable that the type's
own docstrings present as impossible. The disabled button is a symptom of that.

No committed test exercised "successful export, then a second cancelled / declined / failed
attempt": both Cancel Flow tests started from a fresh `NOT_STARTED`, so the entire regression
sat outside every existing assertion.

This matches IR-070's root-causing. **No scope expansion was required (ST-8 not triggered).**

## 6. F-2 Remediation

The fix is at the level of the state model, not the symptom.

| Change | File | Rationale |
|---|---|---|
| Split `ViewState`'s export fields into two coherent groups, documented in the class docstring | `run_controller.py` | *Attempt progress* = `export_state` + `export_error_message`. *Last successful export* = `export_result`. Each group is now independently coherent. |
| Removed the `output_directory` **field**; it is now a **derived property** off `export_result` | `run_controller.py` | I-6: the only value it can take is one an `ExportResult` from a *completed* `ExportService.export` call returned. A merely chosen directory is structurally unable to reach it. This eliminates the double role that caused the defect, rather than papering over it. |
| `open_output_enabled` now returns `export_result is not None` | `run_controller.py` | I-7: gated on the last **successful** export, not on the current attempt's progress. Cancelling a picker changes nothing on disk, so it may not take the action away. |
| Added the frozen `_ExportSnapshot` type with `of(view)` / `restored_onto(view)` | `run_controller.py` | I-4: captures and restores the **whole** outcome group atomically. This is the export-side equivalent of `select_source()`'s existing `current_path` restore, which IR-069 and IR-070 both identified as the correct pattern. |
| `export()` captures a snapshot before starting and republishes it on cancel and on overwrite-decline | `run_controller.py` | I-4 |
| Removed the `output_directory=directory` patch from the `CONFIRMING_OVERWRITE` publish | `run_controller.py` | This was the specific line that pointed `output_directory` at a never-exported directory. |
| On `ExportError`, publishes `restored_onto(...)` **plus** `ERROR` **plus** the original message | `run_controller.py` | I-5: the failure and the still-valid prior output are now simultaneously and correctly representable. |
| Only the success path sets `export_result` | `run_controller.py` | I-8 |

**Error masking (I-9).** `_run_export` still catches **only** `ExportError` — no bare
`except`, no catch-all. The original message is published verbatim, and
`export_error_visible` is unchanged. A non-`ExportError` exception still propagates
unswallowed and still leaves `export_state` latched at `EXPORTING`, exactly the deliberate,
test-asserted behaviour ET-061 already had (IR-070 Observation O-c). Restoring prior state
never suppresses a failure; the two are published together.

**Wrong-folder risk (I-6).** Eliminated structurally rather than by gating. Since
`output_directory` is derived from `export_result`, and `export_result` is set only from a
completed `ExportService.export`, no reachable state can hand `open_output()` a directory
that was never exported to. This is strictly stronger than ET-061's arrangement, where the
containment depended on one gating expression that IR-070 correctly noted was "one refactor
away from not containing it".

## 7. ViewState Invariant

ET-061's implicit invariant, as IR-070 inferred it from the type's docstrings, was:

> `export_result is not None ⟺ export_state == EXPORTED`

**That formulation was deliberately not adopted, and the reason is recorded here rather
than left implicit.** It is incompatible with the Work Order's own requirement I-5, that an
export **error** and a **still-valid prior output directory** be simultaneously and
correctly representable. After a failed second attempt both facts are true at once — the
export failed, *and* an earlier export's four artifacts are intact at directory A — and a
state model that cannot say both is not a fixed model, only a differently broken one.

The invariant established instead makes the two field groups **orthogonal**, each internally
coherent:

| # | Invariant |
|---|---|
| **INV-1** | `export_error_message is not None` ⟺ `export_state is ExportState.ERROR` |
| **INV-2** | `output_directory is not None` ⟺ `export_result is not None` ⟺ `open_output_enabled` |
| **INV-3** | `export_state is ExportState.EXPORTED` ⟹ `export_result is not None` |
| **INV-4** | `export_result is not None` ⟹ `output_directory == export_result.output_directory` |

INV-3 preserves the sound half of IR-070's formulation (a success always has a result). The
converse is deliberately dropped, because it is what made the error-plus-valid-prior-output
pairing unrepresentable.

The invariant is stated in `ViewState`'s own docstring and asserted by
`_assert_export_invariants`, applied by `test_view_state_export_invariants_hold_at_every_published_state`
to **every** `ViewState` published across a full success → cancel → decline → failure run,
and again at the end of each individual F-2 test.

This is a design judgement made by the executing session. It is recorded explicitly so a
later organization-independent reviewer can accept or reject it on the record.

## 8. F-3 Governance Correction

Re-derived from primary sources in this session, not from IR-070's prose:

| Source | Verbatim finding |
|---|---|
| `tasks/RCR-007-...md:40` | REQ-12212 — "The Desktop App SHALL be packaged using PyInstaller `--onedir` mode; it SHALL NOT be packaged using `--onefile` without a superseding architecture decision." |
| `tasks/RCR-007-...md:50` | REQ-12222 — "The Desktop App SHALL NOT open an external URL or launch an external program except as a direct, explicit result of the user's own in-the-moment action on a control the user just activated." |
| `adr/ADR-0012-...md:35` | **D4** — "Packaging: PyInstaller onedir, not onefile." |
| `adr/ADR-0012-...md:56` | **D11** — "No unauthorized external process/URL launch… a user-clicked 'Open output folder'… may invoke the OS file-explorer…" |
| `tasks/ET-061-...-execution-record.md:40` | The incorrect row: `| REQ-12212 | An explicit "open output folder" action now exists…` |

IR-070 F-3 holds. REQ-12212 is a packaging requirement bound to D4/D12; the implemented
action bears on REQ-12222 / D11.

**REQ-12209, REQ-12210, REQ-12211 re-checked.** All three are correctly attributed in
ET-061 §3 and are not touched by this correction. Their Catalog/Matrix statements are stale
(an under-claim), which is **GOV-013's** job to reconcile and explicitly **not** this Work
Order's.

**Instrument chosen: an appended Correction Addendum inside the ET-061 Execution Record.**
The Repository has a second, equally established convention — a separate correction file
(`ET-041-evidence-correction-addendum.md`, `ET-055`/`ET-056` Governance Addenda). Both were
considered. The appended form was chosen because the ET-061-R1 Work Order names the ET-061
Execution Record explicitly as the correction site, and because it puts the mis-mapping and
its withdrawal in one file, which is the failure mode that matters: a GOV-013 reading §3
cannot miss the correction. The choice is recorded here so it can be overridden by a later
governance decision without ambiguity.

**Auditability.** The addendum's diff is **85 insertions, 0 deletions**. Not one
pre-existing line of the ET-061 Execution Record was edited, reworded, or removed — verified
by `git diff --numstat`. The addendum:

- is dated and attributed to ET-061-R1;
- states explicitly that the error was **not** known during ET-061, IR-068, or IR-069, and that IR-070 was the first review to find it;
- quotes the original §3 row verbatim and leaves the original row in place, flagged as superseded and not to be relied upon;
- remaps the evidence to **REQ-12222 / ADR-0012 D11**, as **preserved, not advanced**;
- states that **REQ-12212 was not implemented, verified, satisfied, or advanced by ET-061**, nor by ET-061-R1;
- cites **IR-070 F-3** and **IR-070 C-1** as its basis;
- lists its own explicit non-actions.

**Not done (C-G1..C-G6):** IR-068's, IR-069's, and IR-070's Decisions were not edited; no
review record was rewritten to imply F-3 was known at the time; the Requirements Catalog was
not modified; the Traceability Matrix was not modified; ADR-0012 and RCR-007 were not
modified; no requirement status was promoted anywhere.

## 9. Requirement Mapping Before/After

| | Before (ET-061 §3) | After (Correction Addendum) |
|---|---|---|
| Requirement claimed for the "open output folder" action | REQ-12212 | **REQ-12222** |
| ADR-0012 decision | implied D11, cited as REQ-12212 | **D11** |
| Nature of the evidence | new evidence for REQ-12212 | **REQ-12222 preserved, not advanced** |
| REQ-12212's state | ambiguous; readable as advanced | **Not implemented** — no `.spec`, no `build/`, no `dist/`, no binary, no packaging dependency, `pyproject.toml` untouched |
| REQ-12209 / REQ-12210 / REQ-12211 | correctly attributed | **Unchanged** — no correction needed, reconciliation left to GOV-013 |
| Catalog / Matrix registered state for REQ-12212 | not implemented (**correct**) | not implemented (**unchanged, still correct**) |

**REQ-12212 was not implemented by ET-061, and was not implemented by ET-061-R1.**
**REQ-12222 / ADR-0012 D11 is the correct mapping.**

## 10. Files Changed

| File | Action | Lines |
|---|---|---|
| `desktop_app/shell/run_controller.py` | Modified | +195 / −31 combined with below |
| `desktop_app/shell/main_window.py` | Modified | +12 |
| `tests/test_desktop_app_shell_validation_workflow.py` | Modified | +752 |
| `tasks/ET-061-desktop-report-preview-and-export-workflow-execution-record.md` | **Appended only** | **+85 / −0** |
| `tasks/ET-061-R1-...-work-order.md` | Added | new |
| `tasks/ET-061-R1-...-execution-record.md` | Added | this file |
| `tasks/IR-071-...md` | Added | new |

`tests/test_desktop_app_shell.py` was **not** modified: its existing static guards already
cover the architecture claims ET-061-R1 needs, and narrowing or widening them was neither
necessary nor authorized.

**No production file outside `desktop_app/shell/` was changed**, so the Work Order's
"prove it is unavoidable" clause was never invoked.

| Forbidden file | Diff |
|---|---|
| `desktop_app/application/analysis_service.py` | **Empty** |
| `desktop_app/application/export_service.py` | **Empty** |
| `desktop_app/resource_locator.py` | **Empty** |
| `desktop_app/shell/composition.py` | **Empty** |
| `adr/**` | **Empty** |
| `spec/**` (Catalog and Matrix) | **Empty** |
| `pyproject.toml` | **Empty** |
| `wheelhouse/**` | **Empty** |
| ET-060 WO/ER, IR-067, IR-069, IR-070 | **Untouched, unmodified, unstaged** |

## 11. Tests Added/Modified

25 cases added to `tests/test_desktop_app_shell_validation_workflow.py` (63 → 88). No
existing test was deleted, and no existing test's assertion was weakened.

**F-1 (7 cases)**

| Test | Covers |
|---|---|
| `test_selecting_directory_is_published_before_the_directory_dialog_opens` | Ordering vs the dialog call |
| `test_exporting_is_published_before_the_synchronous_export_service_call` | Ordering vs the synchronous export |
| `test_every_blocking_export_step_publishes_then_repaints_then_blocks` | The full publish → repaint → block contract as an exact event sequence across all three blocking steps |
| `test_the_cancel_path_publishes_the_waiting_state_and_still_exports_nothing` | Cancel produces no erroneous export |
| `test_select_source_still_publishes_selecting_before_the_file_dialog_opens` | The existing ET-059 workflow is not broken |
| `test_ui_refresh_is_never_called_at_construction_or_by_the_analysis_workflow` | The seam is export-only; analysis untouched |
| `test_main_window_default_ui_refresh_uses_root_update_idletasks` | The production wiring, driven end to end through a real `MainWindow` |

**F-2 (8 cases)**

| Test | Covers |
|---|---|
| `test_cancelling_a_second_export_preserves_the_first_successful_export` | Cancel after success |
| `test_declining_an_overwrite_on_a_second_export_preserves_the_first_export` | Overwrite-decline after success |
| `test_a_failed_second_export_preserves_the_first_export_and_still_reports_the_error` | Failure after success — error **and** prior output together |
| `test_open_output_folder_stays_usable_and_correct_after_a_failed_second_export` | Action still usable; no wrong-folder open |
| `test_a_successful_second_export_replaces_the_previous_output` | Only success replaces |
| `test_a_directory_that_was_never_exported_to_never_becomes_the_output_directory` | No invalid/nonexistent path ever retained or re-enabled |
| `test_export_errors_still_surface_and_unexpected_exceptions_still_propagate` | Errors never masked |
| `test_view_state_export_invariants_hold_at_every_published_state` | **The invariant itself**, on every published state |

**Governance (6 cases)** — `test_et_061_evidence_no_longer_claims_req_12212_advancement`,
`test_the_correction_addendum_preserves_the_original_claim_it_corrects`,
`test_the_correction_addendum_maps_the_open_output_action_to_req_12222_and_d11`,
`test_req_12212_is_a_packaging_requirement_in_the_authoritative_basis` (re-derived from
RCR-007, not from any review), `test_req_12212_remains_unsatisfied_and_no_packaging_artifact_exists`,
`test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1`.

**Architecture (4 cases)** — `test_the_remediated_controller_still_has_exactly_one_export_call_site`,
`test_the_remediation_introduced_no_file_write_or_concurrency_path` (parametrized over both
changed modules), `test_only_the_one_pre_existing_analysis_thread_is_ever_constructed`.

**Disclosed scope exception.** The six governance cases assert facts about governance
*documents*, not about `run_controller`, which is outside this test module's stated scope.
They live here because the Work Order confines this session to an existing file set rather
than authorizing a new test module. They are isolated in their own labelled section and the
module docstring discloses the exception, so a later governance task can relocate them
wholesale.

**Mutation check (A-5).** The two changed production files were temporarily reverted to
their committed HEAD content and the new suite re-run: **14 of the 25 new cases failed**,
covering every F-1 and F-2 behaviour. Both files were then restored and verified
byte-identical by SHA-256 (`1AE9023C…` and `320A6044…`). The new tests are genuine
regression guards, not assertions written to fit code that already passed.

## 12. Validation Results

All runs in the repository's pre-existing `.venv` (Python 3.14.2). **No package was
installed, upgraded, or removed.**

| # | Command | Result | Duration |
|---|---|---|---|
| 1 | `pytest -q ...validation_workflow.py -k "<F-1 selection>"` | **7 passed**, 81 deselected | 0.62 s |
| 2 | `pytest -q ...validation_workflow.py -k "<F-2 selection>"` | **8 passed**, 80 deselected | 0.69 s |
| 3 | `pytest -q ...validation_workflow.py -k "<governance selection>"` | **6 passed**, 82 deselected | 0.56 s |
| 4 | `pytest -q tests/test_desktop_app_shell.py` | **115 passed** (unchanged) | 0.92 s |
| 5 | `pytest -q tests/test_desktop_app_shell_validation_workflow.py` | **88 passed** (63 → 88) | 0.83 s |
| 6 | `pytest -q tests/test_desktop_app_shell_startup_errors.py` | **14 passed** | 0.59 s |
| 7 | `pytest -q -k "<architecture boundary + static guards>"` | **97 passed**, 456 deselected, 2 warnings | 0.99 s |
| 8 | `pytest -q -k "<import inertness / startup>"` | **9 passed**, 544 deselected, 2 warnings | 0.79 s |
| 9 | `python -c "import desktop_app.shell.main_window, .run_controller, .composition"` | Imported with no root, no widget, no service, no dialog, no launch | < 1 s |
| 10 | **`pytest -q` (full regression)** | **552 passed, 1 skipped, 2 warnings** | 2.54 s |
| 11 | `git diff --check` | Clean, **exit 0** | — |
| 12 | `python -m pip check` | "No broken requirements found." (read-only) | — |
| 13 | Changed-file scope audit (`git status --porcelain`) | 4 modified + 3 added, all authorized; 6 untracked pre-existing entries untouched | — |
| 14 | Forbidden-file audit (`git diff --name-only` over all forbidden paths) | **Empty** | — |
| 15 | Catalog byte check (`git hash-object`) | `842bbaffbba6cbecd03ae4f9b3bd00ce5005e8b3` — **identical to baseline** | — |
| 16 | Matrix byte check (`git hash-object`) | `2fdbfdd939f5ee062ac5026b5b4c087f2eaf6e34` — **identical to baseline** | — |
| 17 | Mutation check against HEAD production code | **14 of 25 new cases failed**, as required | 0.98 s |

**Regression delta: 527 → 552 passed (+25), by addition only.** No test was removed,
renamed, split, or weakened, and no previously passing test changed outcome. Acceptance
criterion A-6 is met with no justification needed.

**Skip reason** (the single skip, unchanged from baseline):
`tests/test_desktop_app_resource_locator.py:212` — *"symlink creation not permitted in this
environment"*. Environmental, pre-existing, unrelated to ET-061-R1.

**Warning reason** (both warnings, unchanged from baseline):
`tests/test_knowledge_repository_runtime.py:7` — `DeprecationWarning: jsonschema.RefResolver
is deprecated as of v4.18.0`. Pre-existing, unrelated, emitted twice at collection.

`git diff --check` also emitted four informational `LF will be replaced by CRLF` notices
from the repository's pre-existing `core.autocrlf` setting. These are line-ending
notifications, not whitespace errors; the command's exit status is 0.

## 13. Architecture Boundary Verification

| ID | Constraint | Status | Evidence |
|---|---|---|---|
| C-A1 | `AnalysisService` sole analysis orchestration | **Held** | `analysis_service.py` diff empty; one `analyze_file` call site; `test_export_flow_never_calls_analyze_file` passing |
| C-A2 | `ExportService` sole export boundary | **Held** | `export_service.py` diff empty; `test_the_remediated_controller_still_has_exactly_one_export_call_site` asserts exactly **one** `.export(...)` call in `run_controller.py` |
| C-A3 | No second export mechanism / pipeline | **Held** | `test_the_remediation_introduced_no_file_write_or_concurrency_path` (no `dump`/`dumps`/`mkdir`/`mkstemp`/`copyfile`/`copytree`/`rmtree`/`unlink` in either changed module); `test_export_conflict_check_never_writes_a_file_of_its_own` still passing |
| C-A4 | No new threading/async model | **Held** | `test_only_the_one_pre_existing_analysis_thread_is_ever_constructed` asserts exactly one `Thread(...)` construction (ET-059's) and none in `main_window.py`; no `ThreadPoolExecutor`/`ProcessPoolExecutor`/`create_task`/`run_until_complete`/`Lock`/`Queue`; no `subprocess`, shell, network, or telemetry |
| C-A5 | ADR-0012 D1–D12 hold; **D10 not violated** | **Held** | D10 constrains only the pipeline call, which is byte-unchanged. Export remains synchronous exactly as ET-061 disclosed; `update_idletasks` pumps no user or timer events and adds no concurrency. D8/D9/D11 re-verified by the passing export suite |
| C-A6 | `os.startfile` confined to D11's location; process launchers prohibited | **Held** | `test_startfile_appears_only_in_main_window_open_output_folder` (AST-level) and `test_no_desktop_module_launches_an_external_program` both passing, unmodified |
| C-A7 | `ResourceLocator` untouched | **Held** | File diff empty; `test_new_production_code_holds_no_resource_derivation` and `test_run_controller_imports_export_service_but_never_resource_locator` passing, unmodified |
| C-A8 | Import inertness | **Held** | Run 8 (9 passed) and run 9 (direct import) |
| C-A9 | `run_controller.py` imports no GUI toolkit | **Held** | `test_run_controller_still_imports_no_gui_toolkit` passing; the repaint arrives as a `Callable[[], None]` seam with an inert default |
| C-A10 | No unrelated UI feature | **Held** | `main_window.py` diff is +12 lines: one import, one parameter, one wiring entry, a docstring line, and comments. No widget added or removed |

## 14. Non-Actions

| Non-action | Confirmed |
|---|---|
| `AnalysisService` or `ExportService` modified | **No** |
| `ResourceLocator` or `composition.py` modified | **No** |
| ADR-0012, RCR-007, or any ADR/RCR modified | **No** |
| Requirements Catalog modified | **No** — blob hash identical |
| Traceability Matrix modified | **No** — blob hash identical |
| Any requirement status promoted | **No** |
| IR-068's, IR-069's, or IR-070's historical Decision edited | **No** |
| Any review record rewritten to imply F-3 was known at the time | **No** |
| Any pre-existing line of the ET-061 Execution Record edited | **No** — diff is +85/−0 |
| ET-060 WO/ER, IR-067, IR-069, IR-070 modified, deleted, or staged | **No** |
| `wheelhouse/` touched | **No** |
| Working tree cleaned (`git clean` / `checkout --` / `reset --hard`) as a cleanup action | **No** — the only `git checkout` was the deliberate, self-caused mutation check in §11, immediately reversed and hash-verified |
| Packaging, `.spec`, build, `dist/`, version, or release config created or changed | **No** |
| New export service or second export mechanism | **No** |
| New threading model, subprocess folder opening, shell fallback, networking, telemetry | **No** |
| **GOV-013 started, created, or derived** | **No** |
| **ET-062 started, created, or derived** | **No** |
| ET-061 Closed | **No** |
| Organization-independent review performed or claimed | **No** |
| Push, tag, or release | **No** |
| Package installed, upgraded, or removed | **No** |

## 15. Residual Risks

| ID | Risk |
|---|---|
| R-1 | **This session is not organization-independent.** It designed, executed, and reviewed its own remediation. IR-071 discloses this and does not claim to discharge the organization-independent obligation. That obligation remains **open** for ET-061-R1. |
| R-2 | The invariant adopted in §7 deliberately departs from IR-070's literal formulation, for a stated reason. A later organization-independent reviewer may disagree with that judgement; it is recorded explicitly so it can be contested on the record rather than discovered. |
| R-3 | `ShellView`'s `ttk` statements remain not directly covered by the headless suite — the same disclosed evidence boundary ET-058 (IR-060 O-3) and ET-059 already carried. The new `ui_refresh` wiring is covered at `MainWindow` level against a fake root, not against a live display. |
| R-4 | The Catalog and Matrix remain **stale** on REQ-12209/12210/12211 (an under-claim). Unchanged by this remediation, and deliberately so: GOV-013 owns it. Anything downstream that treats the registries as authoritative — notably ET-062 scope derivation — is still blocked. |
| R-5 | ET-060, IR-067, IR-069, and IR-070 remain untracked, so ET-061 and ET-061-R1 still cannot be fully traced from committed history alone (IR-070 F-4). Pre-existing; their disposition is a separate governance decision this session had no authority to make. |
| R-6 | The six governance tests assert exact prose in governance documents and will fail if that prose is later reworded. This is intentional — it locks the F-3 correction in place — but a future GOV task rewording the addendum must update them deliberately. |
| R-7 | The modal dialogs (`askdirectory`, `askyesno`) pump the event loop, so in principle an `after`-scheduled callback could land mid-`export()`. Not reachable in practice — `export_enabled` requires `RunState.SUCCESS`, which means no analysis is in flight — and pre-existing, not introduced here. Recorded rather than acted on, since acting on it would expand scope. |

## 16. Acceptance Criteria

| ID | Criterion | Status |
|---|---|---|
| A-1 | F-1 eliminated | **Met** — §4; 7 focused tests; mutation-verified |
| A-2 | F-2 eliminated | **Met** — §6; 8 focused tests; mutation-verified |
| A-3 | `ViewState` invariant stated and asserted | **Met** — §7; INV-1..INV-4 in the type docstring and in `_assert_export_invariants` |
| A-4 | C-1 discharged by an auditable, non-retroactive addendum | **Met** — §8; diff +85/−0 |
| A-5 | New tests fail on ET-061's code, pass on the remediated code | **Met** — 14 of 25 failed under mutation |
| A-6 | Full regression not below baseline | **Met** — 527 → **552**, additions only |
| A-7 | C-A1..C-A10 held | **Met** — §13 |
| A-8 | C-G1..C-G8 held | **Met** — §8, §14 |
| A-9 | Catalog and Matrix byte-identical | **Met** — blob hashes unchanged |
| A-10 | Changed-file set authorized; no forbidden file touched; nothing pre-existing staged | **Met** — §10, validation runs 13–14 |

## 17. Completion Status

```
Complete — organization-independent review pending
```

**Explicit statements required of this record:**

- **REQ-12212 was not implemented by ET-061, and was not implemented by ET-061-R1.**
- **REQ-12222 / ADR-0012 D11 is the correct mapping** for the explicit "open output folder" action, which ET-061 **preserved** rather than advanced.
- **Catalog/Matrix reconciliation has not yet happened.** Both registries remain byte-identical and remain stale on REQ-12209/12210/12211. This is **left to GOV-013**.
- **GOV-013 has not been started**, created, derived, or scoped.
- **ET-062 has not been started**, created, or derived.
- **ET-061 has not been Closed** by this record.

## Traceability

ET-061-R1 (this record) and its Work Order; ET-061 (**Complete — organization-independently
reviewed, Conditionally Approved, not Closed**) and its commit
`61c7c469e49b786d87e97bb1c522e6335201c985`, whose Execution Record now carries an appended
**Correction Addendum**; **IR-070** (organization-independent review of ET-061, Conditionally
Approved — the authorizing evidence; untracked, unmodified, **not in this commit's scope**),
findings **F-1/F-2/F-3/F-4** and conditions **C-1/C-2**; IR-068 (**session-level**,
unmodified); IR-069 (**session-level by its own disclosure**, untracked, unmodified);
**IR-071** (this session's own review record — **session-level, explicitly NOT
organization-independent**); ADR-0012 (Accepted, unmodified) D1–D12 with D4/D12 ≠ D11 as the
basis of the F-3 correction; RCR-007 (Approved, unmodified) REQ-12201..12222; DOC-004
**v1.14.0** `spec/04-requirements-catalog.md` (**unmodified**, blob `842bbaff…`);
`spec/governance/traceability-matrix.md` (**unmodified**, blob `2fdbfdd9…`); remediation
precedent ET-048-R1 / ET-051-R1; correction precedent ET-041 Evidence-Correction Addendum and
ET-055/ET-056 Governance Addenda; ET-060 / IR-067 (untracked, unmodified — IR-070 F-4);
`wheelhouse/` (untracked, untouched); **GOV-013 (not authorized, not created, not started)**;
**ET-062 (not authorized, not created, not started)**.
