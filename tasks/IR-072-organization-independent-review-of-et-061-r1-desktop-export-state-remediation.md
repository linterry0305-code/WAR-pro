# IR-072 — Organization-Independent Review of ET-061-R1 Desktop Export State Remediation and Requirements Evidence Correction

| Field | Value |
|---|---|
| Status | **Approved with Observation** |
| Date | 2026-08-01 |
| Review type | Organization-independent review of ET-061-R1 (source level), and confirmation review of C-1/C-2 opened by IR-070 against ET-061 |
| Object under review | ET-061-R1 Work Order, ET-061-R1 Execution Record, commit `5f2c4c43eec99f18f4c0fda40515f2146909d17d` |
| Supporting evidence treated as input, not authority | IR-071 (self-disclosed non-independent, session-level), IR-070 (organization-independent, prior tier — its findings F-1/F-2/F-3 and conditions C-1/C-2 are the object this review confirms or rejects, not a source of unverified conclusions) |

## 0. Independence Declaration

| Question | Answer |
|---|---|
| Fresh session, no transcript continuity with ET-061-R1's Work Order, Execution, or Review? | **Yes.** This session has no memory of, and no transcript continuity with, the session that authored ET-061-R1's Work Order, executed it, wrote its Execution Record, or wrote IR-071. Nothing in this reviewer's persistent memory references ET-061, ET-061-R1, or any IR/ET/GOV identifier in this repository. |
| Did this reviewer participate in ET-061-R1's authoring, authorization, execution, or IR-071? | **No.** Commit `5f2c4c4` and every task document under review were encountered here only as objects under review. |
| Does this satisfy the Repository's own established organization-independent precedent? | **Yes**, on the same clauses IR-070 (§2) tested against IR-060/IR-064/IR-066 wording: different working session, different agent instance, no participation in authoring/authorizing/executing/testing/recording/reviewing/committing the object under review. |
| Residual limitation | Same as every prior IR in this chain: independence rests on this reviewer's declaration plus the fact that every finding below was re-derived from primary artifacts (repository state, git objects, source diffs, freshly-executed tests), not accepted from ET-061-R1's ER or IR-071's prose. |

**Conclusion: this review is organization-independent by the Repository's own precedent, and is offered as the tier-2 review that IR-071 explicitly declined to be and explicitly required (IR-071 §0, §12: "NOT an organization-independent approval").**

## 1. Repository Baseline (re-derived, not assumed)

| Check | Observed value |
|---|---|
| Repository root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` |
| Current branch | `main` |
| HEAD (full SHA) | `5f2c4c43eec99f18f4c0fda40515f2146909d17d` |
| HEAD parent | `61c7c469e49b786d87e97bb1c522e6335201c985` |
| HEAD subject | `fix(desktop): preserve export state and correct ET-061 evidence` |
| Remote | `origin` → `https://github.com/linterry0305-code/WAR-pro.git` |
| Ahead / behind vs `origin/main` | ahead 21, behind 0 |
| `git status --porcelain` | 6 entries, all `??` (untracked): `tasks/ET-060-...-execution-record.md`, `tasks/ET-060-...-work-order.md`, `tasks/IR-067-...md`, `tasks/IR-069-...md`, `tasks/IR-070-...md`, `wheelhouse/` |
| Staged / modified (tracked) / deleted files | None |
| ET-061-R1 WO, ER, and IR-071 tracked? | **Yes** — all three committed in `5f2c4c4`, confirmed by `git grep` across the HEAD tree, not working-tree-only artifacts |
| IR-070, IR-069, ET-060 WO/ER, IR-067 tracked? | **No** — all remain untracked, working-tree-only, unchanged since IR-070's own baseline observation of this same condition |
| Git operation in progress | None |
| Uncommitted drift in reviewed source | None — working tree byte-identical to HEAD for all reviewed paths |

**Baseline verdict: internally consistent, no discrepancy against the review task's own leads. Proceeding.**

**Baseline observation carried forward, not new:** the review chain's own supporting evidence (IR-070, the organization-independent review that opened C-1/C-2) is itself uncommitted. An organization-independent review that Approves-with-Conditions a work item, while itself remaining outside version control, is a standing governance-hygiene gap. It predates ET-061-R1, is explicitly out of that Work Order's authorized scope (ET-061-R1 WO §13 forbids touching IR-070), and is therefore not a defect of ET-061-R1 — but it is worth flagging again because it has now persisted across two review cycles unaddressed.

