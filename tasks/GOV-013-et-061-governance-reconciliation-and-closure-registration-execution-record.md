# GOV-013 - ET-061 Governance Reconciliation and Closure Registration (Execution Record)

| Field | Value |
|---|---|
| Status | **Complete — independent review pending** |
| Date | 2026-08-01 |
| Type | Governance Reconciliation — no Runtime Development |
| Discharges | IR-072 §12's Recommended Next Governance Step |
| Does **not** discharge | Any release blocker; RB-1..RB-11 and RB-12's not-fully-discharged half all stand; REQ-12213/12212/12214..12217 remain not implemented |

## 1. Baseline (verified before modification)

Root `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`; branch `main`; HEAD `acd57e69734a73e1a205b2e747cf0ed2cb3e2a6a` ("docs(ir-072): independently review ET-061-R1 remediation"); parent `5f2c4c43eec99f18f4c0fda40515f2146909d17d`; `git status --short` = 6 untracked entries (ET-060 WO/ER, IR-067, IR-069, IR-070, `wheelhouse/`), nothing staged, nothing modified; ahead 22, behind 0; no tag at HEAD; no git operation in progress. All matched the leads supplied to this session. Re-read, not re-derived from any prior session, per this session's own reconstruction gate: ADR-0012, RCR-007, ET-061 WO/ER (including the Correction Addendum), ET-061-R1 WO/ER, IR-068, IR-069, IR-070, IR-071, IR-072, the Requirements Catalog, and the Traceability Matrix.

## 2. Authorization

The Work Order (`tasks/GOV-013-et-061-governance-reconciliation-and-closure-registration-work-order.md`) was authored `Proposed — not authorized for execution`; **this session's GOV-013 execution instruction is the authorization source**, not a Repository-resident artifact — the same structural limitation IR-058/IR-060/IR-062/IR-064/GOV-012 all recorded. The Work Order's Status row was **not** rewritten.

## 3. Files changed

