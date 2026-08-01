# IR-069 - Independent Review of ET-061 Desktop Validation Workflow and Error Presentation

| Field | Value |
|---|---|
| Status | **Approved with Observation** |
| Date | 2026-07-30 |
| Review independence — read before trusting the title | See §0 below. This is **not** organizationally independent by this Repository's own established standard, despite the requesting instruction's framing. Disclosed plainly rather than left implicit. |

## 0. Review independence — a disclosure this review owes the same honesty the repository's own pattern requires

This review was produced in direct continuation of the same conversation, session, and agent that authored ET-061's Work Order, Execution Record, and IR-068. The requesting instruction explicitly directed this review to disregard prior conclusions, not trust the ET-061 Completion Summary, and re-derive every fact from the Repository — and every finding below **was** independently re-derived: fresh `git` inspection, fresh source reads, a fresh full regression run, and direct adversarial reasoning about the actual committed code rather than the prose describing it.

But re-deriving facts carefully is not the same thing as organizational independence. This Repository's own established standard — disclosed identically by IR-063, IR-059, IR-055, IR-065, IR-067, and IR-068 for themselves — is that a review is **session-level**, not organization-independent, when it is "produced in the same working session, by the same agent" as the artifact it reviews. That is exactly this review's actual circumstance. Labeling this document "Independent Review" in its title (per the requesting instruction's own wording) does not change that fact, and this review will not let the title imply more rigor-of-provenance than actually exists. A genuinely organization-independent review of ET-061 — one with no authorship stake in it — remains **not yet performed**, exactly as GOV-009 through GOV-012's own two-tier pattern (session-level review, then a separate organization-independent review) would require before ET-061 could be considered independently closed.

Everything below is a rigorous, skeptical, fact-re-derived review. It is offered as that, not as the second tier this Repository's own governance pattern actually calls for.

## 1. Repository Baseline

Independently re-verified via fresh `git` commands, not accepted from ET-061's Execution Record:

| Check | Value |
|---|---|
| Root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` |
| Branch | `main` |
| HEAD | `61c7c469e49b786d87e97bb1c522e6335201c985` — `feat(desktop): add report preview and export workflow` |
| Parent | `e6f9325bd14269ffef24925d19ed15576d432206` (the IR-066 commit) |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` (the v0.2.0 release commit — stale local remote-tracking ref, unchanged since before this session; not evidence of anything wrong) |
| Ahead / behind | `main` ahead of `origin/main` by **20** commits, behind by 0 |
| Tags | `v0.1.0`, `v0.2.0` — neither at HEAD |
| Working tree | `git status --short` = three untracked ET-060/IR-067 files (unchanged, uncommitted since before ET-061, and confirmed untouched by this review) plus `?? wheelhouse/` |
| Latest commit | Matches HEAD above; `git show --name-status HEAD` lists exactly the seven files ET-061's Execution Record claims: `desktop_app/shell/main_window.py`, `desktop_app/shell/run_controller.py`, `tasks/ET-061-*-execution-record.md`, `tasks/ET-061-*-work-order.md`, `tasks/IR-068-*.md`, `tests/test_desktop_app_shell.py`, `tests/test_desktop_app_shell_validation_workflow.py` — no more, no fewer |

**Verdict: the current Repository state is consistent with what ET-061 claims. No discrepancy found in baseline identity.**

## 2. Architecture Reconstruction

Re-read `desktop_app/shell/run_controller.py` and `desktop_app/shell/main_window.py` in full at their current committed content (confirmed byte-identical between working tree and `HEAD` before reading — no uncommitted drift). Re-read ADR-0012 (Accepted) in full, independently of ET-061's own restatement of it.

**Workflow chain, independently traced through the actual code, not the docstrings describing it:**

- `RunController.select_source()` → `RunController.run_analysis()` (worker calls `AnalysisService.analyze_file` exactly once, `run_controller.py:339`) → on success, `ViewState.preview_visible`/`report_preview_text` expose the result → `RunController.export()` → conflict pre-check → `RunController._run_export()` (calls `ExportService.export` exactly once, `run_controller.py:445`) → `RunController.open_output()` (calls the injected `open_output` seam only when `export_state == EXPORTED`).
- **The chain genuinely exists in the code**, not merely in prose. Confirmed by direct read, not by trusting the Execution Record's diagram.

## 3. Governance Reconstruction

- ET-061 Work Order: Status `Authorized for execution by this session's own instruction`. Confirmed this is an honest characterization — no Repository-resident authorization artifact predates it (same structural pattern as every GOV-008..012 cycle).
- ET-061 Execution Record: Status `Complete — independent review pending`. Confirmed accurate — no claim of closure exists in it.
- IR-068: Status `Approved with Observation`, explicitly disclosed as **session-level**, not organization-independent. Confirmed this disclosure is honest and matches its actual production circumstance (same session as ET-061 itself).
- **No document in this chain overclaims its own independence.** IR-068 does not call itself organization-independent; this review will not either (§0).

## 4. Evidence Verification (re-checked, not re-quoted)

Independently re-verified via `git diff`/`grep`/`ast`-level checks against the actual current source, not accepted from the Execution Record's tables:

1. **`AnalysisService.analyze_file`** appears exactly twice in `desktop_app/`: its own definition, and one call site (`run_controller.py:339`, inside `_make_worker`). **Confirmed sole orchestration call site.**
2. **`ExportService.export`** appears exactly twice: its own definition, and one call site (`run_controller.py:445`, inside `_run_export`). **Confirmed sole export boundary.**
3. **No second Export mechanism**: no `open(...)`, `.write(`, `json.dump`, `os.replace`, or `mkstemp` exists anywhere in `desktop_app/shell/*.py` except the pre-existing, unrelated `sys.stderr.write` in the startup-error path. **Confirmed** — `RunController`'s own filesystem touch is limited to read-only `Path.exists()` conflict checks.
4. **`ResourceLocator`**: zero constructions anywhere in the diff; the only two occurrences of the identifier in `desktop_app/shell/*.py` are inside docstring prose (`composition.py`, `main_window.py`), not code. `desktop_app/resource_locator.py` itself is absent from the `HEAD~1..HEAD` diff entirely. **Confirmed untouched.**
5. **Desktop Shell as sole UI orchestration**: both new user actions (`export`, `open_output`) are `RunController` methods reachable only through `MainWindow`-wired buttons; no other module in the diff constructs a competing control path.
6. **`os.startfile`**: exactly two occurrences in all of `desktop_app/` — one in `main_window.py`'s module docstring (prose, invisible to any AST-identifier walk since it's inside a string literal), one real call at `main_window.py:247`, inside `open_output_folder`. **Confirmed confined to the one function ADR-0012 D11 authorizes**, and the corresponding static guard (`test_no_desktop_module_launches_an_external_program`, `tests/test_desktop_app_shell.py`) was independently re-read and correctly narrows only that one exception, leaving `Popen`/`system`/`spawnl`/`execv` prohibited everywhere including `main_window.py`.
7. **ADR-0012 D1-D12** — each independently re-checked against current source, not restated from memory:

