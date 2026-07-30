# IR-071 — ET-061-R1 Desktop Export State Remediation and Requirements Evidence Correction (Session-Level Review)

| Field | Value |
|---|---|
| Status | **Approved with Observation — session-level decision only** |
| Date | 2026-07-30 |
| Review type | **Session-level review. NOT organization-independent.** |
| Object under review | ET-061-R1 Work Order, ET-061-R1 Execution Record, the ET-061 Execution Record Correction Addendum, and the working-tree changes to `desktop_app/shell/run_controller.py`, `desktop_app/shell/main_window.py`, `tests/test_desktop_app_shell_validation_workflow.py` |
| Supporting evidence treated as input, not authority | IR-070 (organization-independent review of ET-061), IR-068 (session-level), IR-069 (session-level by its own disclosure) |

## 0. Independence Disclosure — read this first

| Question | Answer |
|---|---|
| Was this review produced by the same session and agent instance that designed ET-061-R1's Work Order? | **Yes.** |
| …that executed the remediation and wrote the production and test changes? | **Yes.** |
| …that wrote the ET-061-R1 Execution Record? | **Yes.** |
| …that wrote the ET-061 Correction Addendum? | **Yes.** |
| Is this an organization-independent review? | **No.** |
| Does this review claim to fulfil ET-061-R1's organization-independent-review requirement? | **No. It explicitly does not, and cannot.** |
| Does this review have authority to Close ET-061 or ET-061-R1? | **No.** |

This is a **self-review**. It is offered for exactly what it is: a structured, adversarial
pass by the author over its own work, useful for catching mechanical errors and for making
the work legible to a genuine reviewer — and worth **nothing** as independence evidence.

IR-070 §10 recorded that F-3 was missed by ET-061's same-session review chain (IR-068,
IR-069) and found only by the organization-independent tier. That is the strongest available
evidence for why this document must not be mistaken for one. The identical structural
blind spot applies here: this session cannot audit assumptions it does not know it made.
**ET-061-R1 requires an organization-independent review it has not received.**

This review follows the honest-self-disclosure precedent set by IR-063 and IR-069 rather
than the independence precedent of IR-056, IR-060, IR-064, IR-066, and IR-070.

## 1. Scope of this review

Nine checks, each stated as a question with a verdict and the evidence behind it: F-1
elimination; F-2 elimination; F-3 discharge; C-1 status; C-2 status; regression;
architecture boundaries; governance scope; Catalog/Matrix integrity. Then: whether this work
can now be submitted for organization-independent review.

## 2. Is F-1 eliminated?

**Yes.**

| Check | Finding |
|---|---|
| `SELECTING_DIRECTORY` published before the directory dialog? | **Yes** — `export()` now publishes and refreshes, then calls `self._directory_dialog()`. `test_selecting_directory_is_published_before_the_directory_dialog_opens` asserts the index relationship directly against the dialog call, which is precisely what the pre-existing sequence test could not see. |
| `EXPORTING` published before the synchronous export? | **Yes** — `test_exporting_is_published_before_the_synchronous_export_service_call`. |
| Does the UI get a *genuine* chance to repaint? | **Yes** — an injected `ui_refresh` seam, wired in production to `root.update_idletasks`. `test_every_blocking_export_step_publishes_then_repaints_then_blocks` pins the exact ten-event sequence across all three blocking steps. |
| Is the repaint mechanism free of re-entrancy? | **Yes, and this was checked rather than assumed.** `update_idletasks()` flushes idle (redraw) tasks only; it pumps neither user events nor timer events, so no second button click and no `after`-scheduled callback can be delivered inside it. `update()` would have done both. The choice is documented at both call sites. |
| Is the ordering pattern now uniform? | **Yes** — all three blocking export steps and `select_source()` now share one discipline, encoded in the single named method `_publish_then_refresh`. |
| Are the two previously dead status strings now reachable? | **Yes** — IR-070 Observation **O-a** is resolved by making them observable rather than by deleting them. |
| Is the existing `select_source()` workflow intact? | **Yes** — `test_select_source_still_publishes_selecting_before_the_file_dialog_opens` asserts its full event sequence; all 14 startup-error and 115 Desktop Shell cases pass unchanged. |
| Does the cancel path produce any erroneous export? | **No** — `test_the_cancel_path_publishes_the_waiting_state_and_still_exports_nothing`. |
| Is the analysis path affected? | **No** — `test_ui_refresh_is_never_called_at_construction_or_by_the_analysis_workflow`. |

