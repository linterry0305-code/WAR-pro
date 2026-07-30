# IR-064 - ET-059 Desktop Validation Workflow and Error Presentation Independent Closure Review

## 1. Review Identity and Independence

| Field | Value |
|---|---|
| Status | **Approved with Observation** |
| Date | 2026-07-30 |
| Review type | **Organization-independent closure review — new-session independent review.** This review was produced with no participation in authoring the ET-059 Work Order, performing its execution, or writing IR-063; every fact below was re-derived directly from the Repository, the commit object, and re-executed tests rather than accepted from any prior session's report or from IR-063/the Execution Record's own prose |
| Scope | ET-059 commit `64e95472c0172998fed1664b5fea4883cf238d76`: the Work Order, the Execution Record, IR-063, the actual diff, and re-executed tests |

**Fact vs. inference vs. observation, kept distinct throughout:** a *fact* is something directly read from the Repository, a commit object, or a test run in this session. An *inference* is a conclusion this review draws from facts. An *observation* is a non-blocking note for future governance. A *decision* is this review's own verdict, not a restatement of any prior document's verdict.

## 2. Repository Baseline

**Facts, independently verified this session:**

| Check | Value |
|---|---|
| Root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` |
| Branch | `main` |
| HEAD | `64e95472c0172998fed1664b5fea4883cf238d76` |
| HEAD parent | `88b7510f1ecc92d630a499f7c12b0017be11f998` — single parent (`git cat-file -p HEAD` shows exactly one `parent` line) |
| HEAD subject | `feat(desktop): add validation workflow and error presentation` |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` (`v0.2.0`) |
| Ahead / behind | 16 / 0 |
| `git status --short` | `?? wheelhouse/` only |
| Local tags | `v0.1.0`, `v0.2.0` — **no `v0.3.0` or other unauthorized tag exists anywhere in the Repository** |
| Tags at HEAD | none |
| `git fsck --connectivity-only` | Clean — only four pre-existing dangling blobs (harmless, no corruption, no missing object) |
| Unexpected tracked/untracked files | None beyond `wheelhouse/`, which remains untracked and was not read, hashed, staged, or committed by this review |

**Inference:** HEAD matches the reported value exactly. **Baseline verdict: Match — review proceeds.**

## 3. Commit Object Verification

**Fact**, from `git diff-tree --no-commit-id --name-status -r 64e95472c0172998fed1664b5fea4883cf238d76` (the commit object itself, not a working-tree diff):

```
M  desktop_app/shell/composition.py
M  desktop_app/shell/main_window.py
A  desktop_app/shell/run_controller.py
A  tasks/ET-059-...-execution-record.md
A  tasks/ET-059-...-work-order.md
A  tasks/IR-063-...-review.md
M  tests/test_desktop_app_shell.py
A  tests/test_desktop_app_shell_validation_workflow.py
```

Exactly **8 paths** — matching the claimed authorized set precisely, both in count and identity. `git diff --stat` between parent and HEAD restricted to `spec/`, `adr/`, `tasks/RCR-*`, `pyproject.toml`, `wheelhouse/`, `desktop_app/application/`, `desktop_app/resource_locator.py` produced **no output** — none of these paths changed. A case-insensitive search of the commit's path list for `catalog|traceability-matrix|adr/|RCR-|pyproject|wheelhouse|ET-060` returned **no match**.

**Inference: no unauthorized path exists in the commit. Integrity verdict: Match.**

## 4. Authorized Scope Verification

Read directly from the committed blobs (`git show HEAD:<path>`), not from memory of any prior report:

- ET-059 Work Order: Status row reads, byte-for-byte, `Proposed — not authorized for execution` — **unedited**.
- Execution Record: Status `Complete — independent review pending`; explicitly states "ET-059 is **not Closed**" and names the external, non-Repository-verifiable authorization instruction rather than claiming self-authorization.
- IR-063: Status `Approved with Observation`; explicitly and repeatedly labeled `Session-level review only`; states plainly it is "not organizationally independent" and recommends IR-064 by name.

**Fact:** all three documents are internally consistent with each other and with the commit's actual file set. **Inference:** ET-059 had a disclosed, non-self-authorized authorization chain, and none of its own governing documents overclaims closure. **Verdict: authorized scope confirmed, no overclaim found in the ET-059 documents themselves.**

## 5. Architecture Review

Verified by reading the committed source directly (`git show HEAD:<path>`), item by item:

| # | Check | Fact | Verdict |
|---|---|---|---|
| 1 | `AnalysisService.analyze_file` sole orchestration boundary | `run_controller.py` calls it at exactly one call site (line ~205); no other `.analyze(`/`.analyze_file(` call exists in `desktop_app/shell/` | **Confirmed** |
| 2 | `MainWindow` = UI/presentation only | `main_window.py` contains no pipeline logic, no `evidence`/`decision`/`committee`/`reports` reference | **Confirmed** |
| 3 | `run_controller.py` = GUI-agnostic coordination only | Imports `threading`, `dataclasses`, `datetime`, `enum`, `pathlib`, `typing`, and `desktop_app.application.analysis_service` only — **no `tkinter` import** | **Confirmed** |
| 4 | No duplicated V1 pipeline logic | `git grep --untracked` for `EvidencePipeline|DecisionEngine|WuzhiReviewCommittee|MorningReportBuilder` under `desktop_app/shell` → no hit | **Confirmed** |
| 5 | `ResourceLocator` sole resolution point | `parents[` appears only at `resource_locator.py`'s own sanctioned line; no second resolver introduced | **Confirmed** |
| 6 | `ExportService` never called by ET-059 workflow | `ExportService(` appears only at `composition.py:82`, the pre-existing, unmodified-in-substance single construction site; no call from `run_controller.py` or the new tests' production code path | **Confirmed** |
| 7 | Tkinter-only maintained | `main_window.py` is still the only file importing `tkinter` (verified directly, not merely by trusting the pre-existing test) | **Confirmed** |
| 8 | Import inertness maintained | No `Tk`/`mainloop`/`Thread` call at module level in `run_controller.py`, `main_window.py`, or `composition.py` | **Confirmed** |
| 9 | Fail-closed startup maintained | `STARTUP_FAILURES` enumeration unchanged in substance; the new `visible_error_reporter` path adds a decorative layer without weakening the exit-code/`stderr` contract (§7 below) | **Confirmed** |
| 10 | No import-time side effects | Same as #8 — none found | **Confirmed** |
| 11 | No filesystem writes | No `open(`/`write_text`/`write_bytes`/`ExportService(` call anywhere in `run_controller.py` or the modified `main_window.py` sections | **Confirmed** |
| 12 | No auto-analysis / auto-export / preview-content read | `RunController.__init__` calls no service method; `main_window.py` never accesses `.morning_report_markdown`/`.evidence_set`/`.decision_brief`/`.committee_report` | **Confirmed** |
| 13 | No second validation-rule / error-classification / orchestration path | Exactly two `except` clauses in the worker (`AnalysisError`; `(ValueError, OSError)`), no third catch-all; one `except Exception: pass` exists, but only around the decorative `visible_error_reporter` call in `composition.py`, not around orchestration or validation logic | **Confirmed, with the one narrow, disclosed exception noted** |

**Architecture verdict: no architecture drift found; every claimed boundary holds under direct source inspection.**

## 6. Workflow Contract Review

Independently verified, not merely re-read from the Execution Record:

- **File-dialog seam**: injectable via `RunController.__init__(file_dialog=...)`; never called at construction or import time.
- **Cancel safety**: returns to `IDLE` with no error and no side effect.
- **CWD guessing**: none — the dialog result is used as-is; `Path.cwd()`/`os.getcwd()` do not appear as live calls anywhere in `desktop_app/`.
- **Single invocation per trigger**: `action_enabled` gates `run_analysis()`; re-entrant calls while `RUNNING` are no-ops (independently re-run: `test_repeated_click_while_running_triggers_no_second_call` passes).
- **`RunState`**: a closed six-member `Enum` — no state outside the set is representable.
- **`ViewState`**: a frozen `dataclass`, always replaced wholesale, never mutated in place.
- **State transitions**: deterministic; `select_enabled`/`action_enabled` derive purely from `(state, source_path)`.
- **Three-way error classification**: `ValueError`/`OSError` → `VALIDATION_ERROR`; `AnalysisError` → `RUNTIME_ERROR`; anything else → uncaught, propagates on the worker thread.
- **Unexpected-exception non-swallowing**: confirmed — no catch-all exists in the worker; re-run `test_an_unexpected_exception_is_not_swallowed` passes, asserting `pytest.raises` and that the view stays `RUNNING` (never a false success).
- **Background execution / main-thread blocking**: `test_default_execution_uses_a_real_background_thread_and_does_not_block` uses `threading.Event` (no `sleep`) to prove the main thread is not blocked; re-run and confirmed.
- **Main-thread widget mutation**: `MainWindow`'s `after_scheduler` defaults to `root.after(0, callback)`; `_render`/widget updates only ever run inside that scheduled callback.
- **`after_scheduler` correctness**: confirmed via `test_result_delivery_goes_through_the_after_scheduler_not_directly`, independently re-run.