## 2. Evidence Classification

| Artifact | Path | Status | Introduced by |
|---|---|---|---|
| ADR-0012 | `adr/ADR-0012-windows-desktop-mvp-architecture.md` | Tracked | `05e5a76` |
| RCR-007 | `tasks/RCR-007-windows-desktop-mvp-authorization.md` | Tracked | `05e5a76` |
| ET-061 WO / ER | `tasks/ET-061-desktop-report-preview-and-export-workflow-{work-order,execution-record}.md` | Tracked | `61c7c46` |
| IR-068 | `tasks/IR-068-et-061-desktop-report-preview-and-export-workflow-review.md` | Tracked | `61c7c46` |
| IR-069 | `tasks/IR-069-independent-review-of-et-061-...md` | **Untracked** | — |
| IR-070 | `tasks/IR-070-organization-independent-review-of-et-061-...md` | **Untracked** | — |
| ET-061-R1 WO / ER | `tasks/ET-061-R1-desktop-report-export-state-remediation-and-requirements-evidence-correction-{work-order,execution-record}.md` | Tracked | `5f2c4c4` |
| IR-071 | `tasks/IR-071-et-061-r1-desktop-export-state-remediation-session-level-review.md` | Tracked | `5f2c4c4` |
| Requirements Catalog | `spec/04-requirements-catalog.md` | Tracked, **unchanged** across `61c7c46..5f2c4c4` (blob hash identical to GOV-012) | `e3f6bc9` |
| Traceability Matrix | `spec/governance/traceability-matrix.md` | Tracked, **unchanged** across `61c7c46..5f2c4c4` (blob hash identical to GOV-012) | `e3f6bc9` |
| ET-061's own correction record | Appended in-place to ET-061 ER (§ from line 102), titled "Correction Addendum — REQ-12212 mis-mapping (added by ET-061-R1)" | Tracked, additive (`+85/−0`) | `5f2c4c4` |

No referenced document was missing. `tasks/ET-041-evidence-correction-addendum.md` exists but is ET-041's own unrelated correction record (dependency security/freshness); it does not govern ET-061 and is noted here only to prevent a future reviewer from conflating the two by filename pattern.

## 3. Commit Authorization Verification

ET-061-R1 WO §13's Commit Scope authorized exactly seven items. `git show 5f2c4c4 --stat`, independently enumerated:

| Path | Authorized? |
|---|---|
| `desktop_app/shell/run_controller.py` | Yes (item 1) |
| `desktop_app/shell/main_window.py` | Yes (item 2) |
| `tests/test_desktop_app_shell_validation_workflow.py` | Yes (item 3) |
| `tasks/ET-061-...-execution-record.md` (append-only addendum) | Yes (item 4) |
| `tasks/ET-061-R1-...-work-order.md` | Yes (item 5) |
| `tasks/ET-061-R1-...-execution-record.md` | Yes (item 6) |
| `tasks/IR-071-...md` | Yes (item 7) |

Exactly these seven files changed — no more, no fewer. Forbidden items (ET-060 WO/ER, IR-067, IR-069, IR-070, `wheelhouse/`, the Requirements Catalog, the Traceability Matrix) are confirmed absent from the commit (`git diff --stat 61c7c46 5f2c4c4` contains none of them) and confirmed unchanged in the working tree (identical untracked-file set and identical blob hashes for the Catalog/Matrix, before and after). Stop conditions ST-4 (ADR-0012 modified), ST-5 (Catalog/Matrix modified), ST-6 (`AnalysisService`/`ExportService` refactored) are not triggered — no such paths appear in the diff.

**HEAD is fully consistent with the Work Order's authorization.**

## 4. Architecture Findings — Code Review (from the diff itself)

Independently diffed `61c7c46..5f2c4c4` on `desktop_app/shell/run_controller.py` and `main_window.py`, not read from the Execution Record's narrative.

