# IR-070 — Organization-Independent Review of ET-061 Desktop Report Preview and Export Workflow

| Field | Value |
|---|---|
| Status | **Conditionally Approved** |
| Date | 2026-07-30 |
| Review type | Organization-independent review of ET-061 (source level) |
| Object under review | ET-061 Work Order, ET-061 Execution Record, commit `61c7c469e49b786d87e97bb1c522e6335201c985` |
| Supporting evidence treated as input, not authority | IR-068 (session-level), IR-069 (self-disclosed non-independent) |

## 1. Review Identity

| Field | Value |
|---|---|
| Identifier | **IR-070** — `git ls-files "tasks/IR-070*"` and a working-tree listing of `tasks/` both returned no hit before this file was created; unclaimed |
| Review level | Independent Review (IR), organization-independent tier, following the two-tier precedent established by IR-056, IR-060, IR-064, and IR-066 |
| Reviewer roles discharged | Independent Architecture Reviewer; Independent Governance Reviewer; Requirements & Traceability Auditor; Senior Python Reviewer; Test Reviewer |
| Standard applied | `spec/governance/eds-001/review-standard.md` (EDS-IR-001) checklist and Approval rule; ADR-0012 (Accepted) D1–D12; RCR-007 (Approved) REQ-12201..12222 |
| Method | Every fact below was re-derived in this session from the repository, the git object store, the source, and re-executed tests. No claim was accepted from ET-061's Execution Record, IR-068, IR-069, or any session summary. Two prior findings (F-1, F-2) were treated as leads to re-verify, not as conclusions to adopt. |

## 2. Independence Declaration

| Question | Answer |
|---|---|
| Different Session / Agent instance from the one that authored and executed ET-061? | **Yes.** This review was produced by a new agent instance with no memory of, and no transcript continuity with, the session that authored ET-061's Work Order, executed it, wrote its Execution Record, wrote IR-068, or wrote IR-069. |
| Did this reviewer participate in ET-061's implementation? | **No.** No participation in authoring, authorizing, executing, testing, recording, or committing ET-061. The commit `61c7c46` was encountered here only as an object under review. |
| Did this reviewer write IR-068? | **No.** |
| Did this reviewer write IR-069? | **No.** |
| Does this satisfy the Repository's own established organization-independent standard? | **Yes.** The standard is not defined normatively in `spec/governance/review-levels.md` (which contains no independence clause) nor in ADR-0012; it is defined **by precedent**, in the identical wording used by IR-060 (`"Different working session, different agent instance; no participation in authoring, authorizing, executing, testing, recording, reviewing, or committing ET-058"`), by IR-064 (`"produced with no participation in authoring the ET-059 Work Order, performing its execution, or writing IR-063"`), and by IR-066. This review meets that precedent on every clause. |
| Residual limitation disclosed | The Repository has no machine-verifiable attestation of reviewer identity; independence here rests on the same basis every prior organization-independent IR in this Repository rests on — the reviewer's own declaration plus the fact that every finding was re-derived from primary artifacts. Two of this review's findings (**F-3**, **F-4**) are ones neither IR-068 nor IR-069 reached, which is corroborating (not proving) evidence that this review did not merely restate prior conclusions. |

**Conclusion: this review is organization-independent by this Repository's own established standard, and is offered as the second-tier review ET-061 required.**

## 3. Repository Baseline

Re-derived fresh in this session. No value below was assumed from any prior document.

| Check | Observed value |
|---|---|
| Repository root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` |
| Current branch | `main` |
| HEAD (full SHA) | `61c7c469e49b786d87e97bb1c522e6335201c985` |
| HEAD parent | `e6f9325bd14269ffef24925d19ed15576d432206` |
| HEAD subject | `feat(desktop): add report preview and export workflow` |
| HEAD author / committer | `linterry0305-code <linterry0305@gmail.com>`, 2026-07-30 20:23:27 +0800 (author date == commit date) |
| Remote | `origin` → `https://github.com/linterry0305-code/WAR-pro.git` |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` (the `v0.2.0` release commit; stale local remote-tracking ref — no fetch performed by this review) |
| Ahead / behind vs `origin/main` | **ahead 20, behind 0** (`git rev-list --left-right --count origin/main...HEAD` → `0  20`) |
| Local tags | `v0.1.0`, `v0.2.0` — neither at HEAD |
| `git status --porcelain` | 5 entries, all `??` (untracked): `tasks/ET-060-...-execution-record.md`, `tasks/ET-060-...-work-order.md`, `tasks/IR-067-...md`, `tasks/IR-069-...md`, `wheelhouse/` |
| Staged files | **None** |
| Modified (tracked) files | **None** |
| Deleted files | **None** |
| ET-060 / IR-067 still uncommitted? | **Yes** — both ET-060 files and IR-067 are untracked working-tree-only artifacts, absent from git history entirely |
| IR-069 status | **Untracked** — also working-tree-only, never committed |
| `wheelhouse/` | **Untracked and not ignored** (`git check-ignore -v wheelhouse` → no match; `.gitignore` contains no `wheelhouse` entry; `git ls-files wheelhouse` → 0 tracked files; 12 `.whl` entries on disk). Pre-existing standing condition, unchanged by ET-061. |
| Git operation in progress? | **None.** `.git/MERGE_HEAD`, `.git/rebase-merge`, `.git/rebase-apply`, `.git/CHERRY_PICK_HEAD`, `.git/REVERT_HEAD`, `.git/BISECT_LOG`, `.git/sequencer` all absent. |
| Uncommitted drift in reviewed source | **None.** `git diff HEAD -- spec desktop_app adr pyproject.toml tests` is empty; the working tree's reviewed files are byte-identical to HEAD. |

**Baseline verdict: consistent with the leads supplied to this review (HEAD `61c7c46`, parent `e6f9325`, ahead 20, ET-060/IR-067 uncommitted, `wheelhouse/` untracked) and internally self-consistent. No discrepancy. Proceeding.**

One baseline observation is recorded rather than absorbed: **IR-069 is also uncommitted**, which the leads did not mention. It is untracked working-tree content, unmodified by this review.

## 4. Commit-Bound Scope

`git diff-tree --no-commit-id --name-status -r HEAD` — the complete changed-file set, verbatim:

| Action | Path |
|---|---|
| `M` | `desktop_app/shell/main_window.py` (+165/−?) |
| `M` | `desktop_app/shell/run_controller.py` (+268/−?) |
| `A` | `tasks/ET-061-desktop-report-preview-and-export-workflow-execution-record.md` (98 lines) |
| `A` | `tasks/ET-061-desktop-report-preview-and-export-workflow-work-order.md` (66 lines) |
| `A` | `tasks/IR-068-et-061-desktop-report-preview-and-export-workflow-review.md` (71 lines) |
| `M` | `tests/test_desktop_app_shell.py` (17 lines changed) |
| `M` | `tests/test_desktop_app_shell_validation_workflow.py` (670 lines changed) |

Totals: **7 files, 1298 insertions, 57 deletions.**

