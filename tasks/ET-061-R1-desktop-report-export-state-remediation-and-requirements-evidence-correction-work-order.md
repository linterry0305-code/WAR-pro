# ET-061-R1 — Desktop Report Export State Remediation and Requirements Evidence Correction (Work Order)

## 1. Work Order Identity

| Field | Value |
|---|---|
| Identifier | **ET-061-R1** — `git ls-files "tasks/ET-061-R1*"` and a working-tree listing of `tasks/` both returned no hit before this file was created; the only occurrence of the string "ET-061-R1" anywhere in the Repository was IR-070 §16's *recommendation* to create it. Unclaimed. |
| Title | Desktop Report Export State Remediation and Requirements Evidence Correction |
| Type | Engineering Remediation (narrow), following the `ET-048-R1` / `ET-051-R1` remediation-record precedent |
| Status | **Authorized for execution by this session's own instruction**, on the basis of IR-070's Conditions C-1 and C-2. No repository-resident authorization artifact predates this Work Order; this is the same, disclosed pattern every ET-054..ET-061 and GOV-008..GOV-012 cycle in this Repository has used, and it is stated plainly rather than presented as a prior approval. |
| Remediates | ET-061 (commit `61c7c469e49b786d87e97bb1c522e6335201c985`) |
| Session independence | **None claimed.** The same session and agent instance designs this Work Order, executes it, writes its Execution Record, and writes the session-level review record. This is disclosed here, in the Execution Record, and in the review record. |
| Baseline | HEAD `61c7c469e49b786d87e97bb1c522e6335201c985`, parent `e6f9325bd14269ffef24925d19ed15576d432206`, branch `main`, ahead 20 / behind 0 of `origin/main` (`e8e906ec94ffb15f0606f0400c67a2b3685e8c35`), tags `v0.1.0`/`v0.2.0` (neither at HEAD), no git operation in progress |
| Baseline regression | **527 passed, 1 skipped, 2 warnings** — reproduced in this session before any modification |

## 2. Background