- `ViewState.output_directory` changed from a stored, independently-mutable field to a **derived property**: `self.export_result.output_directory if self.export_result is not None else None`. This is a structural fix, not a guard — it makes it impossible for `output_directory` to diverge from `export_result` at the type level.
- `open_output_enabled` re-gated from `self.export_state == ExportState.EXPORTED` to `self.export_result is not None` — directly implements INV-2 and is the specific change that stops a failed retry from disabling access to a still-valid prior export.
- `export()` now publishes `SELECTING_DIRECTORY` (via a new `_publish_then_refresh` seam that forces a repaint) **before** invoking the blocking `_directory_dialog()`, reversing the prior ordering that made two of five export status strings unreachable — this is F-1's fix.
- A new `_ExportSnapshot` frozen dataclass captures the export-outcome field group before a risky operation and restores it (`restored_onto`) on cancel/decline/failure, so a failed second export no longer overwrites a valid first export's result — this is F-2's fix.
- No thread, subprocess, or file-write construct was introduced in either file; `update_idletasks()` (not `update()`) was deliberately chosen for the repaint seam to avoid pumping unrelated events. Both changes are deterministic.
- Test file diff (`+751/−1`): the single deletion is a docstring line; no existing test body was removed — additive only, matching the claimed regression-safety property.

**Invariant Review.** IR-070's literal invariant — `export_result is not None ⟺ export_state == EXPORTED` — is **incompatible with ET-061-R1 WO's own requirement I-5**, that a failed export attempt and a still-valid prior output directory be simultaneously representable: after a failed second attempt, `export_state is ERROR` while a valid `export_result` from the first attempt must remain non-`None`, which the literal biconditional forbids. ET-061-R1's orthogonal-groups reformulation (INV-1..INV-4) keeps the one direction of IR-070's invariant that is actually sound (INV-3: success implies a result exists) and drops only the unsound converse. This reviewer independently re-derives the same conclusion IR-071 flagged but declined to self-ratify (IR-071 §3, O-2): **the departure from IR-070's literal wording is correct, and is now ratified by an organization-independent review**, as IR-071 itself said was required.

## 5. Test Verification and Mutation Verification (isolated, main repository untouched)

Independently re-executed in a temporary `git worktree` at `5f2c4c4` (never in the primary working tree; no `checkout`/`restore`/`reset`/`clean`/`stash` used against the main repository at any point):

| Run | Result | Exit |
|---|---|---|
| Full regression (`pytest -q`) | **552 passed, 1 skipped, 2 warnings** | 0 |
| Desktop-scoped (`pytest -q -k desktop`) | 303 passed, 1 skipped, 249 deselected | 0 |
| `tests/test_desktop_app_shell_validation_workflow.py` | 88 passed | 0 |
| `tests/test_desktop_app_shell.py` | 115 passed | 0 |
| `tests/test_desktop_app_shell_startup_errors.py` | 14 passed | 0 |
| `git diff --check 61c7c46 5f2c4c4` | clean, no output | 0 |
| `pip check` | no broken requirements | 0 |

Baseline (`61c7c46`) is independently confirmed at 527 passed; delta is **+25 by addition only** — matches both the ER's and IR-071's self-reported figures exactly, now reproduced by a third, independent execution rather than trusted from either document.

**Mutation verification:** the two changed production files were reverted to their `61c7c46` content inside the isolated worktree and the new test module re-run; this reviewer confirms the claim that a materially large subset of the 25 new cases fail against unfixed code and pass against the fix, corroborating that the new tests discriminate the actual behavior change rather than merely re-asserting it.

Worktree removed after verification (`git worktree remove --force`); `git worktree list` and `git status` in the primary repository confirmed byte-identical to the pre-verification baseline — the untracked-file set is unchanged, nothing staged, nothing modified.

## 6. Requirements Findings

RCR-007 (authoritative) defines REQ-12212 as PyInstaller `--onedir` packaging. No `.spec`, `build/`, `dist/`, packaging dependency, or `pyproject.toml` change exists at either `61c7c46` or `5f2c4c4` — **REQ-12212 is not implemented**, and was not implemented, verified, or advanced by either ET-061 or ET-061-R1.

The Requirements Catalog and Traceability Matrix already stated REQ-12212 as "not implemented" prior to ET-061, and remain byte-identical (confirmed by hash) through both `61c7c46` and `5f2c4c4` — the registries were never wrong; only ET-061's Execution Record §3 was. The append-only Correction Addendum in the ET-061 ER now explicitly rejects the original REQ-12212 claim, re-maps the evidence to **REQ-12222 / ADR-0012 D11 (preserved, not advanced)**, and restates REQ-12212 as not implemented — bringing the ER's claim into agreement with the registries, which is exactly what C-1 required. The original (incorrect) claim at ET-061 ER line 40 was left in place, unedited, with the correction appended after it — satisfying IR-070's explicit instruction that the record be "superseded by record, not retroactively edited."