| Question | Answer |
|---|---|
| Exactly the seven files ET-061 claims, no more no less? | **Yes.** Independently enumerated from the commit object; the set matches the Execution Record §1 table exactly. |
| `desktop_app/shell/run_controller.py` changed? | **Yes** |
| `desktop_app/shell/main_window.py` changed? | **Yes** |
| `tests/test_desktop_app_shell_validation_workflow.py` changed? | **Yes** |
| `tests/test_desktop_app_shell.py` changed? | **Yes** |
| ET-061 Work Order present? | **Yes** (added) |
| ET-061 Execution Record present? | **Yes** (added) |
| IR-068 present? | **Yes** (added) |
| `desktop_app/shell/composition.py` touched? | **No** — absent from the commit's file set; `git diff --stat HEAD~1 HEAD -- desktop_app/shell/composition.py` empty |
| `desktop_app/application/analysis_service.py` touched? | **No** |
| `desktop_app/application/export_service.py` touched? | **No** |
| `desktop_app/resource_locator.py` touched? | **No** |
| `adr/**`, `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md`, `pyproject.toml`, `wheelhouse/**` touched? | **No** — combined `git diff --stat HEAD~1 HEAD -- …` over all of these is empty |
| ET-060 / IR-067 contamination? | **None.** Neither appears in the commit; both remain untracked working-tree files. |
| Any `ET-062` or `GOV-013` artifact? | **None**, in git history or on disk. |
| Commit-shape conformity to precedent | **Conforms.** `fd03b4e` (ET-058) and `64e9547` (ET-059) each bundled Work Order + Execution Record + the session-level IR, with the organization-independent IR landing in a separate later commit (`c051d9c`, `722af0b`). ET-061's commit has exactly this shape. |

**Scope verdict: commit-bound scope is clean. No contamination, no unauthorized file, no over-reach beyond the Work Order §4 authorization boundary.**

## 5. Governance Reconstruction

Read in full and cross-checked: ADR-0012, RCR-007, ET-061 Work Order, ET-061 Execution Record, IR-068, IR-069, `spec/04-requirements-catalog.md` (v1.14.0), `spec/governance/traceability-matrix.md`, `spec/governance/eds-001/review-standard.md`, GOV-009 / GOV-010 / GOV-011 / GOV-012 Work Orders and Execution Records.

| # | Question | Independent finding |
|---|---|---|
| 1 | Was ET-061 formally authorized? | **Yes, within this Repository's own operating pattern.** The Work Order's Status row reads `Authorized for execution by this session's own instruction`, which is an honest characterization: no repository-resident authorization artifact predates it. This is structurally identical to every GOV-008..GOV-012 and ET-054..ET-060 cycle, and it is disclosed rather than dressed up as a prior approval. No overclaim. |
| 2 | Do the actual changes stay within the Work Order's declared scope? | **Yes.** Work Order §4 confines changes to `run_controller.py`, `main_window.py`, and their two test modules, and forbids `analysis_service.py`, `export_service.py`, `resource_locator.py`, `composition.py`, `adr/**`, `tasks/RCR-*`, the Catalog, the Matrix, `pyproject.toml`, `wheelhouse/**`, and any ET-060/ET-062 artifact. Every prohibition independently verified held by empty diff (§4). |
| 3 | Is the Execution Record complete and consistent with the actual commit? | **Mostly, with one material exception.** §1 (Files changed), §2 (Workflow), §4 (Testing), §5 (Architecture Boundary Check), and §6 (Verification) were each cross-checked against the diff, the source, and re-executed tests, and are accurate — including the disclosed synchronous-export design decision and the disclosed uncommitted headless smoke run. **§3 (Requirements) contains a requirement mis-attribution — see Finding F-3.** |
| 4 | Is IR-068's session-level disclosure accurate? | **Yes.** IR-068's header states plainly that it was produced in the same session by the same agent as ET-061 and that it is "**not** organizational independence". Verified accurate. IR-068 claims no closure authority it does not have. |
| 5 | Is IR-069's non-independence disclosure accurate? | **Yes, and it is unusually candid.** IR-069 §0 refuses the "Independent Review" framing implied by its own title and declares itself session-level. This review independently confirms that self-assessment: IR-069 sits in the same untracked working tree, alongside ET-060/IR-067, produced in the same continuation. **IR-069 is correctly excluded from the organization-independent tier.** |
| 6 | Any unauthorized requirement-status promotion? | **No promotion in either registry.** `spec/04-requirements-catalog.md` and `spec/governance/traceability-matrix.md` are byte-identical across `HEAD~1..HEAD`. However, ET-061's Execution Record §3 contains a **claim of evidence against the wrong requirement ID** (F-3) which, if consumed by a future GOV-013 without independent re-derivation, would cause exactly such an unauthorized promotion. Registered here as a condition, not as a completed violation. |
| 7 | Catalog/Matrix confirmed untouched by ET-061? | **Yes.** Empty diff over both, both at Catalog v1.14.0 / GOV-012 state. |
| 8 | Any known, deliberately-retained under-claim in governance docs? | **Yes, and it is genuine.** The Catalog (line 56) still asserts *"No complete user workflow, report preview, or export interaction exists."* and lists REQ-12210's confirmation surface as not implemented. Both statements are now factually contradicted by committed code. Classification in §11 below. |
| 9 | Is GOV-013 still merely a candidate? | **Yes.** `git ls-files` and a `tasks/` listing both return nothing for `GOV-013`. It is named as a recommendation in ET-061's Execution Record Traceability line, IR-068 §8, and IR-069 §10, and **has not been created, authorized, or scoped anywhere.** |

## 6. Architecture Reconstruction

All evidence below re-derived from the working tree at HEAD (confirmed byte-identical to HEAD), with file:line references.

| # | Question | Finding | Evidence |
|---|---|---|---|
| 1 | `AnalysisService` still the sole analysis-orchestration boundary? | **Yes.** Exactly one call site in all of `desktop_app/`. | Definition `desktop_app/application/analysis_service.py:112`; sole call `desktop_app/shell/run_controller.py:339` (inside `_make_worker`). No other occurrence outside docstring prose (`run_controller.py:10`, `:318`). |
| 2 | `ExportService` still the sole export boundary? | **Yes.** Exactly one call site. | `desktop_app/shell/run_controller.py:445` — `self._export_service.export(result, directory, overwrite=overwrite)`. No other `.export(` call anywhere in `desktop_app/`. |
| 3 | Does `desktop_app/` contain a second `ExportService` call site? | **No.** | Repository-wide grep over `desktop_app/`: one construction (`composition.py:82`), one invocation (`run_controller.py:445`). |
| 4 | Does a second export mechanism exist anywhere? | **No.** | The only write-shaped call in `desktop_app/shell/` is the pre-existing `sys.stderr.write` at `main_window.py:260`. No `open(...)`, `.write(` to a file, `json.dump`, `os.replace`, `mkstemp`, `mkdir`, or `shutil` call exists in either changed module. `RunController`'s sole filesystem touch is the read-only `(directory / name).exists()` comprehension at `run_controller.py:415-417`. |
| 5 | `MainWindow` / `RunController` responsibilities cleanly separated? | **Yes.** `run_controller.py` imports no GUI toolkit (statically guarded); `main_window.py` holds no workflow logic, only widget construction, four production seams (`create_file_dialog`, `create_directory_dialog`, `confirm_overwrite_dialog`, `open_output_folder`), rendering, and button wiring. | `main_window.py:210-247` (seams); `:337-345` (wiring); `run_controller.py:1-40` (module contract). |
| 6 | Desktop Shell still the sole UI-orchestration boundary? | **Yes.** Both new user actions (`export`, `open_output`) are `RunController` methods reachable only via `MainWindow`-wired `ttk.Button` commands. No competing control path added. | `main_window.py:337-345`; `run_controller.py:388`, `:474`. |
| 7 | `ResourceLocator` bypassed anywhere? | **No.** Zero constructions in the diff; the only occurrences of the identifier in `desktop_app/shell/` are docstring prose. The sanctioned single point remains `analysis_service.py:101`. | Grep over `desktop_app/`; `resource_locator.py` absent from the commit. |
| 8 | Any import-time side effect introduced? | **No.** Both new imports (`os` in `main_window.py`, `dataclasses` in `run_controller.py`) are inert. Direct verification: importing `desktop_app.shell.main_window`, `.run_controller`, and `.composition` in a fresh interpreter creates no root, no widget, no service, opens no dialog, launches nothing. | Executed in this session; plus 9 passing import-inertness tests. |
| 9 | Fail-closed behavior preserved? | **Yes.** `_run_export` catches **only** `ExportError` (`run_controller.py:446`); no bare `except`, no catch-all. Any other exception propagates unswallowed, and no success state is ever published on a failure path. `ExportService` itself remains all-or-nothing (`export_service.py:102-108`). | Direct read; `test_an_unexpected_exception_during_export_is_not_swallowed`. |
| 10 | Any direct file I/O that bypasses an existing service? | **No.** See #4. The conflict pre-check is read-only and is behaviourally guarded by `test_export_conflict_check_never_writes_a_file_of_its_own` (byte-comparison of the directory before and after a declined export). | `run_controller.py:415-417`. |
| 11 | Is `os.startfile` confined to the narrow location ADR-0012 D11 permits? | **Yes.** Exactly one real call site in all of `desktop_app/`, inside `open_output_folder`. The only other textual occurrence is module-docstring prose. | Call: `main_window.py:247`; prose: `main_window.py:36`. AST-level guard `test_startfile_appears_only_in_main_window_open_output_folder` independently re-read — it walks `ast.Attribute` nodes, so docstring text cannot produce a false pass or false fail, and it asserts the call's `lineno` falls inside `open_output_folder`'s own span. |
| 12 | Are `subprocess.Popen`, `os.system`, `spawn`, `exec` still constrained by the static guard? | **Yes.** Zero occurrences anywhere in `desktop_app/`. The narrowed `test_no_desktop_module_launches_an_external_program` keeps `Popen`/`system`/`spawnl`/`execv` prohibited in **every** file including `main_window.py`, and relaxes only `startfile`, only for `main_window.py`. The narrowing was independently re-read against the diff and is scoped exactly as claimed — not weakened further. | `tests/test_desktop_app_shell.py:651-672`. |
| 13 | Do ADR-0012 D1–D12 all still hold? | **Yes — all twelve.** See table below. | |