**New observation, not raised by IR-063:** `RunController._deliver` calls `self._after_scheduler(...)` — i.e. `root.after(0, callback)` in production — **from the worker thread itself**, not from the main thread. Registering an `after()` callback from a non-Tk-owning thread is a common, widely-used pattern in real Tkinter applications, and CPython's `_tkinter` binding tolerates it in practice on the platforms this Repository targets, but Tcl/Tk does not formally document cross-thread `after()` registration as guaranteed-safe. This was not examined by IR-063 or the Execution Record. **Classified as Observation (non-blocking)** — no failure was observed in 498 passed tests, and the pattern is common practice, but it is worth a future stage's attention if packaging introduces platform variance.

**Stale callback / destroyed-widget risk:** if the window is closed while a run is in flight, the worker thread will eventually call `root.after(0, callback)` on an **already-destroyed** root. This raises a `TclError` on the worker thread, which is not one of the two enumerated `except` types in the worker — it propagates unhandled on that daemon thread (printed by Python's default `threading.excepthook`, not crashing the main process). This is consistent with the Execution Record's own disclosed "no window-close cancellation" gap (its D-3/O-3), but this review independently confirms the **specific failure mode** (an uncaught `TclError` on a background thread after window close) rather than only the general absence of cancellation. **Classified as Observation (non-blocking)** — not a false-success risk, not a silent-swallow risk, but worth naming precisely for whichever future ET adds cancellation.

**Workflow verdict: contracts hold as claimed; two observations added, neither blocking.**

## 7. Error Presentation Review

Verified directly against the committed `composition.py`:

- `stderr` (`error_reporter`) is called **unconditionally**, after the `if root is not None` block, using the same `message` variable in both branches — it cannot diverge between the visible-dialog and no-dialog cases.
- `visible_error_reporter` is attempted **only inside `if root is not None:`** — i.e. only for a window-construction failure, never a pre-root failure (`services_factory`/`root_factory` raising). Confirmed by direct code read, not merely by trusting the docstring.
- The dialog call is wrapped in its own `try/except Exception: pass`, so a failure inside it cannot suppress or delay the `stderr` write or the exit code — independently re-run `test_a_failing_visible_error_reporter_does_not_prevent_the_stderr_signal`, confirmed passing.
- No second `Tk()` root is constructed anywhere in the failure path (`show_error_dialog` takes the existing `root` as `parent=`; it does not call `tk.Tk()`).
- No nested `mainloop()` call and no startup-recursion path exist — `show_error_dialog` calls `messagebox.showerror`, which is a modal dialog function, not a second event loop entry from this code's perspective, and no test or source path re-enters `main()`.
- `composition.py`'s actual diff (`git diff 88b7510f..64e9547 -- desktop_app/shell/composition.py`) is confined to: adding the `visible_error_reporter` parameter, its docstring, and the gated call/destroy reordering — no other behavioral change.
- **RB-12**: correctly stated as **advanced, not fully discharged** — a pre-root failure still has no visible presentation, which this review independently confirms by direct code read (the `if root is not None:` gate structurally excludes that path from ever reaching a dialog).

**Error-presentation verdict: matches claims exactly; no overclaim of RB-12's discharge state found.**

## 8. Requirements Review

Read directly: RCR-007's normative text for REQ-12213 and REQ-12221 (unchanged, blob-identical to the version reviewed by GOV-011/IR-062), and the Requirements Catalog's own current (v1.13.0) wording.

- **REQ-12221**: Background execution is implemented and independently verified non-blocking (§6). Window-close cancellation is **not** implemented (§6). Every ET-059 document (Work Order, Execution Record, IR-063) consistently records this as **"Directly advanced"**, never as Satisfied/Verified/Closed — confirmed by direct `git grep` across all three committed documents, finding no contradicting claim. **Correct status: Partially Implemented / Partially Verified, matching the required conservative framing.**
- **REQ-12213**: Confirmed still recorded as **`Partially implemented`** everywhere in the ET-059 documents; `git ls-files "*.spec" "build/*" "dist/*"` independently re-confirmed empty — **no frozen-binary end-to-end evidence exists**, and none is claimed. **No erroneous status elevation found.**
- **RB-12**: Confirmed **advanced, not fully discharged** (§7).

**No overclaim exists in ET-059's own governance documents.**

## 9. Traceability Review

| Link | Fact |
|---|---|
| Requirement → Work Order | RCR-007 REQ-12205/12206/12207/12208/12213/12220/12221 cited by number in the ET-059 Work Order §24 |
| Work Order → code | Work Order §6 in-scope items each map to a named file/symbol in `run_controller.py`/`main_window.py`/`composition.py` |
| Code → tests | Every new symbol (`RunState`, `ViewState`, `RunController`, `ShellView`, `create_file_dialog`, `show_error_dialog`, `visible_error_reporter`) has at least one directly corresponding test, independently spot-checked in §5–§7 above |
| Tests → Execution Record | §20 of the Execution Record's counts were reproduced exactly by this review (§10 below) |
| Execution Record → Review | IR-063 cross-references Execution Record sections by number throughout, and this review independently confirmed several of those cross-references rather than trusting the citation alone |
| Review → commit | IR-063 is itself one of the 8 committed paths in `64e95472`, confirmed in §3 |

**Traceability verdict: the chain is complete and internally consistent.**

**Separately, a Catalog/Matrix staleness finding — not previously raised by IR-063 (which correctly noted the Catalog/Matrix were untouched, but did not examine the resulting staleness as its own governance item):**

`git grep -n "ET-059" -- spec` returns **no hit**. The Requirements Catalog (still v1.13.0, dated 2026-07-30, from GOV-011) and the Traceability Matrix still describe the pre-ET-059 world: REQ-12206/REQ-12207 as "partially advanced" and REQ-12205/REQ-12208/REQ-12212/REQ-12214..12217/REQ-12221 as "remain not implemented" — none of which reflects ET-059's now-committed advancement of REQ-12205/12206/12207/12208/12221. This is **exactly the same structural pattern** IR-060 flagged as its Observation O-11 after ET-058, which GOV-011 then reconciled. **This is an underclaim, not an overclaim** — the live registries currently understate what HEAD contains, which is the safe direction of staleness, not a misleading one — but it is a real, independently-discovered governance gap requiring a future reconciliation (structurally, a GOV-012 mirroring GOV-011's own role). **This review does not modify the Catalog or Matrix and recommends this only as follow-up governance (§15).**