**Observation O-1 (non-blocking).** The stale-`export_enabled` re-entrancy gap IR-070
described as "defect-in-depth" is now incidentally closed: publishing
`SELECTING_DIRECTORY` before the picker makes `export_enabled` correctly `False` for the
duration of the dialog. This was a consequence of the ordering fix, not a separate change,
and is recorded rather than claimed as scope.

## 3. Is F-2 eliminated?

**Yes**, and at the level IR-070 asked for — the invariant, not the symptom.

| Check | Finding |
|---|---|
| Cancel on a 2nd export preserves the 1st? | **Yes** — state stays `EXPORTED`, `output_directory` unchanged, four artifacts verified still on disk (real `ExportService`). |
| Overwrite-decline on a 2nd export preserves the 1st? | **Yes**, and `output_directory` is asserted **not** to be the declined directory — the specific defect where ET-061 pointed it at a never-exported folder. The pre-existing file at B is byte-verified untouched. |
| Failure on a 2nd export preserves the 1st? | **Yes**, *and* the error is reported simultaneously — `export_state == ERROR`, original message intact, `open_output_enabled` still `True`, artifacts still at A. |
| "Open Output Folder" still usable, and correct? | **Yes** — `test_open_output_folder_stays_usable_and_correct_after_a_failed_second_export` asserts the seam receives A, asserts it is not B, and asserts B was never even created. |
| Does only a successful export replace the prior output? | **Yes** — `test_a_successful_second_export_replaces_the_previous_output`. |
| Can a nonexistent/invalid path ever be retained or re-enabled? | **No, structurally.** `output_directory` is now *derived* from `export_result`, which is set only from a completed `ExportService.export`. `test_a_directory_that_was_never_exported_to_never_becomes_the_output_directory` covers the no-prior-success case. |
| Are genuine export errors masked? | **No** — only `ExportError` is caught, the message is published verbatim, and non-`ExportError` exceptions still propagate and still latch at `EXPORTING`, exactly as ET-061 deliberately had it. |
| Is the invariant explicitly asserted? | **Yes** — `_assert_export_invariants` (INV-1..INV-4) applied to **every** published `ViewState` across a success → cancel → decline → failure run, and again per F-2 test. |

**Observation O-2 (non-blocking, and the one thing a genuine reviewer should scrutinise
hardest).** ET-061-R1 **did not adopt** IR-070's literal invariant
`export_result is not None ⟺ export_state == EXPORTED`. It adopted an orthogonal-groups
formulation instead. The stated reason is sound on its face — the ⟺ form makes "export
failed **and** a valid prior output still exists" unrepresentable, which is the exact
pairing the Work Order requires — and the Execution Record §7 records the departure openly
rather than quietly satisfying the letter. This review judges the reasoning correct, but
notes that **this session is the wrong body to ratify its own departure from the
authorizing review's wording.** Flagged for the organization-independent reviewer as the
single highest-value thing to re-derive.

**Observation O-3 (non-blocking).** `open_output_enabled` is now `True` even while a
*subsequent* export is in flight, since a prior success genuinely still exists. This is
believed correct — the prior directory really does contain a completed export — but it is a
behaviour change beyond the literal wording of F-2, and is recorded as such rather than
buried.

## 4. Is F-3 correctly discharged?

**Yes.**