### ADR-0012 D1–D12, independently re-checked against current source

| Decision | Status | Basis |
|---|---|---|
| D1 (V1 stack only; no `war_pro` import) | **Holds** | No `war_pro` import anywhere in `desktop_app/`; guard `test_no_desktop_module_imports_war_pro` re-run passing |
| D2 (Raw Records only; mandatory full four-stage pipeline) | **Holds** | `analyze_file` remains the sole, unconditional entry; no partial-stage path added |
| D3 (Tkinter only) | **Holds** | `main_window.py` remains the only module importing a GUI toolkit; `run_controller.py` statically guarded against it |
| D4 (PyInstaller onedir) | **Not applicable / untouched** | No packaging work exists — correctly so |
| D5 (no code signing in v0.3.0) | **Not applicable / untouched** | No release work exists |
| D6 (no-network boundary) | **Holds** | No network-module import added; guard `test_no_desktop_module_imports_a_network_or_process_launcher` re-run passing |
| D7 (single resource-resolution point) | **Holds** | No new `Path(__file__)`/`sys.frozen`/`sys._MEIPASS`/cwd derivation; guard `test_new_production_code_holds_no_resource_derivation` re-run passing |
| D8 (real user-selected writable output directory; explicit overwrite confirmation before overwriting) | **Holds, and is newly and genuinely implemented.** `directory_dialog` supplies a real directory; `confirm_overwrite` is invoked only on a genuine `Path.exists()` conflict, before any write, with the exact conflicting paths; declining writes zero bytes | `run_controller.py:404-429`; `main_window.py:210-235` |
| D9 (fail-closed error presentation, no swallowing) | **Holds** | Narrow `except ExportError` only; see §6 #9 |
| D10 (pipeline call off the Tk main thread) | **Holds literally.** D10 constrains only "the four-stage pipeline call"; analysis threading is unchanged. Export is deliberately synchronous — a disclosed, reasoned scope decision (Execution Record §2), not a silent gap. See Observation O-b for its one visible consequence. | `run_controller.py:26-32`, `:333` |
| D11 (one narrow, explicit, user-clicked external-launch exception) | **Holds** | Implemented exactly as authorized; see §6 #11 |
| D12 (binary asset release governance gate) | **Not applicable / untouched** | No release work exists |

**Architecture verdict: no boundary violation found. Every constraint C-1 through C-9 in the Work Order §5 independently re-confirmed held.**

## 7. Workflow Evidence

The chain `Validation → Report Preview → Export → Overwrite Confirmation → Explicit Open Output Action` was reconstructed by reading the implementation, not test names or doc prose, and then **executed end to end in this session** against the real `ExportService` with a fake analysis service, to observe actual call ordering and actual on-disk effects.

| Stage | Implementation | Evidence |
|---|---|---|
| Validation | `RunController.select_source()` → `run_analysis()` → worker calls `AnalysisService.analyze_file` exactly once → `_success`/`_validation_error`/`_runtime_error` marshalled back via `after_scheduler` | `run_controller.py:300-315`, `:317-333`, `:335-347`, `:352-382` |
| Report Preview | `ViewState.preview_visible` (`state == SUCCESS and result is not None`) and `ViewState.report_preview_text` (returns `result.morning_report_markdown`, `""` otherwise); rendered into a read-only `tk.Text` | `run_controller.py:197-210`; `main_window.py:138-141`, `:170-174` |
| Export | `RunController.export()` → `directory_dialog()` → conflict pre-check → `_run_export()` → `ExportService.export(...)` | `run_controller.py:388-430`, `:432-462` |
| Overwrite Confirmation | Conflict list built from the four fixed `ExportService` filenames; `CONFIRMING_OVERWRITE` published **before** `confirm_overwrite(conflicts)` is called; declining returns to `NOT_STARTED` with zero writes | `run_controller.py:415-429`; `main_window.py:222-235` |
| Explicit Open Output | `RunController.open_output()`, gated on `open_output_enabled` (`export_state == EXPORTED` exactly), calls the injected seam; production seam is `os.startfile` | `run_controller.py:212-217`, `:464-478`; `main_window.py:238-247` |

**Live execution performed by this review** (real `ExportService`, fake analysis service, temporary directory, instrumented seams):

```
--- first export ---
['DIALOG_CALLED', 'PUBLISH:selecting_directory', 'PUBLISH:exporting', 'PUBLISH:exported']
state=EXPORTED  open_output_enabled=True  output_directory=<A>
files at A: committee_report.json, decision_brief.json, evidence_set.json, morning_report.md
```

The chain genuinely exists, genuinely runs, and genuinely writes exactly the four fixed artifacts through `ExportService` alone.

## 8. F-1 Independent Assessment

**Claim under review (IR-069 F-1):** `export()` publishes the "selecting/waiting" UI state *after*, not before, the directory-selection dialog opens.

**Independently confirmed — and broader than IR-069 stated.**

**Actual call order** (`run_controller.py:401-412`, verbatim structure):

```python
if not self._view.export_enabled:
    return

chosen = self._directory_dialog()
self._publish(
    dataclasses.replace(self._view, export_state=ExportState.SELECTING_DIRECTORY)
)
```

Live instrumentation in this session confirms the ordering empirically: `DIALOG_CALLED` is emitted **before** `PUBLISH:selecting_directory`.