## 10. Test Evidence

All independently re-executed in this session (not quoted from any prior report):

| Suite | Result |
|---|---|
| ET-059 focused (`test_desktop_app_shell_validation_workflow.py`) | **34 passed** |
| ET-058 shell (`test_desktop_app_shell.py`) | **115 passed** |
| Startup-error tests | **14 passed** |
| `AnalysisService` tests | **11 passed** |
| Integration (`analysis_service_resource_resolution`) | **16 passed** |
| `ExportService` tests | **17 passed** |
| `ResourceLocator` tests | **42 passed, 1 skipped** |
| Full regression (`pytest -q -rs`, whole suite, executed directly, not summed) | **498 passed, 1 skipped, 2 warnings** |
| `pip check` | `No broken requirements found.` |
| `git diff --check` | exit 0 |

The shell suite's 115 (vs. the pre-ET-059 102) is explained by `run_controller.py` joining the pre-existing `NEW_PRODUCTION_FILES`-parametrized static guards (a width increase in existing parametrized tests, not a new test file) — independently confirmed by reading the diff to `test_desktop_app_shell.py`, which shows exactly one line added (the new tuple entry) and nothing else changed. The single skip is the same pre-existing symlink-escape case (`test_desktop_app_resource_locator.py:212`), unrelated to ET-059. The two warnings are the same pre-existing `jsonschema.RefResolver` deprecations from `tests/test_knowledge_repository_runtime.py:7` — no new warning.

**Test evidence verdict: every figure reproduced exactly; no discrepancy found.**

## 11. Static Guard Evidence

Re-run this session **including untracked-file awareness** (`git grep --untracked`), specifically to avoid the blind spot IR-063 itself disclosed (a plain `git grep` silently omits unstaged new files — moot at this point since all ET-059 files are now committed, but applied anyway per instruction):