ET-061 implemented the Desktop MVP's `Validation → Report Preview → Export → Overwrite
Confirmation → Explicit Open Output Action` workflow and was committed as
`61c7c46`. It was then reviewed twice at session level (IR-068, IR-069) and once at the
organization-independent tier (IR-070).

IR-070 returned **Conditionally Approved**. It confirmed that the engineering work is sound
— every ADR-0012 decision D1–D12 holds, `AnalysisService` and `ExportService` remain the
sole orchestration and export boundaries, `os.startfile` is confined to the single function
D11 authorizes, and the Catalog and Matrix were untouched — but it raised three findings
that ET-061 cannot Close over, and attached two conditions to its approval.

This Work Order exists solely to discharge those conditions. It creates no new capability,
extends no architecture, and derives no successor task.

## 3. Authorizing Evidence

| Artifact | Standing as used here |
|---|---|
| `tasks/ET-061-desktop-report-preview-and-export-workflow-work-order.md` | The remediated ET's own authorization scope (unmodified by this Work Order) |
| `tasks/ET-061-desktop-report-preview-and-export-workflow-execution-record.md` | The object of the F-3 correction; **the only pre-existing document this Work Order may modify**, and only by **appending** a Correction Addendum |
| ET-061 commit `61c7c469e49b786d87e97bb1c522e6335201c985` | The committed state being remediated |
| **`tasks/IR-070-...-organization-independent-review-...md`** | **The authorizing review.** IR-070 is the organization-independent review of ET-061; it is the sole source of authority for this remediation. Present in the working tree and **untracked** — it is NOT part of this Work Order's commit scope. |
| **IR-070 F-1** | `export()` opens the directory dialog before publishing `SELECTING_DIRECTORY`, inverting `select_source()`'s correct order; combined with synchronous export, two of five export status strings are unreachable in production |
| **IR-070 F-2** | A cancelled / declined / failed export attempt after a successful one unconditionally rewrites `export_state`, disabling "Open Output Folder" for a still-valid export and leaving `ViewState` internally inconsistent |
| **IR-070 F-3** | ET-061 Execution Record §3 claims REQ-12212 evidence for the "open output folder" action; REQ-12212 is a PyInstaller packaging requirement (ADR-0012 D4/D12). The correct mapping is REQ-12222 / ADR-0012 D11 |
| **IR-070 C-1** | Before GOV-013 ingests ET-061 evidence, a governance record must reject the REQ-12212 row, remap to REQ-12222 / D11, and restate REQ-12212 as not implemented — by record, not by retroactive edit |
| **IR-070 C-2** | Before ET-061 is Closed, F-1 and F-2 must each be remediated or explicitly accepted with recorded rationale |
| `tasks/IR-068-...md` | **Session-level review of ET-061, by its own disclosure. NOT organization-independent.** Treated here as evidence only, and unmodified. |
| `tasks/IR-069-...md` | **Session-level review by its own §0 disclosure, despite its title. NOT organization-independent.** Treated here as evidence only, unmodified, and untracked. |
| `tasks/RCR-007-windows-desktop-mvp-authorization.md` (Approved) | The authoritative verbatim text of REQ-12201..12222, from which the F-3 correction is re-derived. Unmodified. |
| `adr/ADR-0012-windows-desktop-mvp-architecture.md` (Accepted) | D1–D12, in particular D4/D12 (packaging) vs D11 (explicit user-triggered external launch). Unmodified. |

Every finding above was treated as a **lead to re-verify**, not a conclusion to adopt. Each
was independently re-derived from the source, the tests, RCR-007, and ADR-0012 before this
Work Order was written.

## 4. Problem Statement

Three defects block ET-061's Closure. None of them is an architecture defect, and none of
them is in `AnalysisService` or `ExportService`.

**P-1 (from F-1) — the export state machine publishes states no user can observe.**
`RunController.export()` calls `self._directory_dialog()` and only then publishes
`ExportState.SELECTING_DIRECTORY`, the reverse of `select_source()`'s established and
correct order. Separately, `_run_export` publishes `ExportState.EXPORTING` and then calls
`ExportService.export(...)` synchronously inside the same Tk callback with no return to the
event loop, so Tk cannot repaint between them. Two of the five entries in
`_EXPORT_STATUS_TEXT` are consequently dead strings. The existing test
`test_export_transitions_through_selecting_then_exporting_then_exported` asserts the
published *sequence* and passes, providing false assurance about precisely the ordering
that is broken, because it never relates publish order to dialog-call order.

**P-2 (from F-2) — a `ViewState` invariant is broken, and a valid prior export is
destroyed by an action that changed nothing.** `export()` patches `export_state` one field
at a time via `dataclasses.replace` while leaving `output_directory` and `export_result`
untouched. After a successful export to directory A, a second attempt that is cancelled,
declined, or fails leaves states the type's own docstrings present as impossible — for
example `export_state == NOT_STARTED` with `export_result is not None`, or
`output_directory` pointing at a directory nothing was ever exported to. The user-visible
consequence is that "Open Output Folder" goes dead for an export whose four artifacts are
still sitting intact on disk. No test covers any second-attempt path.

**P-3 (from F-3) — a committed governance artifact claims evidence against the wrong
requirement ID.** ET-061 Execution Record §3 records the "open output folder" action as
REQ-12212 evidence. RCR-007 defines REQ-12212 as PyInstaller `--onedir` packaging, bound to
ADR-0012 D4/D12; no packaging artifact exists at HEAD. The action actually bears on
REQ-12222 / ADR-0012 D11, and preserves rather than advances it. Because GOV-009 through
GOV-012 each consumed the preceding ET's evidence table as primary input, a GOV-013 that
follows that precedent mechanically would promote a release-gate packaging requirement on
the strength of a GUI button.

## 5. Scope

Exactly five deliverables, and nothing else:

| # | Deliverable |
|---|---|
| S-1 | Fix P-1: publish the correct UI state **before** any blocking dialog or synchronous export operation, and give the UI a genuine chance to repaint before it blocks |
| S-2 | Fix P-2: make the export-outcome group of `ViewState` coherent, so a prior successful export survives a later cancel / overwrite-decline / export failure, and only a new successful export replaces it |
| S-3 | Add focused tests that fail on ET-061's committed code and pass on the remediated code |
| S-4 | Discharge C-1 by appending an auditable, non-retroactive **Correction Addendum** to the ET-061 Execution Record |
| S-5 | Produce this Work Order, the ET-061-R1 Execution Record, and this session's review record |

## 6. Explicit Non-Scope

| Not in scope | Note |
|---|---|
| **GOV-013** | Not started, not created, not derived, not scoped. Catalog/Matrix reconciliation remains entirely its job. |
| **ET-062** | Not started, not created, not derived. Its preconditions are not satisfied. |
| Closing ET-061 | Not performed by this Work Order. |
| Organization-independent review of ET-061-R1 | Not performed and not claimable by this session. |
| Requirements Catalog / Traceability Matrix reconciliation | **Forbidden here.** Both registries are currently *correct* about REQ-12212; correcting the stale REQ-12209/12210/12211 statements is GOV-013's authorized job. |
| Packaging, PyInstaller, `.spec`, build, release, tag, version bump | None. REQ-12212 remains not implemented. |
| Threading or async model changes | None. ADR-0012 D10 continues to constrain only the four-stage pipeline call. |
| `AnalysisService` / `ExportService` refactoring | Forbidden. |
| The disposition of untracked ET-060 / IR-067 / IR-069 / IR-070 / `wheelhouse/` | Untouched, unread-for-modification, and excluded from this Work Order's commit. A separate governance decision (IR-070 F-4). |

## 7. Architecture Constraints

| ID | Constraint |
|---|---|
| C-A1 | `AnalysisService` remains the sole analysis-orchestration call site (REQ-12220). Its orchestration is unchanged. |
| C-A2 | `ExportService` remains the sole export boundary. Exactly one `.export(...)` call site may exist in `desktop_app/`. |
| C-A3 | **No second export mechanism, and no second export pipeline.** No file-write call may be introduced into `run_controller.py` or `main_window.py`. |
| C-A4 | **No new threading, async, or concurrency model.** Export stays synchronous, exactly as ET-061 disclosed. No `subprocess`, no shell fallback, no networking, no telemetry. |
| C-A5 | ADR-0012 D1–D12 must all still hold. **D10 must not be violated**; it constrains only the pipeline call, which is untouched. |
| C-A6 | `os.startfile` remains confined to `main_window.py`'s `open_output_folder`, the sole location ADR-0012 D11 permits. `Popen`/`system`/`spawnl`/`execv` remain prohibited everywhere. |
| C-A7 | `ResourceLocator` untouched; no new resource derivation anywhere. |
| C-A8 | Import inertness holds: importing any `desktop_app.shell` module creates no root, no widget, no service, opens no dialog, and launches nothing. |
| C-A9 | `run_controller.py` continues to import no GUI toolkit. Any repaint capability must arrive as an injected, GUI-agnostic seam with an inert default. |
| C-A10 | No unrelated UI feature. |

## 8. Governance Constraints

| ID | Constraint |
|---|---|
| C-G1 | The F-3 correction must be an **addendum**, not a rewrite. The original claim must remain readable and traceable. |
| C-G2 | The addendum must **not** be phrased so as to suggest F-3 was known during ET-061, IR-068, or IR-069. |
| C-G3 | IR-068's, IR-069's, and IR-070's historical Decisions must not be edited. |
| C-G4 | The Requirements Catalog and Traceability Matrix must be **byte-identical** before and after. |
| C-G5 | ADR-0012 and RCR-007 must not be modified. |
| C-G6 | No requirement status may be promoted anywhere. The addendum **withdraws** a claim; it registers nothing. |
| C-G7 | ET-060, IR-067, IR-069, IR-070, and `wheelhouse/` must not be modified, deleted, cleaned, or staged. |
| C-G8 | This session must never describe itself, IR-068, or IR-069 as organization-independent. |

## 9. Implementation Requirements

| ID | Requirement |
|---|---|
| I-1 | `export()` publishes `SELECTING_DIRECTORY` before calling the directory dialog. |
| I-2 | `_run_export` publishes `EXPORTING` before calling `ExportService.export`. |
| I-3 | A GUI-agnostic `ui_refresh` seam is injected into `RunController` with a **no-op default**, called after publishing any state that immediately precedes a blocking call. Its production implementation must repaint **without** pumping user or timer events, so it introduces no re-entrancy. |
| I-4 | The whole export-outcome group of `ViewState` is captured before an export attempt and restored **atomically** on cancel or overwrite-decline. |
| I-5 | On `ExportError`, the prior export-outcome group is restored *and* `ERROR` plus the original message is published — the two must be simultaneously representable. |
| I-6 | `output_directory` must be structurally incapable of holding a directory that was never successfully exported to. |
| I-7 | `open_output_enabled` must reflect the last **successful** export, not the current attempt's progress. |
| I-8 | Only a genuinely successful export may replace the last-successful-export group. |
| I-9 | Genuine export errors must never be masked; non-`ExportError` exceptions must continue to propagate unswallowed. |
| I-10 | No behaviour change to `select_source`, `run_analysis`, or any analysis state transition. |

## 10. Test Requirements

Minimum coverage; each must be a real behavioural assertion, not a tautology.

**F-1:** state published before the directory dialog; state published before the
synchronous export; the publish → repaint → block ordering directly assertable against the
blocking call (not merely a published sequence); the cancel path produces no export; the
existing `select_source()` workflow still publishes `SELECTING` before its file dialog; the
repaint seam is never invoked at construction or by the analysis workflow; `MainWindow`'s
production wiring drives the repaint end to end.

**F-2:** cancel on a 2nd export after a successful 1st preserves the prior output;
overwrite-decline preserves it; export failure preserves it *and* reports the error; "Open
Output Folder" stays usable and opens the correct directory; a genuinely successful new
export replaces the prior output; a directory that was never exported to never becomes
`output_directory` and never re-enables the action; export errors still surface and
unexpected exceptions still propagate; **an explicit test asserts the `ViewState` invariant
on every published state** across a full success → cancel → decline → failure run.

**Governance:** ET-061 evidence no longer claims REQ-12212 advancement; the REQ-12222 /
ADR-0012 D11 mapping explicitly exists; REQ-12212 remains unsatisfied by ET-061 and no
packaging artifact exists; the Catalog and Matrix are untouched.

**Architecture:** `AnalysisService` sole orchestration; `ExportService` sole export
boundary with exactly one call site; `os.startfile` confined to D11's location; the
`Popen`/`system`/`spawnl`/`execv` static guard still passes; `ResourceLocator` untouched;
import inertness holds; no second export mechanism and no second thread construction.

## 11. Acceptance Criteria

| ID | Criterion |
|---|---|
| A-1 | F-1 eliminated: correct state published and repainted before every blocking export step |
| A-2 | F-2 eliminated: prior successful export survives cancel, decline, and failure; only success replaces it |
| A-3 | The `ViewState` export invariant is stated in the type and asserted by test |
| A-4 | C-1 discharged by an appended, auditable, non-retroactive Correction Addendum |
| A-5 | New tests demonstrably fail on ET-061's committed code and pass on the remediated code |
| A-6 | Full regression has **no fewer** passing tests than the 527-passed baseline |
| A-7 | Every architecture constraint C-A1..C-A10 verified held |
| A-8 | Every governance constraint C-G1..C-G8 verified held |
| A-9 | Catalog and Matrix byte-identical (`git hash-object` unchanged) |
| A-10 | Changed-file set contains only authorized files; no forbidden file touched; no untracked pre-existing artifact staged |

## 12. Required Evidence

Command, pass/fail/skip/warning counts, duration, skip reason, and warning reason for:
focused F-1 tests; focused F-2 tests; governance-evidence tests; Desktop Shell tests;
validation workflow tests; startup-error tests; architecture-boundary and static-guard
tests; import-inertness/startup checks; full regression; `git diff --check`; `pip check`; a
changed-file scope audit; a forbidden-file audit; a byte check that the Requirements Catalog
is unchanged; a byte check that the Traceability Matrix is unchanged; and a mutation check
that the new tests fail against ET-061's committed production code.

## 13. Commit Scope

One atomic local commit, containing **only**:

1. `desktop_app/shell/run_controller.py`
2. `desktop_app/shell/main_window.py`
3. `tests/test_desktop_app_shell_validation_workflow.py`
4. `tasks/ET-061-desktop-report-preview-and-export-workflow-execution-record.md` (append-only Correction Addendum)
5. This Work Order
6. `tasks/ET-061-R1-...-execution-record.md`
7. This session's review record

**Must not include:** ET-060 Work Order or Execution Record, IR-067, IR-069, **IR-070**,
`wheelhouse/`, the Requirements Catalog, the Traceability Matrix, or any unrelated file.
IR-070 is untracked and was untracked before this session began; it is **not** authorized
commit scope here.

Suggested subject: `fix(desktop): preserve export state and correct ET-061 evidence`.

No push. No tag. No release.

## 14. Stop Conditions

Halt immediately and report, without guessing or cleaning up, if any of these occur:

| ID | Condition |
|---|---|
| ST-1 | The baseline regression cannot be reproduced coherently |
| ST-2 | IR-070 is absent, or materially disagrees with the findings summarized in §3 |
| ST-3 | "ET-061-R1" turns out to be already in use for something else |
| ST-4 | ADR-0012 needs modification |
| ST-5 | The Requirements Catalog or Traceability Matrix needs modification |
| ST-6 | `AnalysisService` or `ExportService` needs refactoring |
| ST-7 | A second export mechanism turns out to be needed |
| ST-8 | F-1's or F-2's root cause is materially different from IR-070's description in a way that would expand scope |
| ST-9 | The working tree changes in a way this session did not cause |
| ST-10 | This commit's scope cannot be cleanly separated from the pre-existing untracked files |

Scope is not to be expanded on this session's own judgement. Stop and report instead.

## Traceability

ET-061-R1 (this Work Order); ET-061 (Complete — organization-independently reviewed,
Conditionally Approved, **not Closed**) and its commit `61c7c469e49b786d87e97bb1c522e6335201c985`;
**IR-070** (organization-independent review of ET-061, Conditionally Approved — the
authorizing evidence for this Work Order, untracked, unmodified, not in commit scope), its
findings **F-1**, **F-2**, **F-3** and its conditions **C-1**, **C-2**; IR-068
(**session-level**, unmodified); IR-069 (**session-level by its own disclosure**, untracked,
unmodified); ADR-0012 (Accepted, unmodified) D1–D12; RCR-007 (Approved, unmodified)
REQ-12201..12222; DOC-004 v1.14.0 `spec/04-requirements-catalog.md` (**unmodified**);
`spec/governance/traceability-matrix.md` (**unmodified**); remediation-record precedent from
ET-048-R1 and ET-051-R1; formal-correction precedent from the ET-041 Evidence-Correction
Addendum and the ET-055/ET-056 Governance Addenda; **GOV-013 (not authorized, not created,
not started)**; **ET-062 (not authorized, not created, not started)**.