**Consistency with the established `select_source()` pattern:** `select_source()` does the opposite and is correct — it publishes `RunState.SELECTING` at `run_controller.py:307` and only then calls `self._file_dialog()` at `:309`. The two sibling methods therefore disagree on a pattern the module's own docstrings present as uniform. The third dialog seam, `confirm_overwrite`, follows the *correct* order (`CONFIRMING_OVERWRITE` published at `:420-426`, dialog called at `:427`). Two of three correct, one inverted, is the signature of an oversight rather than a design choice — and unlike the synchronous-export decision, this one is nowhere disclosed.

**Does the UI get a chance to repaint?** This review's independent extension of the finding:

- `ExportState.SELECTING_DIRECTORY` — **never observable.** Published only after the modal picker has closed, and immediately superseded within the same callback.
- `ExportState.EXPORTING` — **also never observable**, for a different reason IR-069 did not identify. `_run_export` publishes `EXPORTING` and then calls `ExportService.export(...)` **synchronously on the Tk main thread**, inside a single event-handler callback, with no `update_idletasks()` and no return to the event loop. Tk cannot repaint between the publish and the completion, so the `"Exporting report..."` status is unreachable in production for the same structural reason.
- `ExportState.CONFIRMING_OVERWRITE` — **observable**, because it is published before a modal `messagebox` that pumps the host window's redraw events.

So **two of the five entries in `_EXPORT_STATUS_TEXT` (`run_controller.py:147-155`) are dead strings that no user can ever see.** F-1 is therefore not one inverted statement; it is the visible half of a two-part feedback gap, of which the synchronous-export decision (Observation O-b) is the other half.

**Re-entrancy:** no real double-invocation risk. During the OS folder picker the `export_enabled` guard is stale (still `True`, since the state has not been published), but the native `askdirectory` dialog is modal and blocks the application, so no second click can be delivered. The guard's absence is defect-in-depth, not an exploitable path.

**Test gap:** `test_export_transitions_through_selecting_then_exporting_then_exported` (`tests/…validation_workflow.py:961-999`) asserts the published *sequence* `[NOT_STARTED, SELECTING_DIRECTORY, EXPORTING, EXPORTED]` and passes — while the real ordering defect is invisible to it, because the fake `directory_dialog` is a synchronous lambda and the test never relates the publish order to the dialog-call order. **This test currently provides false assurance about exactly the property it appears to cover.** That is a test-design finding in its own right.

| Dimension | Independent assessment |
|---|---|
| Classification | **Functional defect (UI-state publication ordering) + test gap** — not a pure UX preference. The state machine publishes states it declares meaningful in its own docstrings, at a point where they are structurally unobservable. |
| Data safety | No risk. No write, no wrong directory, no swallowed error. |
| Severity | **Low** |
| Remediation warranted? | **Yes — recommended, non-blocking.** Move the `SELECTING_DIRECTORY` publish above the `self._directory_dialog()` call (mirroring `select_source`), and either publish `EXPORTING` with an explicit repaint before the synchronous write, or delete `EXPORTING`'s status string so the state model stops promising feedback it cannot deliver. The accompanying test must assert *ordering relative to the dialog call*, not just the sequence. |

## 9. F-2 Independent Assessment

**Claim under review (IR-069 F-2):** after a successful export, a cancelled / refused / failed second attempt clears the still-valid prior export state and disables "Open Output Folder".

**Independently confirmed, reproduced live, and root-caused differently from IR-069.**

**Reproduction performed in this session** (real `ExportService`, real files on disk):

```
--- second export (user cancels the folder picker) ---
['DIALOG_CALLED', 'PUBLISH:selecting_directory', 'PUBLISH:not_started']
state=NOT_STARTED        open_output_enabled=False
output_directory retained: <A>        export_result retained: True
files still at A: committee_report.json, decision_brief.json, evidence_set.json, morning_report.md
```

**Actual state transitions.** Every branch of a *new* attempt rewrites `export_state` unconditionally, with no capture of the pre-attempt value:

| Branch | Code | Resulting `export_state` | `open_output_enabled` |
|---|---|---|---|
| Dialog cancelled | `run_controller.py:408-412` | `NOT_STARTED` | `False` |
| Overwrite declined | `run_controller.py:427-431` | `NOT_STARTED` (and `output_directory` already overwritten with the *new*, never-exported directory at `:420-426`) | `False` |
| `ExportError` raised | `run_controller.py:446-455` | `ERROR` | `False` |

`select_source()` by contrast deliberately captures and restores prior state (`current_path = self._view.source_path` at `run_controller.py:306`, republished on cancel at `:312`). `export()` has no equivalent. The asymmetry is the defect.

**Is the prior successful state genuinely still valid?** **Yes.** The four artifacts remain byte-intact at directory A (verified above); `RunController` never touches a previously-exported directory during a different directory's attempt.

**Root cause — deeper than the disabled button.** `ViewState`'s own docstrings assert that export progress is a coherent unit, but `dataclasses.replace` patches `export_state` while leaving `output_directory` and `export_result` untouched. The result is a `ViewState` that is **internally inconsistent in ways the type claims are impossible**:

- after a cancelled second attempt: `export_state == NOT_STARTED` **and** `export_result is not None`;
- after a declined overwrite: `output_directory` points at a directory nothing was ever exported to, while `export_result.output_directory` still points at A;
- after a failed second attempt: `export_state == ERROR`, `output_directory` = the failed directory, `export_result` = the *previous, successful* result.

The disabled button is a symptom; the broken invariant `export_result is not None ⟺ export_state == EXPORTED` is the defect. IR-069 framed this as a missing "restore prior state" pattern, which is a valid remediation but under-states what is actually wrong.

**Availability regression?** **Yes, real.** The user loses the one-click route back to a directory they successfully exported to, through an action (cancelling a picker) that changed nothing.

**Data-loss or wrong-folder risk?** **None, and this review verified the reason rather than assuming it.** `open_output_enabled` is gated on `export_state == EXPORTED` *exactly*, and the only transition into `EXPORTED` is `_run_export`'s success path, which sets `output_directory` from `export_result.output_directory` (`run_controller.py:456-462`). No reachable state has `open_output_enabled is True` with a stale or wrong `output_directory`. The inconsistency is latent, not exploitable — today. It becomes exploitable the moment any future code reads `output_directory` or `export_result` outside the `EXPORTED` gate.

**Existing test coverage:** **none.** No committed test exercises "successful export, then a second cancelled / declined / failed attempt." The Cancel Flow tests (`:1084`, `:1098`) both start from a fresh `NOT_STARTED`, so the regression is outside every existing assertion.

| Dimension | Independent assessment |
|---|---|
| Classification | **Real state-machine defect** — broken `ViewState` invariant, surfacing as an availability regression |
| Severity | **Low-to-Moderate.** Low on user-visible impact and zero on data safety; Moderate on state-model correctness, because the invariant break is latent and the gating that currently contains it is one refactor away from not containing it. |
| Remediation warranted? | **Yes.** This review treats F-2 as the stronger of the two and recommends it be remediated (not merely accepted) before ET-061 is Closed. Correct fix: make export-progress transitions replace the *whole* export triple (`export_state`, `output_directory`, `export_result`) coherently — restoring the prior triple on cancel/decline, and clearing `export_result` when entering `ERROR` — rather than patching one field. Add tests for the second-attempt cancel, decline, and error paths. |

## 10. Additional Findings

Produced by an adversarial pass beyond F-1 and F-2. **F-3 is the most consequential finding in this review and was reached by neither IR-068 nor IR-069.**

### F-3 — REQ-12212 is mis-attributed in ET-061's Execution Record (over-claim against the wrong requirement ID)

ET-061's Execution Record §3 states:

> `| REQ-12212 | An explicit "open output folder" action now exists and is test-guarded to fire only after a completed export… |`