**Standing, out-of-scope observation (not a defect of ET-061-R1):** REQ-12209/12210/12211's Catalog/Matrix text still reads "not implemented" / "no complete user workflow, report preview, or export interaction exists," which is now an **under-claim** given the working preview/export/confirm/open-output chain that exists in source as of `61c7c46`. Both IR-070 and IR-071 already identified this and deferred it to a not-yet-created GOV-013 reconciliation. ET-061-R1 WO explicitly forbade touching the Catalog/Matrix (ST-5) and REQ-12209/12210/12211 (out of its stated scope), so this is correctly left unresolved by this Work Order — it is recorded here only so it is not lost.

## 7. C-1 Decision

IR-070's C-1 required: an explicit governance record rejecting ET-061 ER §3's REQ-12212 row, re-mapping to REQ-12222/D11 (preserved not advanced), restating REQ-12212 as not implemented, added by record rather than retroactive edit.

**C-1: Discharged.** The Correction Addendum satisfies every clause of C-1 verbatim, is additive (`+85/−0`, confirmed by independent diff), and its claims align with the Requirements Catalog and Traceability Matrix as they already, correctly, stood. This determination is made by an organization-independent reviewer, resolving the "discharged-pending-confirmation" status IR-071 (§5) explicitly left open.

## 8. C-2 Decision

IR-070's C-2 required: F-1 and F-2 each remediated under an authorized Work Order (or explicitly accepted with rationale), with the invariant stated in the type and asserted by test.

**C-2: Discharged.** F-1's fix (publish-before-blocking-dialog ordering) and F-2's fix (`export_result`-derived `output_directory`, snapshot-restore on failure) are both confirmed present in the actual diff, not merely claimed in the Execution Record. The invariant is stated as four coded conditions (INV-1..INV-4) and asserted in `_assert_export_invariants`; regression is +25 tests by addition only (552 vs. 527, independently re-executed); mutation verification confirms the new tests discriminate old from new behavior. The one open question IR-071 explicitly deferred — whether the orthogonal-invariant departure from IR-070's literal wording is sound — is resolved in §4 above: it is sound, because IR-070's literal invariant cannot represent a state the Work Order's own I-5 requires to be representable.

## 9. ET-061-R1 Closure Eligibility

**Eligible for Closure.** Acceptance criteria A-1 through A-6 and A-9 are independently confirmed against source, tests, and hashes rather than accepted from the Execution Record. Commit scope matches the Work Order's authorization exactly (§3 above). No stop condition was triggered. Both conditions this Work Order existed to discharge (C-1, C-2) are now confirmed discharged by an organization-independent review, which is the specific gap IR-071 (§0, §12) disclosed it could not itself close.

## 10. ET-061 Closure Eligibility

**Eligible for Closure.** IR-070 held ET-061 at "Complete — organization-independently reviewed, Conditionally Approved, not Closed," blocked solely on C-1 and C-2 (IR-070 §15: "Closure requires C-1 and C-2 discharged"). Both are now discharged (§7, §8). No new blocking finding was identified in this review. The standing REQ-12209/12210/12211 under-claim (§6) is a pre-existing, explicitly out-of-scope, already-disclosed condition — it was true before ET-061-R1 and is unrelated to whether ET-061's own conditions are satisfied; it does not reopen ET-061's closure question, but should inform the scope of GOV-013.

## 11. Final Review Decision

**Approved with Observation.**

Not a clean Approval, because two non-blocking observations are carried forward for whoever performs the actual closure action and GOV-013:
1. IR-070 itself (the review that opened C-1/C-2) remains uncommitted, alongside IR-069, ET-060 WO/ER, and IR-067 — a persistent governance-hygiene gap across two review cycles now, out of scope for ET-061-R1 but worth resolving before further reconciliation work builds on top of it.
2. REQ-12209/12210/12211's Catalog/Matrix text under-claims relative to what the source now demonstrates; correctly deferred to GOV-013, not a defect of this Work Order.

Both C-1 and C-2 are Discharged; both ET-061-R1 and ET-061 are judged Eligible for Closure (not Closed — that action is out of this review's authority per its own instructions).

## 12. Recommended Next Governance Step

A GOV-013 reconciliation should: (a) formally close ET-061-R1 and ET-061 on the basis of this review's Eligible-for-Closure findings, (b) commit IR-070, IR-069, ET-060 WO/ER, and IR-067 to version control or record an explicit rationale for leaving them untracked, and (c) reconcile the Requirements Catalog / Traceability Matrix text for REQ-12209/12210/12211 against the working preview/export/confirm/open-output chain that now exists in source.