| Check | Result |
|---|---|
| `Path.cwd()`/`os.getcwd()`/`parents[2]`/`_REPO_ROOT`/`_DEFAULT_CONFIG_DIR` | No live occurrence; only a docstring cross-reference in `resource_locator.py` |
| `_MEIPASS`/`sys.frozen` in `desktop_app/shell` | No live occurrence; only a docstring cross-reference |
| `ExportService(` invocation | Only the pre-existing, unmodified `composition.py:82` site |
| Preview/result-content read (`morning_report_markdown`, `evidence_set[`, `decision_brief[`, `committee_report[`) | No hit anywhere in `desktop_app/shell` |
| Duplicate V1 pipeline logic | No hit |
| Import-time execution | No `Tk`/`mainloop`/`Thread` module-level call |
| Direct widget mutation from worker thread | None — `on_state_change`/`_render` is only ever called from inside an `after_scheduler`-delivered callback |
| Broad `except Exception` | Exactly one occurrence, narrowly scoped around the decorative `visible_error_reporter` call only (§7) |

**Static guard verdict: clean, with the one disclosed, narrow, justified exception.**

## 12. IR-063 Observation Reassessment

| ID | IR-063's claim | This review's independent finding | Classification |
|---|---|---|---|
| O-1 | Independence limitation; IR-064 required | Confirmed accurate — this is precisely why IR-064 exists | **Discharged by this review's own existence** |
| O-2 | RB-12 partially discharged, pre-root gap remains | Confirmed accurate by direct code read (§7) | **Verified non-blocking; requires follow-up governance (future packaging ET)** |
| O-3 | REQ-12221 has no window-close cancellation | Confirmed accurate; this review additionally identifies the precise failure mode (uncaught `TclError` on the worker thread, §6) | **Verified non-blocking; requires follow-up governance/ET** |
| O-4 | File-selection filter is advisory, not enforced | Confirmed accurate; `JsonFileAdapter.load` is the actual enforcement point | **Verified non-blocking, cosmetic** |
| O-5 | `ShellView`'s `ttk` statements not covered by the automated suite | Confirmed accurate; consistent with the established ET-058 `build_placeholder_content` evidence-boundary pattern (IR-060 O-3) | **Verified non-blocking, consistent with established precedent** |

**Blocking observation count: 0.**

## 13. Deviations / Findings

No Defect. No Condition. Two new observations beyond IR-063's five (§6, §9): the worker-thread `after()` registration pattern, and the Catalog/Matrix staleness relative to ET-059. Neither blocks closure; both are recorded for follow-up.

## 14. Closure Decision

**Decision: Approved with Observation.**

Basis: commit integrity matches exactly (§3); no unauthorized file was touched (§3–§4); every architecture and workflow contract independently verified against source, not accepted from prior claims (§5–§7); no requirement-state overclaim exists anywhere in ET-059's own documents (§8); the traceability chain is complete (§9); all test counts independently reproduced exactly, with the one count change fully explained (§10); static guards clean with one disclosed, justified exception (§11); all five of IR-063's observations verified accurate and non-blocking, with two additional non-blocking observations found independently (§12–§13).

**ET-059 may move from `Completed — Independent Review Pending` to `Closed`.**

## 15. Follow-up Recommendation

Recorded as recommendations only — **this review authorizes none of them**:

1. **A future GOV-item (structurally, GOV-012)** should reconcile the Requirements Catalog and Traceability Matrix against ET-059's committed state, mirroring GOV-011's role after ET-058 — the same pattern, one cycle later. Not authorized here; would itself require its own Work Order and its own IR-065/IR-066-equivalent independent closure.
2. **RB-12's remaining pre-root-failure gap** (§7, §9's O-2) should be revisited when packaging work begins — a windowed build's pre-root failure story may need a different design than "stderr only."
3. **REQ-12221's window-close cancellation gap** (§6, §9's O-3), including the specific uncaught-`TclError`-on-worker-thread failure mode this review identified, should be picked up by whichever future ET adds a cancel affordance.
4. **The worker-thread `after()` registration pattern** (§6) is worth a second look once packaging introduces platform variance, though no failure has been observed.
5. **ET-060 planning is not recommended before item 1 is addressed** — deriving the next ET from a stale registry risks repeating exactly the pattern GOV-011 already had to fix once; this is consistent with, not a new restriction beyond, this Repository's own established sequencing (GOV-011 before ET-059).

This review does not plan, scope, or authorize ET-060, any remediation ET, or any GOV Work Order.