**RCR-007 (Approved), the authoritative requirement basis, defines REQ-12212 as something else entirely** (`tasks/RCR-007-windows-desktop-mvp-authorization.md:40`):

> `REQ-12212 | The Desktop App SHALL be packaged using PyInstaller --onedir mode; it SHALL NOT be packaged using --onefile without a superseding architecture decision.`

REQ-12212 is a **packaging** requirement, tied to ADR-0012 **D4/D12**, not to D11. This is corroborated across the Repository's own committed record without exception:

- `tasks/IR-048-…md:21` — "Decision 4 — PyInstaller `--onedir`… | **D4, D12; REQ-12212**"
- `tasks/ET-058-…work-order.md:115` — "REQ-12212 | Packaging is phase 6; **explicitly forbidden here**"
- `tasks/ET-058-…execution-record.md:295` — "REQ-12212 | **Not satisfied** — no packaging of any kind"
- `tasks/ET-059-…execution-record.md:172` — REQ-12212 listed under "no packaging… none touched"
- `spec/04-requirements-catalog.md:56` and `spec/governance/traceability-matrix.md:407` — REQ-12212 grouped with REQ-12214..12217 as **not implemented**, in the packaging/release cluster
- `tasks/GOV-012-…work-order.md:31` — "R-4 | REQ-12212… SHALL remain **not implemented**"

**No packaging artifact exists at HEAD.** No `.spec` file, no `build/`, no `dist/`, no binary, no `pyproject.toml` change — independently confirmed, and guarded by the still-passing `test_no_packaging_artifact_was_introduced`. **REQ-12212 has not advanced by any amount.**

The requirement that the "open output folder" action actually evidences is **REQ-12222** ("SHALL NOT open an external URL or launch an external program except as a direct, explicit result of the user's own in-the-moment action on a control the user just activated") together with ADR-0012 **D11**. REQ-12222 is already registered as *implemented at source level*; ET-061 **preserves** it under a newly-added launch path rather than advancing it — a materially different and much weaker claim than the one recorded.

**Provenance.** The error did not originate in ET-061. `tasks/ET-060-…execution-record.md:141` already predicted the ET would "advance REQ-12212"; ET-061's Execution Record §3 adopted that framing; **IR-068 did not catch it**; and **IR-069 §5 repeated it verbatim** ("REQ-12212: … **Sufficient evidence for advancement exists** for the folder-opening interpretation"). Three governance documents now carry the same misattribution — which is precisely the failure mode a same-session review chain cannot catch, and the clearest single justification for the organization-independent tier existing at all.

**Why this matters, concretely.** ET-061's §3 table is explicitly written as "evidence for a future GOV reconciliation… to independently re-derive and register". GOV-009 through GOV-012 all consumed the preceding ET's evidence table as their primary input. A GOV-013 that follows that precedent mechanically would promote **REQ-12212 — a release-gate packaging requirement — on the strength of a GUI button**, falsifying the v0.3.0 release boundary in the Catalog and Matrix. That is an unauthorized requirement-status promotion with release-gate consequences, one hop away.

| Dimension | Assessment |
|---|---|
| Classification | **Governance / traceability defect — over-claim ("high-report") against a specific requirement ID**, in a committed artifact |
| Severity | **Moderate** |
| Blocking? | **Blocking for ET-061 Closure and for GOV-013's input set.** Not blocking for the code, which is correct and violates nothing. |
| Remediation | The Execution Record is committed and, by this Repository's sealing precedent (ET-058/ET-059 records are treated as sealed once reviewed), should **not** be edited retroactively. The correction belongs in a governance record: GOV-013 (or a remediation Work Order) must explicitly reject ET-061 §3's REQ-12212 row, re-map that evidence to **REQ-12222 / ADR-0012 D11 (preserved, not advanced)**, and restate REQ-12212 as **not implemented**. |

### F-4 — ET-061's declared origin-of-scope is not present in committed history

ET-061's Work Order §1 records "Origin of scope: ET-060's Execution Record §'ET-061 Scope'", and both the Work Order and Execution Record cite ET-060 and IR-067 throughout their Traceability lines. **All three of those artifacts are untracked** and absent from git history entirely (§3). ET-061's commit parent is `e6f9325` (IR-066), so a reader reconstructing the chain from committed history alone finds ET-061 appearing with no committed predecessor for its stated origin — a break in the otherwise unbroken ET→IR commit chain running from `d6035e1` through `e6f9325`.

| Dimension | Assessment |
|---|---|
| Classification | Traceability gap in the commit record |
| Severity | **Low** |
| Blocking? | **Non-blocking** for ET-061 itself. Pre-existing — it was already true before ET-061 was authored, and ET-061 was expressly forbidden from modifying ET-060/IR-067. |
| Remediation | Committing ET-060/IR-067 (and, in due course, IR-069) is a separate governance decision, outside this review's authority to make or perform. |

### Observations

| ID | Observation |
|---|---|
| O-a | Two of five export status strings (`"Waiting for output folder selection..."`, `"Exporting report..."`, `run_controller.py:149-151`) are unreachable in production — see §8. Dead user-facing strings in a state machine whose docstrings present them as live feedback. |
| O-b | Export runs synchronously on the Tk main thread. This is disclosed and reasoned (Execution Record §2) and holds literally against ADR-0012 D10 and REQ-12221, both of which constrain only the *pipeline* call. This review agrees it is not a defect — but records that it is the direct cause of `EXPORTING` being unobservable (O-a), a consequence the disclosure did not anticipate. Re-assessment is warranted if export ever targets a slow or network directory. |
| O-c | An unexpected (non-`ExportError`) exception during export leaves `export_state` latched at `EXPORTING` permanently, disabling export until a new analysis run. This is **deliberate and test-asserted** (`test_an_unexpected_exception_during_export_is_not_swallowed:1276` asserts exactly this), and mirrors ET-059's already-reviewed `RUNNING`-latch behaviour. Disclosed, consistent, not a new defect. |
| O-d | `RunController`'s conflict pre-check uses the **unresolved** dialog path (`run_controller.py:415-417`) while `ExportService.export` calls `Path(...).resolve()` first (`export_service.py:92`). Where the two disagree (symlinked or relative paths), the residual behaviour is fail-closed: an unseen conflict causes `ExportError` from `ExportService`'s own `overwrite=False` guard rather than a silent overwrite. Informational; no change recommended. |
| O-e | REQ-12209's "SHALL **automatically** write all four artifacts" is satisfied only under the reading "all four together, in one action, without the user managing inter-stage file relationships" — which is ADR-0012 D2's own stated rationale. Under a literal reading, nothing is written automatically: the user must click "Export Report…". The narrower reading is defensible and consistent with D8's user-selected-directory requirement, but a future GOV should **state the adopted interpretation explicitly** rather than leave it implicit in an evidence table. |
| O-f | `MainWindow` passes `services.export` positionally into `RunController` without validation; `ApplicationServices(export=None)` remains constructible and would fail only at the moment of export, not at composition. Production is unaffected (`composition.py:82` always builds a real `ExportService`) and existing tests rely on this laxity. Informational. |
| O-g | Only the "open output folder" variant of ADR-0012 D11 was implemented, not "open report". The narrower of D11's two named examples; consistent with minimal scope. Not an oversight. |

## 11. Requirements and Traceability Audit

Verbatim requirement text is taken from **RCR-007 (Approved)**, the authoritative basis named by ADR-0012 and by the Catalog itself. Catalog and Matrix statuses are read at HEAD (Catalog v1.14.0, both byte-identical across `HEAD~1..HEAD`).

### REQ-12209