| Check | Finding |
|---|---|
| Was F-3 re-derived rather than copied? | **Yes** — from `RCR-007:40` (REQ-12212 = PyInstaller `--onedir`), `RCR-007:50` (REQ-12222), `ADR-0012:35` (D4), `ADR-0012:56` (D11). `test_req_12212_is_a_packaging_requirement_in_the_authoritative_basis` re-derives it in CI from RCR-007, not from any review's prose. |
| Is the original claim preserved? | **Yes** — the ET-061 Execution Record diff is **+85 / −0**. Not one pre-existing line was edited. `test_the_correction_addendum_preserves_the_original_claim_it_corrects` asserts the original §3 row is still verbatim present. |
| Is the original mapping explicitly flagged incorrect? | **Yes**, with the §3 row named as superseded and not to be relied upon. |
| Is it remapped to REQ-12222 / ADR-0012 D11? | **Yes**, and as **preserved, not advanced** — the weaker and correct claim. |
| Is REQ-12212 explicitly restated as not implemented? | **Yes** — "REQ-12212 was not implemented, verified, satisfied, or advanced by ET-061", extended to ET-061-R1. Test-guarded. |
| Is IR-070 F-3 / C-1 cited as the basis? | **Yes**, both, by name. |
| Is it non-retroactive? | **Yes** — dated, attributed, and explicitly stating the error was not known during ET-061, IR-068, or IR-069, with IR-070 named as the first review to find it. |
| Were IR-068 / IR-069 / IR-070 Decisions edited? | **No.** |
| Was any review rewritten to look as if F-3 was known at the time? | **No.** |
| Were REQ-12209/12210/12211 re-checked? | **Yes** — correctly attributed in ET-061 §3, untouched here; their stale registry statements are GOV-013's job. |

**Observation O-4 (non-blocking).** The Repository carries two formal-correction
conventions: a separate addendum file (ET-041, ET-055, ET-056) and — now — an appended
in-record addendum. ET-061-R1 chose the appended form, and IR-070 §10 had leaned toward "a
governance record" rather than an in-file edit. The chosen form is defensible (the diff
proves nothing historical was altered, and a GOV-013 reading §3 cannot miss the correction),
and the Execution Record §8 records the decision and its alternative explicitly. A later
governance decision may prefer relocation; nothing here obstructs that.

## 5. C-1 status

**Discharged, to the extent a non-independent session can discharge it.**

The Correction Addendum does everything C-1 requires: it rejects ET-061 §3's REQ-12212 row,
remaps the evidence to REQ-12222 / ADR-0012 D11 as preserved-not-advanced, restates
REQ-12212 as not implemented, and does so by record without retroactive editing. C-1's
stated trigger is *"before any GOV-013 reconciliation registers ET-061's evidence"* —
GOV-013 has not been started, so the correction lands ahead of its deadline, which is the
intended order.

**Residual:** C-1 was written by IR-070, an organization-independent review. Whether this
session's addendum satisfies it is properly IR-070's successor's call, not this session's.
**This review records C-1 as discharged-pending-confirmation, not as closed.**

## 6. C-2 status

**Discharged as to remediation; residual as to confirmation.**

C-2 required F-1 and F-2 each to be *either* remediated under an authorized remediation Work
Order *or* explicitly accepted with recorded rationale. Both were **remediated**, under
ET-061-R1, which is the disposition IR-070 §15 recommended for F-2 and called cheap and
worthwhile for F-1. IR-070's three named missing tests — ordering relative to the dialog
call, second-attempt cancel, second-attempt error — all exist, and eleven more besides.

**Residual:** the same as C-1. Confirmation that C-2 is satisfied belongs to an
organization-independent reviewer. ET-061 therefore remains **not Closed**.

## 7. Regression