| Decision | Independently re-verified status |
|---|---|
| D1 (V1 stack only, `war_pro` out) | Holds — no `war_pro` import found anywhere in `desktop_app/` |
| D2 (Raw Records JSON, mandatory full pipeline) | Holds — unchanged, `analyze_file` still the sole entry, still unconditional |
| D3 (Tkinter only) | Holds — `main_window.py` still the sole `tkinter` importer |
| D6 (no network) | Holds — no network-module import added |
| D7 (single resource-resolution point) | Holds — see §4.4 above |
| D8 (real user-selected output directory; explicit overwrite confirmation) | Holds, and is **newly, genuinely implemented** by this ET — `directory_dialog` supplies the directory, `confirm_overwrite` gates any overwrite |
| D9 (fail-closed error presentation, no swallowing) | Holds — `ExportError` narrowly classified into `ExportState.ERROR`; any other exception type propagates unswallowed (independently re-read in `_run_export`'s `except ExportError` clause — no bare `except`) |
| D10 (only the four-stage pipeline call must run off the main thread) | Holds — analysis threading unchanged; export's synchronous design is a disclosed, reasoned scope decision consistent with D10's own literal wording, not a silent gap |
| D11 (one narrow, explicit, user-clicked external-launch exception) | Holds — implemented exactly as authorized, confined to one function, reachable only via `open_output_enabled` |
| D4/D5/D12 | Not applicable to this ET (no packaging/release work exists) — correctly untouched |

**All twelve decisions independently reconfirmed to hold. No ADR-0012 violation found.**

### Two genuine defects found by direct, adversarial code reading (not present in ET-061's own Execution Record or IR-068)

**Finding F-1 (Low severity) — `export()`'s directory-dialog ordering is inverted relative to the codebase's own established pattern.**

`select_source()` deliberately publishes `RunState.SELECTING` *before* invoking the (blocking, modal) `file_dialog()` call, so that — because Tkinter's modal dialogs internally pump the host window's pending redraw events while they are open — the "waiting" state is actually visible on screen during the interaction. `export()` does the opposite: it calls `self._directory_dialog()` *first*, and only publishes `ExportState.SELECTING_DIRECTORY` *after* the (already-returned) dialog call, at `run_controller.py`'s `export()` method. Concretely:

```python
chosen = self._directory_dialog()
self._publish(dataclasses.replace(self._view, export_state=ExportState.SELECTING_DIRECTORY))
```

This means the "Waiting for output folder selection..." status text and the Export button's disabled-while-selecting state are published only *after* the OS folder picker has already closed — they are never actually rendered to the user during the interaction they are meant to describe, and the button visually remains in its pre-export state (e.g. still enabled) for the entire time the OS picker is open. This is not caught by any committed test, because every test uses a synchronous fake `directory_dialog` and asserts only the final *sequence* of published states, not their timing relative to the (fake) dialog call — a defect invisible without a real Tk event loop. It does not create an actual double-invocation risk in production, because a real OS directory picker is itself modal and blocks the application regardless of the Export button's rendered state; the defect is purely that the intended visual feedback never appears. `confirm_overwrite`'s equivalent ordering (`CONFIRMING_OVERWRITE` published *before* calling `self._confirm_overwrite(...)`) is correct — only the first of the two new dialogs has this inversion, which also indicates it is an oversight rather than a deliberate, disclosed design choice (unlike the synchronous-export decision, which *was* disclosed).

**Finding F-2 (Low-to-Moderate severity) — cancelling or failing a *subsequent* export attempt silently discards a still-valid *previous* successful export's state.**

`select_source()`'s cancel path explicitly restores the prior `source_path` (`current_path = self._view.source_path`, captured before the dialog call, and republished on cancel) — a deliberate "restore what was true before this action" pattern. `export()` has no equivalent: every branch of a *new* export attempt — cancelling the directory dialog, declining the overwrite confirmation, or an `ExportError` — unconditionally republishes `export_state=ExportState.NOT_STARTED` (or `ERROR`), regardless of what `export_state` was *before* this new attempt began. Concretely, this reachable sequence: (1) analysis succeeds; (2) export to directory A succeeds (`ExportState.EXPORTED`, "Open Output Folder" enabled, files genuinely on disk at A); (3) user clicks "Export Report..." again — intending, say, a second copy elsewhere — and cancels the folder picker. Result: `export_state` resets to `NOT_STARTED`, `open_output_enabled` becomes `False`, and the user has lost the one-click way to reopen directory A, even though nothing about that first, successful export was invalidated. The same reset happens if the *second* attempt fails with an `ExportError`. No files are lost or corrupted (A's contents are untouched on disk — independently confirmed: `RunController` never touches a previously-exported directory during a *different* directory's attempt), and `open_output_enabled`'s own gating (`export_state == EXPORTED` exactly) means the disabled button cannot be tricked into opening a wrong directory — so this is a state-availability regression, not a correctness or data-safety defect. It is untested: no committed test exercises "successful export, then a second cancelled/failed export attempt." Root cause is the same in both branches (F-1's dialog and this one): `export()`/`_run_export()` never captures "the export state as it was before this attempt" the way `select_source()` captures `current_path`.

Neither finding is covered by ET-061's own Work Order binding constraints (§5, C-1 through C-9) or by any of the eight required test categories as *literally scoped* (all eight categories are satisfied for the primary, non-repeated-attempt path — see §6). Both are genuine, reproducible-by-inspection defects in the actually-committed code, not stylistic preferences.

## 5. Requirements Audit

Re-read `spec/04-requirements-catalog.md` fresh at current HEAD (confirmed, via `git diff --name-only HEAD~1..HEAD`, that this file is **not** among the seven files ET-061 touched — untouched, byte-identical to its pre-ET-061 content).

- **REQ-12209/12211** (automatic four-artifact output; real-directory-only output): the Catalog's current text still says only "REQ-12209/12211 have their write-side mechanics ... in ET-055." Independently re-verified that these write-side mechanics now have a genuine caller (`RunController.export`/`_run_export`), and that a real `ExportService` instance, driven through the full Shell workflow, writes exactly the four fixed artifacts (`test_a_successful_export_writes_exactly_the_four_fixed_artifacts`, independently re-executed, passing). **Sufficient evidence for advancement exists in the Repository; the Catalog does not yet reflect it.**
- **REQ-12210** (overwrite confirmation): the Catalog's current text still says "REQ-12210's user-confirmation surface ... remain not implemented." Independently re-verified a real confirmation seam exists, is invoked only on a genuine file-existence conflict, and genuinely gates the write (§4 above; `test_confirmed_overwrite_calls_export_service_with_overwrite_true`, `test_declining_the_overwrite_confirmation_returns_to_not_started_with_no_export_call`, both independently re-executed, passing — modulo Finding F-2's narrower "second attempt" edge case). **Sufficient evidence for advancement exists.**
- **REQ-12212**: the Catalog's current text still lists this as "not implemented." An explicit, user-gated "open output folder" action now exists, confined to the one ADR-0012 D11-authorized call site. **Sufficient evidence for advancement exists** for the folder-opening interpretation specifically; no "open report file directly" variant exists (a narrower scope than the Requirement's own text might support — worth a future GOV's own judgment call, not this review's).
- **REQ-12213, REQ-12214..12217**: Catalog text unchanged, and independently reconfirmed unchanged in fact — no `.spec`, build, binary, checksum, smoke test, or offline security review exists anywhere in the diff. **No advancement, none claimed.**
- **Requirements Catalog / Traceability Matrix — deliberately unreconciled, confirmed intentional**: both files are verified byte-identical to their pre-ET-061 state. The Catalog's own currently-committed prose *literally still asserts* "No complete user workflow, report preview, or export interaction exists" — a sentence this review independently confirms is now **false** relative to the actual committed `desktop_app/` code. This is a **disclosed, intentional underclaim** (using this Repository's own established vocabulary from IR-064/GOV-012), not a hidden defect: ET-061's Work Order explicitly forbade touching either registry, and its Execution Record explicitly disclosed the resulting gap and named a future GOV-013 as the closure mechanism. **No High-report (overclaim) was found anywhere. A genuine, but disclosed, Traceability Gap exists and remains open**, exactly as the repository's own GOV-009..012 precedent pattern would predict at this point in the cycle.