| Field | Finding |
|---|---|
| Requirement text (verbatim) | "The Desktop App SHALL automatically write all four artifacts (Evidence Set JSON, Decision Brief JSON, Committee Report JSON, Morning Report Markdown) produced by a successful run to the user-selected output directory." |
| Design evidence | ADR-0012 D2 (all four artifacts written automatically to the user-selected directory), D8 (real user-selected writable directory) |
| Implementation evidence | `run_controller.py:388-462` (`export`/`_run_export`) → `export_service.py:85-132` writes all four fixed filenames; `main_window.py:210-219` (`create_directory_dialog`) supplies the user-selected directory |
| Test evidence | `test_a_successful_export_writes_exactly_the_four_fixed_artifacts` (`:1398`, against the **real** `ExportService`, asserting the directory contains exactly the four names); `test_export_with_no_conflicts_calls_export_service_with_overwrite_false` (`:942`); independently re-executed live by this review |
| Review evidence | IR-049 (ET-055 write-side); IR-068 (session-level); IR-069 (non-independent); **IR-070 (this review, organization-independent)** |
| Catalog stated status | "REQ-12209/12211 have their write-side mechanics … in ET-055" — i.e. component-level only, **no caller registered** |
| Matrix stated status | Same; the range row states "No complete user workflow, report preview interaction, or export interaction UI exists" |
| Actual engineering state | **Advanced at source level.** The write-side mechanics now have a genuine, user-triggered caller, exercised end to end against the real service. Not binary/release verified. |
| Intentional under-claim? | **Yes** — the Catalog is one ET behind by design; ET-061 was forbidden from editing it |
| Over-claim? | **None** |
| Traceability gap | Open — no registry line records the ET-061 caller |

### REQ-12210

| Field | Finding |
|---|---|
| Requirement text (verbatim) | "The Desktop App SHALL obtain explicit user confirmation before overwriting any existing file at its output location." |
| Design evidence | ADR-0012 D8, second sentence |
| Implementation evidence | Conflict detection `run_controller.py:415-417`; `CONFIRMING_OVERWRITE` published **before** the prompt `:420-427`; decline path writes nothing `:428-431`; production prompt `main_window.py:222-235` lists every conflicting filename |
| Test evidence | `test_existing_target_file_triggers_confirm_overwrite_with_the_conflicting_path` (`:1126`); `test_confirmed_overwrite_calls_export_service_with_overwrite_true` (`:1148`); `test_no_conflict_never_invokes_confirm_overwrite` (`:1170`); `test_declining_the_overwrite_confirmation_returns_to_not_started_with_no_export_call` (`:1098`); `test_export_conflict_check_never_writes_a_file_of_its_own` (`:1361`, byte-comparison) |
| Review evidence | IR-068; IR-069; **IR-070** |
| Catalog stated status | "REQ-12210's user-confirmation surface … remain **not implemented**" |
| Matrix stated status | Identical wording |
| Actual engineering state | **Implemented at source level.** The confirmation surface genuinely exists, fires only on a real conflict, and genuinely gates the write. Both registries are now **factually wrong** on this line. |
| Intentional under-claim? | **Yes** — same mechanism as REQ-12209 |
| Over-claim? | **None** |
| Traceability gap | Open, and the sharpest of the four: a committed registry statement is now false |

### REQ-12211

| Field | Finding |
|---|---|
| Requirement text (verbatim) | "The Desktop App SHALL write every output only to a real, user-selected, writable directory; it SHALL NOT write output to a PyInstaller temporary extraction path." |
| Design evidence | ADR-0012 D8, first sentence |
| Implementation evidence | The **only** write path in `desktop_app/` is `export_service.py`, whose target is the directory handed in from `create_directory_dialog` (`main_window.py:218`); no `sys._MEIPASS`/frozen-path derivation exists anywhere in `desktop_app/shell/` |
| Test evidence | `test_a_successful_export_writes_exactly_the_four_fixed_artifacts` (`:1398`); `test_new_production_code_holds_no_resource_derivation` (pre-existing, re-passed); `test_export_conflict_check_never_writes_a_file_of_its_own` (`:1361`) |
| Review evidence | IR-049; IR-050/IR-051 (D7 boundary); IR-068; IR-069; **IR-070** |
| Catalog stated status | Grouped with REQ-12209: write-side mechanics only, in ET-055 |
| Matrix stated status | Same |
| Actual engineering state | **Advanced at source level.** Not binary verified — the "not a PyInstaller temp path" half of the requirement cannot be fully discharged until a frozen build exists (the same open condition as REQ-12213). |
| Intentional under-claim? | **Yes** |
| Over-claim? | **None** |
| Traceability gap | Open; note the binary-level half remains genuinely unsatisfiable today |

### REQ-12212

| Field | Finding |
|---|---|
| Requirement text (verbatim) | "The Desktop App SHALL be packaged using PyInstaller `--onedir` mode; it SHALL NOT be packaged using `--onefile` without a superseding architecture decision." |
| Design evidence | ADR-0012 **D4** (and D12 for the release gate) — **not D11** |
| Implementation evidence | **None.** No `.spec` file, no `build/`, no `dist/`, no binary, no packaging dependency. `pyproject.toml` untouched. |
| Test evidence | `test_no_packaging_artifact_was_introduced` and `test_pyproject_declares_no_gui_or_packaging_dependency` — both re-executed, both passing, both confirming **absence** |
| Review evidence | IR-048 (maps REQ-12212 to D4/D12); IR-051; **IR-070** |
| Catalog stated status | **Not implemented** |
| Matrix stated status | **Not implemented** |
| Actual engineering state | **Not implemented — unchanged by ET-061.** Correct as registered. |
| Intentional under-claim? | No |
| **Over-claim ("high-report")** | **YES — see Finding F-3.** ET-061's Execution Record §3 claims REQ-12212 evidence from the "open output folder" action; IR-069 §5 repeats and endorses the claim. Both are wrong: that action evidences **REQ-12222 / ADR-0012 D11 (preserved, not advanced)**. This is the one over-claim in the ET-061 chain, and the only finding in this review that is blocking. |
| Traceability gap | **Inverted risk**: the registries are *correct* and the ET/IR evidence table is *wrong*. A GOV-013 that trusts the ET table over RCR-007 would corrupt a correct registry. |

### Catalog staleness classification (explicitly requested)

`spec/04-requirements-catalog.md:56` still contains:

> "REQ-12210's user-confirmation surface, REQ-12212, and REQ-12214..12217 remain **not implemented**. **No complete user workflow, report preview, or export interaction exists.**"

Against HEAD's committed code, the emphasized sentence is **false**, and the REQ-12210 clause is **false**. The Matrix (`spec/governance/traceability-matrix.md:407`) carries equivalent wording ("No complete user workflow, report preview interaction, or export interaction UI exists") and is equally false.

**Classification: intentional governance under-claim that has now become a stale statement — not a governance defect.** The reasoning, kept separate from ET-061's own account of itself:

1. The staleness is **mechanically caused** by ET-061's Work Order §4/C-7 prohibition on touching either registry — a prohibition this review independently judges correct, since an implementing ET editing its own requirement registry is precisely what GOV-009 was created to remediate.
2. The direction of error is **under-claim, never over-claim**: both registries under-state what exists. No release, binary, or capability claim is inflated anywhere.
3. It follows the Repository's **own established and repeatedly validated cycle** — ET → session-level IR → organization-independent IR → GOV reconciliation — five times over (GOV-009 through GOV-012). IR-064 found the identical staleness after ET-059 and classified it the same way; GOV-012 then discharged it.

**Blocking status: non-blocking for ET-061's approval; blocking for anything downstream that treats the registries as authoritative** — which is exactly ET-062's scope derivation. It must be discharged by GOV-013 before ET-062 planning, or ET-062 will be forced to re-derive requirement state from raw source, repeating the gap IR-064 §15 and GOV-012 §9 already warned against.