| Check | Finding |
|---|---|
| Baseline reproduced before any change? | **Yes** — 527 passed, 1 skipped, 2 warnings |
| Post-change full regression | **552 passed, 1 skipped, 2 warnings** |
| Delta | **+25, by addition only.** No test removed, renamed, split, weakened, or changed outcome. A-6 met with no justification required. |
| Skip | Unchanged, pre-existing, environmental (symlink creation not permitted) |
| Warnings | Unchanged, pre-existing (`jsonschema.RefResolver` deprecation, ×2 at collection) |
| `git diff --check` | Exit 0 |
| `pip check` | No broken requirements; nothing installed, upgraded, or removed |
| Are the new tests genuine guards? | **Yes — mutation-verified.** With the two production files reverted to committed HEAD content, **14 of 25 new cases failed**; both files were then restored and SHA-256-verified identical. This is the single most useful piece of evidence in the record, because it rules out tests written to fit already-passing code. |

**Test-quality note.** All 25 new cases were re-read, not counted. They contain real
behavioural assertions; several verify effects on real files written by the real
`ExportService` rather than by a fake. No tautologies and no placeholders were found.

## 8. Architecture boundaries

| Boundary | Verdict |
|---|---|
| `AnalysisService` sole analysis-orchestration boundary | **Held** — file diff empty; orchestration untouched |
| `ExportService` sole export boundary | **Held** — file diff empty; exactly one `.export(...)` call site, now AST-asserted |
| No second export mechanism | **Held** — no write-shaped call in either changed module, statically guarded |
| No new threading/async model | **Held** — exactly one `Thread(...)` construction (ET-059's), none in `main_window.py`; no executor, task, subprocess, shell, network, or telemetry |
| ADR-0012 D10 | **Not violated** — it constrains only the pipeline call, which is byte-unchanged. Export stays synchronous as ET-061 disclosed; `update_idletasks` adds no concurrency |
| ADR-0012 D8 / D9 / D11 | **Held** — overwrite confirmation still precedes any write; only `ExportError` caught; `os.startfile` still confined to `open_output_folder` (AST guard passing) |
| `Popen` / `system` / `spawnl` / `execv` static guard | **Held, unmodified, passing** |
| `ResourceLocator` | **Untouched** — file diff empty; no new resource derivation |
| `composition.py` | **Untouched** |
| Import inertness | **Held** — 9 inertness cases plus a direct fresh-interpreter import |
| Unrelated UI features | **None** — `main_window.py` diff is +12 lines with no widget added or removed |

## 9. Governance scope

| Check | Verdict |
|---|---|
| Changed-file set within authorization? | **Yes** — 4 modified + 3 added, every one on the Work Order's allowed list |
| Any forbidden file touched? | **No** — combined diff over `analysis_service.py`, `export_service.py`, `resource_locator.py`, `composition.py`, `adr/**`, `spec/**`, `pyproject.toml`, `wheelhouse/**` is empty |
| Any production file outside `desktop_app/shell/` changed? | **No** — the "prove it is unavoidable" clause was never invoked |
| ET-060 / IR-067 / IR-069 / IR-070 / `wheelhouse/` modified, deleted, cleaned, or staged? | **No** — all six untracked entries left exactly as found |
| Any requirement status promoted? | **No** — the addendum withdraws a claim and registers nothing |
| GOV-013 started, created, derived, or scoped? | **No** |
| ET-062 started, created, or derived? | **No** |
| ET-061 Closed? | **No** |
| Push, tag, or release? | **No** |
| Did the session ever describe itself, IR-068, or IR-069 as organization-independent? | **No** — all three are labelled session-level wherever they appear |

**Observation O-5 (non-blocking, disclosed by the Execution Record itself).** The six
governance-evidence tests assert facts about governance *documents* and sit inside a module
whose stated scope is `run_controller`. They live there because the Work Order confined this
session to an existing file set rather than authorizing a new test module. They are isolated
in a labelled section, the module docstring discloses the exception, and the Execution
Record §11 records it. This review judges scope discipline the right trade against module
purity, and notes that these tests will need deliberate updating if the addendum's wording is
ever revised (Execution Record R-6).

## 10. Are the Catalog and Matrix unmodified?

**Yes — verified three ways, not asserted.**

| Check | Result |
|---|---|
| `git hash-object spec/04-requirements-catalog.md` | `842bbaffbba6cbecd03ae4f9b3bd00ce5005e8b3` — **identical to the pre-change baseline** |
| `git hash-object spec/governance/traceability-matrix.md` | `2fdbfdd939f5ee062ac5026b5b4c087f2eaf6e34` — **identical to the pre-change baseline** |
| `git diff --name-only -- spec` | **Empty** |
| `git status --porcelain` | Neither file appears |
| Test guard | `test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1` asserts Catalog v1.14.0, the intact "REQ-12212 … remain **not implemented**" statement in both, and that neither file mentions ET-061-R1 |

Both registries remain **correct** about REQ-12212 and **stale** about
REQ-12209/12210/12211. Reconciling the staleness is GOV-013's authorized job and was
correctly not attempted here.

## 11. Findings and Observations

| ID | Severity | Blocking | Summary |
|---|---|---|---|
| O-1 | — | No | The stale-`export_enabled` re-entrancy gap is incidentally closed by the ordering fix |
| **O-2** | — | No | **ET-061-R1 deliberately departed from IR-070's literal invariant wording, for a stated and defensible reason. This session is the wrong body to ratify its own departure — the highest-value item for an independent reviewer to re-derive.** |
| O-3 | — | No | `open_output_enabled` is now true while a *later* export is in flight; believed correct, recorded as a behaviour change beyond F-2's literal wording |
| O-4 | — | No | An appended in-record addendum was chosen over the separate-file convention; both conventions exist in this Repository, and the choice is documented with its alternative |
| O-5 | — | No | Six governance-document tests live in a module scoped to `run_controller`; disclosed, isolated, and relocatable |
| **O-6** | — | **No, but decisive** | **This review is not organization-independent.** ET-061-R1 has received no independent scrutiny whatsoever. |

**No blocking finding was identified by this review** — which is exactly the result a
self-review is least entitled to be confident about.

## 12. Decision

```
Approved with Observation
```

**Explicitly labelled a SESSION-LEVEL decision. This is NOT an organization-independent
approval, and it does not discharge any organization-independent-review obligation.**

**Basis.** Every acceptance criterion A-1..A-10 in the ET-061-R1 Work Order is met on
evidence re-checked here: F-1 and F-2 are eliminated at root-cause level rather than
patched; the `ViewState` invariant is stated in the type and asserted over every published
state; the F-3 correction is auditable and provably non-retroactive (+85/−0); the new tests
are mutation-verified to fail on ET-061's committed code; the full regression rose 527 → 552
by addition only; every architecture boundary holds; and the Catalog and Matrix are
byte-identical. No forbidden file was touched, no untracked pre-existing artifact was
modified or staged, and neither GOV-013 nor ET-062 was begun.

**Why "with Observation" and not a clean Approval.** Six observations stand, of which O-2
matters most: this session departed from the authorizing review's literal invariant wording
on its own judgement. The departure is reasoned and disclosed rather than silent, which is
the right way to do it — but a session ratifying its own departure from the review that
authorized it is precisely the structural weakness IR-070 §10 documented when F-3 survived
IR-068 and IR-069. O-6 is not really an observation about the work; it is an observation
about this document.

**Why not Conditionally Approved.** No condition this session could attach would be
meaningfully verified by this session. The one thing genuinely outstanding —
organization-independent scrutiny — is not a condition this review can impose or discharge;
it is the next step, recorded in §13.

## 13. Closure Recommendation

| Question | Answer |
|---|---|
| Can this work be submitted for organization-independent review? | **Yes.** The baseline is clean, the regression is green and additive, the changed-file set is authorized and self-contained, the mutation check is on record, and every departure and judgement call is disclosed rather than buried. It is in a reviewable state. |
| Can ET-061-R1 be Closed? | **No — not by this review.** It has received no organization-independent review. |
| Can ET-061 be Closed? | **No.** C-1 and C-2 are discharged *pending confirmation* by an organization-independent reviewer; only that reviewer can convert them to closed. |
| Is C-1 discharged? | **Substantively yes, formally pending confirmation** (§5) |
| Is C-2 discharged? | **Remediation yes, confirmation residual** (§6) |
| Can GOV-013 proceed now? | **Not yet.** GOV-013 should follow ET-061's Closure, which follows the organization-independent review of ET-061-R1. When it does run, it **must** re-derive every REQ mapping from RCR-007 and must read the ET-061 Correction Addendum — ET-061 §3's REQ-12212 row must not be consumed. |
| Are ET-062's preconditions satisfied? | **No.** All three of IR-070's gates still stand: organization-independent review of the remediation, ET-061 Closure, and GOV-013 reconciliation. |
| What should happen to the untracked ET-060 / IR-067 / IR-069 / IR-070 artifacts? | **A separate governance decision** (IR-070 F-4). Untouched here, and outside this session's authority. |

**Recommended next action, in order, none of them performed here:**

1. **Obtain an organization-independent review of ET-061-R1** — a different session and agent instance, re-deriving every claim from the repository. Direct it especially at O-2 (the invariant departure), at the mutation check's completeness, and at whether the Correction Addendum genuinely discharges C-1.
2. **Close ET-061** once that review confirms C-1 and C-2.
3. **Authorize and execute GOV-013** — post-ET-061 requirements and traceability reconciliation, re-deriving REQ-12209/12210/12211 from source and RCR-007, correcting the registries' now-false "No complete user workflow, report preview, or export interaction exists" statements, and explicitly stating the adopted reading of REQ-12209's "automatically" (IR-070 O-e).
4. **Only then** consider ET-062 scope derivation.
5. **Separately**, decide the disposition of the untracked ET-060, IR-067, IR-069, and IR-070 artifacts.

## 14. Explicit Non-Actions of this review

| Non-action | Confirmed |
|---|---|
| Any production or test file modified by this review | **No** — this review is read-only over the ET-061-R1 changes |
| ET-061 or ET-061-R1 Closed | **No** |
| Organization-independent review performed or claimed | **No** |
| GOV-013 created, started, or derived | **No** |
| ET-062 created, started, or derived | **No** |
| Requirements Catalog or Traceability Matrix modified | **No** |
| ADR / RCR modified | **No** |
| IR-068 / IR-069 / IR-070 modified | **No** |
| ET-060 / IR-067 / `wheelhouse/` modified or staged | **No** |
| Push, tag, or release | **No** |

## Traceability

**IR-071** (this review — **session-level, NOT organization-independent, and explicitly not
a discharge of any organization-independent-review obligation**); identifier verified
unclaimed by listing `tasks/` (IR-070 was the highest existing IR); ET-061-R1 Work Order and
Execution Record (**Complete — organization-independent review pending**), both authored by
this same session; the ET-061 Execution Record **Correction Addendum** (+85/−0, appended);
ET-061 (**Complete — organization-independently reviewed, Conditionally Approved, not
Closed**), commit `61c7c469e49b786d87e97bb1c522e6335201c985`; **IR-070**
(**organization-independent**, Conditionally Approved — the authorizing review; untracked,
unmodified, not in commit scope), findings F-1/F-2/F-3/F-4 and conditions C-1/C-2; IR-068
(**session-level**, unmodified); IR-069 (**session-level by its own disclosure**, untracked,
unmodified); self-disclosure precedent from IR-063 and IR-069; ADR-0012 (Accepted,
unmodified) D1–D12; RCR-007 (Approved, unmodified) REQ-12201..12222; DOC-004 v1.14.0
`spec/04-requirements-catalog.md` (**unmodified**, blob `842bbaff…`);
`spec/governance/traceability-matrix.md` (**unmodified**, blob `2fdbfdd9…`);
`spec/governance/eds-001/review-standard.md` (EDS-IR-001) as the applied Approval rule;
**organization-independent review of ET-061-R1 (required, not performed, not claimed)**;
**GOV-013 (not authorized, not created, not started)**; **ET-062 (not authorized, not
created, not started)**.