## 6. Regression Verification

Independently re-executed, not accepted from any prior claim:

| Check | Result |
|---|---|
| Full regression (`pytest -q`, repository root) | **527 passed, 1 skipped, 2 pre-existing warnings** — reproduced exactly |
| `tests/test_desktop_app_shell.py` | 115 passed |
| `tests/test_desktop_app_shell_startup_errors.py` | 14 passed |
| `tests/test_desktop_app_shell_validation_workflow.py` | 63 passed |
| `tests/test_desktop_app_export_service.py` | 17 passed |
| `tests/test_desktop_app_analysis_service.py` | 11 passed |
| `tests/test_desktop_app_analysis_service_resource_resolution.py` | 16 passed |
| `tests/test_desktop_app_resource_locator.py` | 42 passed, 1 skipped |

**All reproducible exactly as claimed. Sum of the seven desktop-specific files (278 passed, 1 skipped) matches the `-k desktop` collection total independently re-run.**

## 7. Architecture Boundary Verification

All of the following were independently re-checked against the running suite, not merely read as claims:

- `test_shell_code_imports_no_v1_engine_directly`, `test_new_production_code_holds_no_resource_derivation`, `test_only_the_window_module_imports_the_gui_toolkit`, `test_no_desktop_module_imports_war_pro`, `test_no_desktop_module_imports_a_network_or_process_launcher`, `test_no_packaging_artifact_was_introduced`, `test_pyproject_declares_no_gui_or_packaging_dependency` — all pre-existing, none required modification by ET-061, all independently re-run and passing.
- `test_no_desktop_module_launches_an_external_program` — the one existing guard ET-061 modified — independently re-read: still prohibits `Popen`/`system`/`spawnl`/`execv` in every file including `main_window.py`; permits `startfile` only in `main_window.py`. Confirmed this narrowing is scoped exactly as claimed, not weakened further than necessary.
- New static guards (`test_run_controller_constructs_no_second_export_or_analysis_service`, `test_run_controller_imports_export_service_but_never_resource_locator`, `test_startfile_appears_only_in_main_window_open_output_folder`) independently re-read: genuine `ast`-based checks, not text-substring checks vulnerable to docstring false positives/negatives (confirmed by the fact that `main_window.py`'s own docstring mentions "startfile" and "ExportService" in prose without tripping any AST-identifier-based guard — verified by direct reasoning about how `ast.parse` treats string literals).

**No architecture boundary claim was found to be an overclaim. Two behavioral defects (F-1, F-2) were found by inspection beyond what any static guard or committed test currently checks for — both are runtime/state-machine behavior gaps, not boundary violations.**

## 8. Findings

| ID | Severity | Summary |
|---|---|---|
| F-1 | Low | `RunController.export()` calls `directory_dialog()` before publishing `ExportState.SELECTING_DIRECTORY`, inverted relative to `select_source()`'s established, correct ordering — the "waiting" UI state is never actually visible during the real dialog interaction. Not caught by any committed test (requires a real Tk event loop to observe). |
| F-2 | Low-to-Moderate | A cancelled directory-dialog, a declined overwrite confirmation, or an `ExportError`, on any export attempt *after* an already-successful one, unconditionally resets `export_state` to `NOT_STARTED`/`ERROR` rather than restoring the prior `EXPORTED` state — silently disabling "Open Output Folder" for a still-valid, still-on-disk previous export. No data loss and no incorrect-folder-opening risk (gating logic remains sound), but an availability regression. Not exercised by any committed test. |

Neither finding blocks the primary, single-attempt Validation → Preview → Export → Overwrite Confirmation → Explicit Open Output chain, which is genuinely implemented, genuinely tested, and genuinely passing.

## 9. Observations

| ID | Observation |
|---|---|
| O-1 | This review is session-level, not organization-independent, despite its requested framing (§0). A genuinely fresh-session organization-independent review of ET-061 remains outstanding. |
| O-2 | Export's synchronous (non-threaded) design is a disclosed, reasoned scope decision under ADR-0012 D10's literal wording, not a defect — flagged here only so a future reviewer re-assesses it if export ever needs to target a slow (e.g. network) directory. |
| O-3 | Only the "open output folder" variant of REQ-12212 was implemented, not an "open report file" variant — a narrower, defensible reading of ADR-0012 D11's own two named examples, not an oversight. |
| O-4 | The Requirements Catalog's and Traceability Matrix's current text is now factually stale in one specific sentence ("No complete user workflow, report preview, or export interaction exists") relative to the actual committed code — a disclosed, expected underclaim pending a future GOV-013, not a hidden defect. |
| O-5 | The assumption that Tkinter's native modal dialogs prevent any real cross-action re-entrancy between analysis and export (relied upon in lieu of explicit cross-state guards) is architecturally reasonable but is not verified by any automated test in this Repository, since headless tests cannot exercise real Tk modality. |

## 10. Decision

```
Approved with Observation
```

**Basis**: the core, single-pass Validation → Report Preview → Export → Overwrite Confirmation → Explicit Open Output Action workflow genuinely exists in the committed code, is genuinely wired end to end through the Desktop Shell alone, genuinely delegates all analysis to `AnalysisService` and all writing to `ExportService` with no duplication of either, genuinely leaves `ResourceLocator` untouched, and genuinely holds every one of ADR-0012's D1-D12 decisions — all independently re-verified by direct source reading and a reproduced 527/1/2 regression run, not accepted from ET-061's own Completion Summary. Two real, low-severity, untested defects (F-1, F-2) were found by adversarial reading that neither ET-061's Execution Record nor IR-068 disclosed; both are narrow, non-data-loss, non-boundary-violating state-machine gaps in a secondary (repeated-attempt) path, not in the primary workflow the Work Order's Acceptance Criteria actually specified. This does not rise to Conditionally Approved or Not Approved, but it is not a clean Approved either — hence Approved with Observation, with F-1 and F-2 recommended as a small, well-scoped follow-up fix (capture and restore prior `export_state` on cancel/decline/error, mirroring `select_source`'s own `current_path` pattern; and reorder the directory-dialog publish to precede the dialog call).

**On a future GOV-013**: recommended, on the same precedent basis GOV-009 through GOV-012 already established (reconciling the Catalog's and Matrix's now-stale wording against ET-061's committed evidence) — **but not created by this review**, per its own scope restriction.

**On ET-062 planning preconditions**: **not yet fully in place.** Three gates remain, mirroring exactly the reasoning ET-060 itself used before ET-061: (1) this review is session-level only (§0/O-1) — a genuine organization-independent review of ET-061 has not yet occurred; (2) F-1 and F-2 are unresolved; (3) the Requirements Catalog and Traceability Matrix have not yet been reconciled to ET-061's actual evidence (O-4), meaning any ET-062 scope derivation today would have to re-derive REQ-12209..12212's true state from raw source again rather than from an authoritative, current registry — repeating the same one-cycle-early gap IR-064 §15 and GOV-012 §9 already warned against for exactly this situation. ET-062 planning should wait for an organization-independent review of ET-061, a decision on F-1/F-2 (fixed or explicitly accepted), and a GOV-013-style reconciliation, in that order.

## Traceability

IR-069 (this review — **session-level**, see §0); ET-061 (Complete — independent review pending, unmodified by this review); ET-061 Work Order, Execution Record, both treated as objects under review; IR-068 (session-level, unmodified); ET-060 (Complete — independent review pending, unmodified); IR-067 (session-level, unmodified); GOV-012 (Closed, IR-066, unmodified); ADR-0012 (Accepted, unmodified); DOC-004 **v1.14.0** (unmodified — confirmed by empty diff); `spec/governance/traceability-matrix.md` (unmodified — confirmed by empty diff); GOV-013 (**recommended, not created**); ET-062 (**not authorized, not created, preconditions not yet satisfied per §10**).