**Registries confirmed untouched by ET-061.** No unauthorized promotion occurred in either file.

## 12. Validation Results

All runs executed in this session, in the repository's existing environment (`.venv/Scripts/python.exe`, **Python 3.14.2**). **No package was installed, upgraded, or removed.** No claimed result from ET-061, IR-068, or IR-069 was substituted for an actual execution.

| # | Command | Result | Duration |
|---|---|---|---|
| 1 | `python -m pytest -q` (repository root) | **527 passed, 1 skipped, 2 warnings** | 1.93 s |
| 2 | `python -m pytest -q -k desktop` | 278 passed, 1 skipped, 249 deselected, 2 warnings | 1.21 s |
| 3 | `python -m pytest -q tests/test_desktop_app_shell_validation_workflow.py` (ET-061 focus) | 63 passed | 0.26 s |
| 4 | `python -m pytest -q tests/test_desktop_app_shell.py` | 115 passed | 0.40 s |
| 5 | `python -m pytest -q tests/test_desktop_app_shell_startup_errors.py` | 14 passed | 0.21 s |
| 6 | `python -m pytest -q tests/test_desktop_app_export_service.py` | 17 passed | 0.24 s |
| 7 | `python -m pytest -q tests/test_desktop_app_analysis_service.py` | 11 passed | 0.09 s |
| 8 | `python -m pytest -q tests/test_desktop_app_analysis_service_resource_resolution.py` | 16 passed | 0.14 s |
| 9 | `python -m pytest -q tests/test_desktop_app_resource_locator.py` | 42 passed, 1 skipped | 0.29 s |
| 10 | `python -m pytest -q -k "startfile or launches_an_external or imports_no_v1_engine or resource_derivation or gui_toolkit or war_pro or network_or_process or packaging_artifact or pyproject_declares"` (architecture-boundary + static guards) | 92 passed, 436 deselected | 0.56 s |
| 11 | `python -m pytest -q -k "import_time or inert or construction_calls_no or never_invoked_at_construction or file_dialog_is_not_invoked"` (import inertness / startup) | 9 passed, 519 deselected | 0.38 s |
| 12 | `python -c "import desktop_app.shell.main_window, .run_controller, .composition"` | Import succeeded with no root, no widget, no service, no dialog, no launch | < 1 s |
| 13 | `git diff --check` | Clean, exit 0 | — |
| 14 | `python -m pip check` | "No broken requirements found." (read-only; no install performed) | — |

**Skip reason** (the single skip, in run 1, 2 and 9): `tests/test_desktop_app_resource_locator.py:212` — *"symlink creation not permitted in this environment"*. Environmental, pre-existing, unrelated to ET-061.

**Warning reason** (both warnings, identical, in run 1): `tests/test_knowledge_repository_runtime.py:7` — `DeprecationWarning: jsonschema.RefResolver is deprecated as of v4.18.0`. Pre-existing, unrelated to ET-061, emitted twice at collection.

**The claimed "527 passed, 1 skipped, 2 warnings" is reproduced exactly.** The desktop-file sum (63 + 115 + 14 + 17 + 11 + 16 + 42 = 278 passed, 1 skipped) matches the `-k desktop` collection independently.

**Test-quality note (Test Reviewer role):** all 29 new cases were read, not merely counted. They contain genuine behavioural assertions — no tautologies, no placeholders. Every one of the Work Order §6 categories is represented by real coverage. Two qualifications: (i) `test_export_transitions_through_selecting_then_exporting_then_exported` provides **false assurance** about the very ordering F-1 breaks (§8); (ii) no test exercises a second export attempt after a successful one, leaving F-2 entirely uncovered (§9).

## 13. Findings and Observations

| ID | Severity | Type | Blocking | Summary |
|---|---|---|---|---|
| **F-1** | Low | Functional defect + test gap | No | `export()` calls `directory_dialog()` before publishing `SELECTING_DIRECTORY`, inverting `select_source()`'s established pattern. Combined with the synchronous export, **two of five export status strings are unreachable in production**. The test that appears to cover the ordering cannot detect it. |
| **F-2** | Low-to-Moderate | State-machine defect | No | A cancelled / declined / failed export attempt *after* a successful one unconditionally rewrites `export_state`, disabling "Open Output Folder" for a still-valid export and leaving `ViewState` internally inconsistent (`export_result` non-`None` while `export_state == NOT_STARTED`). No data loss and no wrong-folder risk — verified, not assumed. Untested. |
| **F-3** | **Moderate** | **Governance / traceability defect (over-claim)** | **Yes** | ET-061's Execution Record §3 claims REQ-12212 evidence for the "open output folder" action. RCR-007 defines REQ-12212 as **PyInstaller `--onedir` packaging**, which does not exist at HEAD. The correct mapping is REQ-12222 / ADR-0012 D11 (**preserved**, not advanced). Originated in ET-060, missed by IR-068, repeated by IR-069. Would cause an unauthorized release-gate promotion if GOV-013 consumes the table unchecked. |
| **F-4** | Low | Traceability gap | No | ET-061's declared origin (ET-060) and its session-level chain (IR-067, IR-069) are untracked and absent from git history; ET-061 cannot be fully traced from committed history alone. Pre-existing; ET-061 was forbidden from touching them. |
| O-a … O-g | — | Observations | No | See §10. |

**Conditions attached to this review's approval:**

| ID | Condition |
|---|---|
| **C-1** | Before any GOV-013 reconciliation registers ET-061's evidence, F-3 must be discharged: a governance record must explicitly reject ET-061 Execution Record §3's REQ-12212 row, re-map that evidence to **REQ-12222 / ADR-0012 D11 (preserved, not advanced)**, and restate **REQ-12212 as not implemented**. The committed Execution Record should be superseded by record, not retroactively edited. |
| **C-2** | Before ET-061 is Closed, **F-1 and F-2 must each be either remediated under an authorized remediation Work Order, or explicitly accepted with a recorded rationale** in a governance artifact. This review's recommendation is: remediate F-2 (invariant break), remediate F-1 (cheap, and it removes two dead UI strings), and add the three missing tests (ordering-relative-to-dialog; second-attempt cancel; second-attempt error). |

## 14. Decision

```
Conditionally Approved
```

**Basis.** The engineering work is genuinely sound and this review found no reason to doubt it: the `Validation → Report Preview → Export → Overwrite Confirmation → Explicit Open Output Action` chain exists in the committed code, was executed end to end by this reviewer against the real `ExportService`, delegates all analysis to `AnalysisService` and all writing to `ExportService` with no duplication of either, leaves `ResourceLocator`, `composition.py`, the Catalog, the Matrix, and `pyproject.toml` untouched, holds every ADR-0012 decision D1–D12, confines `os.startfile` to the single function D11 authorizes with an AST-level guard behind it, and passes a reproduced **527 passed / 1 skipped / 2 warnings** regression run.

This review nonetheless **departs from IR-068's and IR-069's "Approved with Observation"**, and did so on evidence neither of them surfaced. F-1 and F-2 are real, and this review confirms them independently — but on their own they would indeed sit at "Approved with Observation": both are narrow, non-boundary, non-data-loss defects in a secondary repeated-attempt path.