| File | Action |
|---|---|
| `spec/04-requirements-catalog.md` | Modified — 6 hunks: `Version` 1.14.0→1.15.0 and `Last updated` (metadata block); the GOV-cycle citation sentence; insertion of item (e) into the REQ-12201..12222 constraint bullet; the REQ-12209/12210/12211/12212 status sentence; the "already committed" ET list; one appended revision row (1.15.0) |
| `spec/governance/traceability-matrix.md` | Modified — 5 hunks, all inside the GOV-008 section (prose paragraph ×2, and the REQ-12201..12222 row's Object/Implementation/Test/Review/Status columns) |
| `tasks/GOV-013-...-work-order.md` | Created |
| `tasks/GOV-013-...-execution-record.md` | Created (this file) |
| `tasks/GOV-013-et-061-and-et-061-r1-closure-evidence.md` | Created |
| `tasks/ET-060-...-work-order.md`, `tasks/ET-060-...-execution-record.md`, `tasks/IR-067-...md`, `tasks/IR-069-...md`, `tasks/IR-070-...md` | **Staged as-is, byte-unmodified** — see §7 |

`git diff --name-only -- desktop_app tests adr pyproject.toml` → **empty**, independently re-confirmed. No product code, no test, no ADR, no RCR, and no `pyproject.toml` was touched.

## 4. Requirement-state reconciliation

| Requirement | Before (v1.14.0 / GOV-012) | After (v1.15.0 / GOV-013) | Source of the advancement |
|---|---|---|---|
| REQ-12209 | Write-side mechanics only (ET-055), no real caller | **Implemented at source level** | ET-061's `RunController.export()`/`_run_export()` calling the real `ExportService`, exercised by `test_a_successful_export_writes_exactly_the_four_fixed_artifacts` |
| REQ-12210 | Fail-closed precondition only (ET-055); user-confirmation surface not implemented | **Implemented at source level** | ET-061's overwrite-confirmation flow (`ExportState.CONFIRMING_OVERWRITE`, `confirm_overwrite` seam), test-guarded |
| REQ-12211 | Write-side mechanics only (ET-055), no real caller | **Implemented at source level** | Same evidence as REQ-12209 — real-directory-only output now exercised end-to-end at source level |
| REQ-12212 | Ambiguously claimed (ET-061 §3's original, mis-mapped row) | **Not implemented — unchanged**, mapping corrected | ET-061-R1's Correction Addendum: REQ-12212 is a packaging requirement (ADR-0012 D4/D12); no `.spec`/`build/`/`dist/`/binary exists |
| REQ-12222 | Implemented at source level (GOV-012) | **Implemented at source level — unchanged**, preserved not advanced | The "open output folder" action is the correct evidence for REQ-12222/D11, not REQ-12212, per the Correction Addendum |
| REQ-12213, REQ-12214..12217 | Not implemented / partially implemented | **Unchanged** | No packaging/binary evidence exists; not touched by ET-061 or ET-061-R1 |

**No requirement was promoted beyond what ET-061's own Execution Record §3, its Correction Addendum, and ET-061-R1's Execution Record §16 already evaluated as true, each independently re-derived and confirmed by IR-072 §4–§6.** No requirement was demoted.

## 5. ET-061 and ET-061-R1 disposition

Both recorded as **Closed** in the Catalog and Matrix, citing:
- **ET-061**: IR-068 (session-level supporting review) and IR-070 (organization-independent review, commit `61c7c469e49b786d87e97bb1c522e6335201c985`, Conditionally Approved pending Conditions C-1/C-2, now discharged per IR-072).
- **ET-061-R1**: IR-071 (session-level supporting review) and IR-072 (organization-independent review, commit `acd57e69734a73e1a205b2e747cf0ed2cb3e2a6a`, Approved with Observation).

Full citation chain and evidence detail: `tasks/GOV-013-et-061-and-et-061-r1-closure-evidence.md`, matching IR-072 §9–§11's own findings exactly, not asserted independently of it.

## 6. Runtime/test/architecture modification check

Re-confirmed by three independent means: (a) `git diff --name-only` restricted to `desktop_app`, `tests`, `adr`, `pyproject.toml` → empty; (b) the full regression suite re-executed via the repository's own `.venv` — see §8 for the one expected, self-documented exception; (c) direct read of both modified files confirms every hunk lands inside metadata/constraint-bullet/revision-row (Catalog) or the GOV-008 section only (Matrix).

## 7. Untracked Governance Chain — decision

Re-examined `tasks/ET-060-desktop-mvp-scope-derivation-and-repository-reconstruction-{work-order,execution-record}.md`, `tasks/IR-067-et-060-desktop-mvp-scope-derivation-review.md`, `tasks/IR-069-independent-review-of-et-061-...md`, `tasks/IR-070-organization-independent-review-of-et-061-...md`.

**Why still untracked.** No document anywhere in the Repository states these files are untracked by design. IR-070 itself flagged this as its own Finding **F-4** (an evidence-boundary gap, not a defect of ET-061); ET-061-R1's Execution Record repeated it as **Residual Risk R-5**; IR-072 repeated it again as a standing observation in its Final Review Decision. Three independent reviews across two sessions have now named the same gap without anyone being authorized to close it — each Work Order that touched this area (ET-061, ET-061-R1) explicitly forbade touching these files, and no prior GOV cycle's authorization boundary included them.

**Decision: commit them, unmodified.** Reasoning:
1. They are **Governance Documents** — squarely inside this Work Order's and the Commit Gate's authorized category (`tasks/ET-*`, `tasks/IR-*`), not `desktop_app/`, `tests/`, `adr/`, `pyproject.toml`, or Runtime.
2. **IR-070 is the organization-independent review whose Conditions C-1/C-2 this very GOV-013 record cites as the basis for closing ET-061.** Closing ET-061 on the authority of a review document that is itself absent from version control would be a governance defect worse than the one being fixed. The same applies transitively to ET-060/IR-067 (ET-061's own stated origin) and IR-069 (the superseded session-level review IR-070 explicitly built on and superseded).
3. All five files were independently confirmed sealed, finalized documents before staging — none carries a "draft," "do not commit," or "not authorized" status marker (`ET-060 WO`: Proposed status refers only to its own implementation-execution authorization, not to whether the document may be version-controlled; `ET-060 ER`: Complete — independent review pending; `IR-067`: Approved with Observation; `IR-069`: Approved with Observation; `IR-070`: Conditionally Approved).
4. Committing them **as-is, byte-unmodified** — verified by `git diff` against the working tree being empty for these paths both before and after `git add` — preserves the append-only, non-retroactive-editing discipline this Repository has used for every prior correction (ET-041, ET-055/056 Governance Addenda, ET-061's own Correction Addendum). No content is rewritten; only their version-control status changes.

`wheelhouse/` is **explicitly out of scope for this decision** — it is not part of the "governance chain" the task named, is unrelated to ET-060/ET-061 evidence, and remains untracked, untouched, exactly as every prior review (through IR-072) left it. Its disposition is a separate governance question this Work Order was not authorized to resolve.

## 8. Validation Results

All runs in the repository's pre-existing `.venv`. No package installed, upgraded, or removed.

| Check | Result |
|---|---|
| `python -m pytest -q` (full regression, post-edit) | **551 passed, 1 failed, 1 skipped, 2 warnings** |
| The one failure | `tests/test_desktop_app_shell_validation_workflow.py::test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1` |
| `git diff --name-only -- desktop_app tests adr pyproject.toml` | Empty — confirmed no Runtime, test, ADR, or RCR file was touched |
| `git diff --check` | Clean, exit 0 |
| `git status --porcelain` | Exactly the expected change set (§3) |

**On the one failure — not a regression, and not fixed here.** The failing test's own docstring reads: *"Catalog/Matrix reconciliation is GOV-013's job, explicitly out of ET-061-R1's scope."* It is a temporal scope-boundary guard ET-061-R1 wrote to assert that, as of its own commit, the Catalog was still at v1.14.0 and contained no `"ET-061-R1"` string. **That assertion was true when ET-061-R1 made it and is expected to become false the moment GOV-013 performs the reconciliation ET-061-R1 explicitly deferred to it** — which is exactly what this record does. `tests/` is forbidden to this Work Order (§3), so the test is left exactly as committed; this failure is disclosed here rather than hidden, silently worked around, or used to justify reverting the Catalog/Matrix edits. No `desktop_app/` behavior is affected — the assertion is entirely about governance-document text. **551 of 552 tests unaffected; the 552nd fails for the reason it was written to fail.**

## 9. Documentation drift check

**No underclaim remains** for REQ-12209/12210/12211: both registries now state "implemented at source level," matching what ET-061 and ET-061-R1's own evidence supports. **No overclaim was introduced**: REQ-12212 stays "not implemented," REQ-12213 stays "partially implemented," REQ-12214..12217 stay "not implemented," RB-1..RB-11 stay standing, RB-12 stays "not fully discharged," and no release, packaging, or binary claim exists anywhere in either registry.

## 10. Final status

```
Complete — independent review pending
```

GOV-013 is **not Closed**. Closure requires an organization-independent review (a future IR, following the GOV-009..GOV-012/IR-065..IR-066 precedent) — this Work Order does not authorize it.

## 11. ET-062 Readiness Assessment

Checked independently against the reconciled registries and the Repository state:

- Catalog and Matrix now agree with HEAD through ET-061-R1 — no known documentation underclaim remains for REQ-12209/12210/12211.
- ET-061 and ET-061-R1 are both recorded **Closed** in both registries.
- REQ-12212, REQ-12213, REQ-12214..12217 remain not implemented / partially implemented; release blocking remains **Yes** — the release boundary is intact and unweakened.
- **The one remaining gate**: GOV-013 itself is `Complete — independent review pending`, not Closed — the same one-cycle-behind pattern every prior GOV cycle has been in before its own IR. A future ET-062 candidate derivation should wait for GOV-013's own organization-independent closure, for exactly the reason IR-064 §15 item 5 and GOV-012 §9 already gave: deriving the next ET from a not-yet-independently-closed reconciliation repeats the same governance gap one cycle early.

**Verdict: Not yet Eligible for ET-062.** Sole blocking item: **GOV-013's own organization-independent closure has not yet occurred.** This record does not start, create, or derive ET-062, and stops here as instructed.

## Traceability

GOV-013 (this record); GOV-013 Work Order (**Proposed — not authorized for execution**, unedited); Closure Evidence (`tasks/GOV-013-et-061-and-et-061-r1-closure-evidence.md`); trigger: IR-072 §12; **ET-061 (Closed, `61c7c469`, IR-068 + IR-070)**; **ET-061-R1 (Closed, `5f2c4c43`, IR-071 + IR-072)**; IR-070 (organization-independent, opened C-1/C-2 — now committed by this record, §7); IR-072 (organization-independent, `acd57e69`, discharged C-1/C-2, sealed, unedited); DOC-004 **v1.14.0 → v1.15.0**; `spec/governance/traceability-matrix.md` (GOV-008 section reconciled); GOV-012 (Closed, IR-065, IR-066) — the precedent this repeats; ET-062 (**not authorized, not scoped, not derived, not prepared, not started**).