**F-3 is what changes the decision.** A committed governance artifact claims requirement evidence against the wrong requirement ID, and the requirement in question is a **release-gate packaging requirement** whose registry status is currently correct. The Repository's own precedent is that each GOV reconciliation consumes the preceding ET's evidence table; consumed unchecked, this one would promote REQ-12212 on the strength of a GUI button and falsify the v0.3.0 release boundary in both registries. Under EDS-IR-001's Approval rule — *"An IR MAY be Approved only when no blocking finding remains"* — that is a blocking finding, and a clean Approval is not available. It is equally not a Not Approved: nothing in the code is wrong, no boundary is violated, and the defect is a documentation-to-registry mapping error that a single governance record can fully discharge. **Conditionally Approved**, on conditions C-1 and C-2, following the IR-051 precedent (Conditionally Approved, conditions later discharged by GOV-009).

Recorded plainly: F-3 was missed by the same-session review chain and found by the organization-independent tier. That is the tier working as designed, and it is the strongest available argument for keeping it.

## 15. Closure Recommendation

| Question | Answer |
|---|---|
| 1. Can ET-061 be formally treated as organization-independently reviewed now? | **Yes.** IR-070 discharges the organization-independent review obligation IR-068 §O-1 and IR-069 §O-1 both left open. ET-061 has now received both tiers. |
| 2. Can ET-061 be Closed? | **No — not by this review.** Closure requires C-1 and C-2 discharged. ET-061 remains **Complete — organization-independently reviewed, Conditionally Approved, not Closed**. |
| 3. Does F-1 require remediation? | **Recommended, non-blocking.** Low severity; should be bundled with F-2 rather than deferred, since the fix is a two-line reordering plus an honest test. |
| 4. Does F-2 require remediation? | **Yes** — this review treats remediation (not silent acceptance) as the expected disposition, because the defect is a broken `ViewState` invariant whose current containment depends on one gating expression. Explicit, recorded acceptance is an acceptable alternative; silence is not. |
| 5. Must a remediation Work Order be created first? | **Yes**, before ET-061 Closure — covering F-1, F-2, and the three missing tests. **This review has not created it and is not authorized to.** |
| 6. Can GOV-013 proceed as the next governance candidate? | **Yes — it remains the correct next governance step**, on the GOV-009..GOV-012 precedent, and it is the right instrument to discharge C-1. It **must not** mechanically adopt ET-061 Execution Record §3; it must re-derive every REQ mapping from **RCR-007** and explicitly reject the REQ-12212 row. |
| 7. Must GOV-013 wait for remediation? | **Not strictly, but the safer sequencing is remediation first.** Every one of GOV-009..GOV-012 followed a *Closed* ET. A GOV-013 opened against a Conditionally-Approved ET would have to register requirement evidence for code with two known open defects — recordable, but it inverts the established order for no benefit. **Recommended order: remediation Work Order → ET-061 Closure → GOV-013.** |
| 8. Are ET-062's preconditions satisfied? | **No.** Three gates remain: (a) F-1/F-2 disposition; (b) ET-061 Closure; (c) GOV-013 reconciliation, without which any ET-062 scope derivation must re-derive REQ-12209..12212's true state from raw source instead of an authoritative registry — the exact one-cycle-early gap IR-064 §15 and GOV-012 §9 warned against. The organization-independence gate that IR-069 §10 listed as gate (1) **is now discharged by this review.** |

## 16. Recommended Next Action

In order, none of them performed by this review:

1. **Create a remediation Work Order** (e.g. ET-061-R1) scoped to `desktop_app/shell/run_controller.py` and `tests/test_desktop_app_shell_validation_workflow.py` only, covering: publish `SELECTING_DIRECTORY` before the dialog call (F-1); make export-progress transitions replace the whole `export_state`/`output_directory`/`export_result` triple coherently, restoring the prior triple on cancel/decline (F-2); resolve or remove the unreachable `EXPORTING` status string (O-a); and add three tests — ordering relative to the dialog call, second-attempt cancel after success, second-attempt error after success.
2. **Discharge C-1 by governance record** — GOV-013, or a short correction record if it precedes GOV-013 — restating REQ-12212 as not implemented and re-mapping ET-061's open-output evidence to REQ-12222 / ADR-0012 D11 (preserved, not advanced).
3. **Close ET-061** once C-1 and C-2 are discharged, citing IR-068 (session-level), IR-070 (organization-independent), and the remediation record.
4. **Authorize GOV-013** — post-ET-061 requirements and traceability reconciliation — re-deriving REQ-12209/12210/12211 from source and RCR-007, correcting the Catalog's and Matrix's now-false "No complete user workflow, report preview, or export interaction exists" and "REQ-12210's user-confirmation surface … not implemented" statements, and explicitly stating the adopted reading of REQ-12209's "automatically" (O-e).
5. **Only then** consider ET-062 scope derivation.
6. **Separately**, decide the disposition of the untracked ET-060, IR-067, and IR-069 artifacts (F-4). This is a governance decision, not an engineering one.

## 17. Explicit Non-Actions

This review was read-only. The following were **not** done:

| Non-action | Confirmed |
|---|---|
| Production code modified | **No** — `git diff HEAD -- desktop_app` empty |
| Any test modified | **No** — `git diff HEAD -- tests` empty |
| Any defect fixed | **No** — F-1, F-2, F-3, F-4 all left exactly as found |
| Requirements Catalog modified | **No** — `spec/04-requirements-catalog.md` untouched, v1.14.0 |
| Traceability Matrix modified | **No** — `spec/governance/traceability-matrix.md` untouched |
| GOV-013 created | **No** |
| ET-062 created | **No** |
| Remediation Work Order created | **No** |
| ADR / RCR modified | **No** |
| ET-060 / IR-067 / IR-069 / any untracked file modified or deleted | **No** — all five untracked entries left byte-identical |
| `wheelhouse/` touched | **No** |
| `git add` / staging | **No** |
| `git commit` | **No** |
| `git push` | **No** |
| Tag created | **No** |
| Working tree cleaned (`git clean` / `checkout --` / `reset --hard`) | **No** |
| Package installed, upgraded, or removed | **No** — `pip check` was read-only; all tests ran in the pre-existing `.venv` |
| Files created by this review | **Exactly one:** `tasks/IR-070-organization-independent-review-of-et-061-desktop-report-preview-and-export-workflow.md` (this file), left **untracked and uncommitted** |

## Traceability

IR-070 (this review — **organization-independent**, discharging the second-tier review obligation left open by IR-068 §O-1 and IR-069 §O-1); ET-061 (**Complete — organization-independently reviewed, Conditionally Approved, not Closed**), Work Order and Execution Record both treated as objects under review; ET-061 commit `61c7c469e49b786d87e97bb1c522e6335201c985`, parent `e6f9325bd14269ffef24925d19ed15576d432206`; IR-068 (**session-level**, accurate self-disclosure, treated as evidence not authority, unmodified); IR-069 (**session-level by its own §0 disclosure**, untracked, treated as evidence not authority, unmodified); ET-060 and IR-067 (untracked, unmodified — see F-4); GOV-012 (Closed, IR-065 session-level, IR-066 organization-independent — unmodified); ADR-0012 (**Accepted**, unmodified) D1–D12, with **D4/D12 ≠ D11** established as the basis of F-3; RCR-007 (**Approved**, unmodified) as the authoritative text of REQ-12201..12222, specifically REQ-12209/12210/12211/12212/12222; DOC-004 **v1.14.0** (`spec/04-requirements-catalog.md`, unmodified, stale by design); `spec/governance/traceability-matrix.md` (GOV-001, unmodified, stale by design); `spec/governance/eds-001/review-standard.md` (EDS-IR-001) as the applied Approval rule; independence standard by precedent from IR-056, IR-060, IR-064, IR-066; Conditionally-Approved precedent from IR-051; **GOV-013 (recommended, not authorized, not created)**; **ET-061 remediation Work Order (recommended, not authorized, not created)**; **ET-062 (not authorized, not created, preconditions not satisfied — see §15)**.
