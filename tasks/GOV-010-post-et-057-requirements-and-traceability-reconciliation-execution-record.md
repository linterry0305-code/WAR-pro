# GOV-010 - Post-ET-057 Requirements and Traceability Reconciliation (Execution Record)

| Field | Value |
|---|---|
| Status | **Complete — independent review pending** |
| Date | 2026-07-29 |
| Work order | `tasks/GOV-010-post-et-057-requirements-and-traceability-reconciliation-work-order.md` |
| Review | `tasks/IR-057-gov-010-post-et-057-requirements-and-traceability-reconciliation-review.md` — **session-level**, not organizationally independent (§12 D-2) |
| Discharges | IR-056 Observation **O-9** / follow-up **F-1**; IR-055 Observation **O-3** / follow-up **F-2**; IR-056 Release Blocker **RB-6** |
| Does **not** discharge | IR-056 **RB-1..RB-5**; DOC-004 clause (d) — frozen binary end-to-end on a real PyInstaller `--onedir` build |

## 1. Repository baseline (verified before any modification)

| Check | Observed | Expected |
|---|---|---|
| Repository root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` | matched |
| Branch | `main` | matched |
| HEAD | `738cf7669f04e796ff33e63db3b8675e72a4e4c0` | matched |
| Parent | `eece362289ecb9ffb32b63656d8a9d5abd160664` | matched |
| Subject | `docs(ir-056): close et-057 independent review` | matched |
| `git status --short` | `?? tasks/GOV-010-…-work-order.md`, `?? wheelhouse/` | matched |
| `v0.2.0^{}` / `origin/main` | both `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` | matched |
| ahead / behind | ahead 9, behind 0 | matched |

No deviation; no stop-and-report condition triggered.

## 2. Authorization

**The Work Order was authored with Status `Proposed — not authorized for execution` and was, by its own terms, not self-authorizing.** Its Status field states in terms: "This document confers no execution authority on itself. No reconciliation content has been applied by it, and none may be applied until a separate, explicit authorization instruction is issued."

**Execution authority for this record is the GOV-010 execution instruction issued on 2026-07-29**, which reviewed the Work Order against ten required controls and, on their all being present, authorized execution. That instruction is the authorization source. **The Work Order did not acquire authority retroactively, and nothing in this record may be read as claiming it was authorized at authoring.**

**The Work Order's Status row was deliberately left unchanged at `Proposed — not authorized for execution`.** See §12 D-1 for why, and for the disclosure that this departs from the ET-055/ET-056/ET-057 convention while following the GOV-009 one.

### Work Order control review (Phase B)

Each control was verified by reading the Work Order in full from disk, not from any summary.

| # | Required control | Result |
|---|---|---|
| 1 | Identifier is `GOV-010` | Pass — H1, metadata, and Identifier-check row; `GOV-001`..`GOV-009` all assigned elsewhere; no other `GOV-010` document exists |
| 2 | Status is `Proposed — not authorized for execution` | Pass |
| 3 | Scope limited to Catalog reconciliation, Matrix reconciliation, IR-056 observation disposition, this Execution Record, and IR-057 | Pass — §3.2, §5.1 |
| 4 | Prohibits normative requirement-text change, requirement-identifier addition/removal/renumbering, ADR, RCR, product code, tests, ET-057 history, IR-055, IR-056, `pyproject.toml`, GUI/Shell/entry point, packaging/binary, ET-058, push/tag/Release | Pass — §3.1, §4, §5.2, §18, §19, §20 |
| 5 | REQ-12213 may only remain `Partially implemented` | Pass — §2, §7 C5, §7 "Prohibited wording", §10 A4 |
| 6 | Frozen binary end-to-end must remain Pending | Pass — §7 C4, §8 M5/M8, §10 A5 |
| 7 | REQ-12214..REQ-12217 must remain Not implemented | Pass — §7 C6, §10 A6 |
| 8 | Release blocking must remain Yes | Pass — §2, §8 M8, §10 A6 |
| 9 | No back-writing or reshaping of ET-057 history | Pass — §4, §5.2, §9 O-1/O-2, §20 |
| 10 | Requires an independent review (IR-057) | Pass — §11 item 8, §17 |

No control was missing. Execution proceeded.

## 3. Work Order status transition

| Question | Answer |
|---|---|
| Status at authoring | `Proposed — not authorized for execution` |
| Status in the committed blob | **Unchanged** — `Proposed — not authorized for execution` |
| Was the Status row edited after authoring? | **No.** The committed Work Order blob is byte-identical to the authored document |
| Where is the executed state recorded? | Here, in this Execution Record, and in IR-057 |
| Is the transition auditable? | **Yes, and more strongly than ET-057's was.** Because no row was edited, there is no "only this row changed" claim that a later reviewer must take on trust — the artifact under review is exactly the artifact that was authorized |

This is the direct remedy for IR-056 Observation **O-1**, applied forward rather than backward: O-1's disposition forbids back-editing ET-057's Work Order, but nothing prevented GOV-010 from avoiding the same pattern in the first place. See §12 D-1.

## 4. Authoritative evidence

Read in full and cross-compared before any edit: `spec/04-requirements-catalog.md`; `spec/governance/traceability-matrix.md`; `adr/ADR-0012-windows-desktop-mvp-architecture.md` (D7, D9); the GOV-009 Work Order and Execution Record; IR-052; IR-053; IR-054; the ET-057 Work Order and Execution Record; IR-055; IR-056; `desktop_app/application/analysis_service.py`; `desktop_app/resource_locator.py`; `tests/test_desktop_app_analysis_service_resource_resolution.py`.

### Commit-object verification

| Object | `git cat-file -t` | Subject |
|---|---|---|
| `e524ece55fdec6102fda14524bfa0553d60d54cb` (ET-056) | `commit` | `feat(desktop): add resource locator` |
| `eece362289ecb9ffb32b63656d8a9d5abd160664` (ET-057) | `commit` | `feat(desktop): integrate resource locator with analysis service` |
| `738cf7669f04e796ff33e63db3b8675e72a4e4c0` (IR-056) | `commit` | `docs(ir-056): close et-057 independent review` |

All three resolve to commit objects. Every path cited in the reconciled text was confirmed present at HEAD by `git ls-files`: the three `desktop_app/` modules, the four Desktop test modules, and the ET-057 Work Order, ET-057 Execution Record, IR-055, and IR-056 documents.

### Product facts re-derived, not inherited

| Fact | Evidence |
|---|---|
| `AnalysisService` resolves its default config directory through the Resource Locator | `desktop_app/application/analysis_service.py:100-101` — `if config_dir is None: config_dir = ResourceLocator().config_dir()` |
| Resolution is per instance, never at module import | The only `ResourceLocator()` call is inside `__init__`; module level holds one string constant and one `TypeVar` |
| Explicit injection constructs no Locator | The `if config_dir is None:` guard short-circuits; `ResourceLocator` is named nowhere else in `__init__` |
| Fail-closed, no fallback | `__init__` contains no `try`/`except`; the resolution branch has no `else` |
| No `parents[N]` survives outside the Locator | `git grep -n "parents\[" -- desktop_app` → only `resource_locator.py:5` (docstring) and `:69` (`_SOURCE_BASE_PATH`) |
| No `.spec`, build, `dist/`, binary, GUI, Shell, or entry point exists | `git ls-files` matches none; `pyproject.toml` has no `[project.scripts]` and no `[build-system]` |

## 5. Catalog changes

One file: `spec/04-requirements-catalog.md` — **4 insertions, 3 deletions**.

| Work Order item | What was done |
|---|---|
| **C1** — re-anchor | Commit anchor moved from `e524ece55fdec6102fda14524bfa0553d60d54cb` to `eece362289ecb9ffb32b63656d8a9d5abd160664` (ET-057), with IR-055 named as session-level and IR-056 as organization-independent at `738cf7669f04e796ff33e63db3b8675e72a4e4c0` |
| **C2** — clause (c) | The falsified text *"production consumer integration — not completed: no runtime code constructs `AnalysisService` with a Resource-Locator-supplied config directory"* was replaced with **"production consumer integration — discharged (ET-057)"**, describing per-instance resolution through `ResourceLocator().config_dir()`, no import-time resolution, fail-closed with no source-tree or working-directory fallback, and explicit-injection priority (ADR-0012 D7) |
| **C3** — clause (b) | Extended from "component tests" to **"component and integration tests — verified"**, naming `tests/test_desktop_app_analysis_service_resource_resolution.py` (16 cases) and adding reviews IR-055 and IR-056 with their roles distinguished |
| **C4** — clause (d) | **Retained as not completed.** Extended only to state that the resolution seam is evidenced by controlled `sys.frozen` / `sys._MEIPASS` simulation, "which is **not** a binary end-to-end demonstration" |
| **C5** — REQ-12213 constraint | "until (c) and (d) are discharged" → **"until (d) is discharged"**. The prohibition itself is retained verbatim: REQ-12213 "must not be recorded as satisfied, verified, closed, or complete" |
| **C6** — not-implemented list | **Untouched.** REQ-12210's user-confirmation surface, REQ-12201, REQ-12205, REQ-12208, REQ-12212, REQ-12214..12217, REQ-12221, REQ-12222 remain **not implemented**, byte-identical to the prior text |
| **C7** — authorization sentence | `ET-054/ET-055/ET-056` → `ET-054/ET-055/ET-056/ET-057`. The sentence's prohibitions are otherwise byte-identical |
| **C8** — version | `1.11.0` → **`1.12.0`**, a minor increment following the catalog's own practice and the GOV-009 precedent. No number was skipped |
| **C9** — Last updated | `2026-07-24` → `2026-07-29`, the execution date. Incidentally discharges the second half of IR-054 O-5 |
| **C10** — revision history | Exactly **one row appended** after `1.11.0`: `1.12.0`, 2026-07-29, recording the post-ET-057 reconciliation, the discharge of the consumer-integration condition, that frozen binary end-to-end remains pending and is now the only outstanding core condition, that REQ-12213 remains partially implemented, that REQ-12214..12217 remain not implemented and v0.3.0 not release-ready, and that no requirement is added, withdrawn, renumbered, re-scoped, or reworded and no authorization granted. **No existing row was edited, reordered, or removed** — the pre-existing `1.9.0` mis-ordering (IR-054 O-6) is untouched |

The Normative Requirements table (line 42, the `REQ-12201..12222` row) was **not touched**. No requirement identifier was added, removed, or renumbered.

## 6. Matrix changes

One file: `spec/governance/traceability-matrix.md` — **2 insertions, 2 deletions** (the GOV-008 section prose line and the `REQ-12201..12222` row).

| Work Order item | What was done |
|---|---|
| **M1** — prose test-module count | "three modules and **three** test modules" → "three modules and **four** test modules", naming `tests/test_desktop_app_analysis_service_resource_resolution.py` and its purpose |
| **M2** — prose ET-057 attribution | ET-057 (`eece362289ecb9ffb32b63656d8a9d5abd160664`) added to the committed component work, with a sentence recording that the section was further reconciled by GOV-010 after IR-056 O-9 |
| **M3** — prose retained | "No GUI, Desktop Shell, `main.py`, PyInstaller `.spec` file, build, or binary exists, and no packaging tool has been installed" — **byte-identical**, independently re-confirmed true at HEAD |
| **M4** — Object(s) | ET-057 Work Order and Execution Record added; `analysis_service.py` annotated "(ET-054, integrated with the Resource Locator by ET-057)". The three implementation module paths are retained |
| **M5** — Implementation | Both falsified statements **deleted**. Replaced with consumer integration **complete** (ET-057, `eece362`), describing per-instance lazy resolution, fail-closed behaviour, explicit-injection priority, and the absence of any `parents[N]` computation in `desktop_app/` outside `resource_locator.py:69`. **Retained**: frozen runtime end-to-end **pending**, with the simulation explicitly labelled *not* a binary end-to-end demonstration; GUI/Shell/packaging/release not started |
| **M6** — Test | Four Desktop test modules with counts (11 / 16 / 17 / 42 passed + 1 skipped); full regression **335 passed, 1 skipped**, 2 pre-existing `jsonschema.RefResolver` deprecation warnings; `pip check` pass; `git diff --check` pass. The skip disclosure is retained and **strengthened** to "did **not** pass and is counted as skipped, never as passed", with IR-051's directory-junction verification named |
| **M7** — Review | IR-055 added as **session-level supporting review** and IR-056 as **organization-independent approval** (with commit `738cf76`), their roles explicitly distinguished. The ET-054 evidence-boundary sentence is retained **verbatim** |
| **M8** — Status | Restated per-dimension: Resource Locator component **implemented**; AnalysisService integration **implemented**; component and integration tests **verified**; frozen binary end-to-end **pending**; overall REQ-12213 **partially implemented** and not satisfied end to end; **release blocking: Yes**. See §12 D-3 for the range-row guard sentence added here |
| **M9** — no other edit | Honoured. No other row, section, heading, or metadata field was touched; the matrix's own `Version | 1.0.0` metadata and its Revision History are unchanged |

## 7. Requirement-state table

| Dimension | State after GOV-010 | Recorded where |
|---|---|---|
| Resource Locator component | **Implemented** | Catalog clause (a); Matrix Status |
| Component tests | **Verified** | Catalog clause (b); Matrix Test |
| AnalysisService integration | **Implemented** | Catalog clause (c); Matrix Implementation and Status |
| Integration tests | **Verified** | Catalog clause (b); Matrix Test |
| Frozen simulated resolution seam | **Verified** — and explicitly **not** a binary demonstration | Catalog clause (d); Matrix Implementation |
| Frozen binary end-to-end | **Pending** — the only outstanding core condition for REQ-12213 | Catalog clause (d) and the REQ-12213 sentence; Matrix Implementation and Status |
| **REQ-12213 overall** | **Partially implemented** | Both documents |
| REQ-12201, 12205, 12208, 12210 (confirmation surface), 12212, **12214..12217**, 12221, 12222 | **Not implemented** — unchanged | Catalog (untouched text); Matrix Status guard sentence |
| Release blocking | **Yes** | Matrix Status |
| v0.3.0 release readiness | **Not ready** | This record; Catalog revision row |

REQ-12213 is **not** recorded anywhere as satisfied, verified as a whole, complete, closed, fully implemented, or binary-verified.

## 8. Observation disposition (IR-056 O-1..O-10)

Each disposition matches Work Order §9. **No committed document was edited to effect any of them.**

| ID | Disposition executed |
|---|---|
| **O-1** | **Historical status semantics retained; ET-057 Work Order not back-edited.** IR-056 remains the permanent committed record of the finding. Applied *forward* instead: GOV-010's own Work Order Status row was left unedited, so this document's authorization chain carries no unverifiable "only this row changed" claim (§3, §12 D-1) |
| **O-2** | **Retained; not corrected; no correction note created.** The ET-057 Work Order's residual `Proposed` text at its §13 and Traceability line is committed and immutable. It errs toward under-claiming authority and misleads no reader of the Status row |
| **O-3** | **Deferred to packaging / runtime work.** `resource_locator.py:69`'s module-level `Path(__file__).resolve().parents[1]` is pre-existing, reads no process state, and cannot raise. It is naturally re-examined by the future packaging ET that first exercises a real frozen build (RB-1). No governance action; no code change here |
| **O-4** | **Out of GOV-010 scope; decided at Desktop Shell stage.** Whether `ResourceError` should be re-exported from `desktop_app/application/__init__.py` is properly settled when the Shell decides where it is caught and presented under ADR-0012 D9. Not a defect, not an ET-058 precondition, not worth an ET of its own. Package exports were **not** modified |
| **O-5** | **Test-quality backlog; no effect on ET-057 closure.** The import-inertness test's un-restored `sys.modules` deletion is a latent hygiene issue only; IR-056 verified empirically that no order dependence exists, and this execution reproduced that (86 passed, 1 skipped, with the module placed first). Tests were **not** modified |
| **O-6** | **Sealed by IR-056; history not back-written.** The "9 test functions" off-by-one in the ET-057 Execution Record and IR-055 stands; IR-056 records the true count (10) in a committed organization-independent document. The case count of 16 — the number carrying all regression arithmetic — is correct everywhere and was re-derived here |
| **O-7** | **Retained; not counted as passed.** The symlink skip is recorded in the Matrix Test cell as "did **not** pass and is counted as skipped, never as passed" (M6). Revisited at packaging/CI |
| **O-8** | **Sealed by IR-056; the ET-057 Execution Record was not edited.** Its drafting lesson was applied here instead: this record's §12 enumerates every deviation rather than declaring "None" while describing one elsewhere |
| **O-9** | **Corrected by GOV-010.** The four statements falsified by ET-057 are gone from both documents (§5, §6, §9). This discharges IR-056 **RB-6** |
| **O-10** | **Already discharged by IR-056; recorded only.** The Matrix Review cell now distinguishes IR-055 (session-level supporting review) from IR-056 (organization-independent approval), so the distinction is visible in the registry itself (M7) |

**No additional correction note was created.** No new substantive error was found in any committed document during this execution.

## 9. Validation results

Every command re-executed in this session after the edits.

| Check | Expected | **Observed** | Result |
|---|---|---|---|
| `git diff --check` | exit 0 | **exit 0** | Pass |
| `git diff --name-status` | two `spec/` files only | **`M spec/04-requirements-catalog.md`, `M spec/governance/traceability-matrix.md`** | Pass |
| `git diff --stat` | small, documentation-only | **2 files changed, 6 insertions(+), 5 deletions(-)** | Pass |
| `git grep -n "parents\[2\]" -- spec/04-requirements-catalog.md spec/governance/traceability-matrix.md` | no match | **no match** | Pass |
| `git grep -n "consumer integration pending" -- <both files>` | no match | **no match** | Pass |
| `git grep -n "no runtime code constructs AnalysisService" -- spec/04-requirements-catalog.md` | no match | **no match** | Pass |
| `git grep -n "three test modules" -- spec/governance/traceability-matrix.md` | no match | **no match** | Pass |
| `pytest -q -rs` (full) | 335 passed, 1 skipped, 2 warnings | **335 passed, 1 skipped, 2 warnings in 1.78s** | Pass — **delta 0** |
| Focused Desktop suites (11 + 16 + 17 + 42/1) | 86 passed, 1 skipped | **86 passed, 1 skipped** | Pass |
| Warnings | the same 2 pre-existing `jsonschema.RefResolver` deprecations | **2, both from `tests/test_knowledge_repository_runtime.py:7`** | Pass — no new warning |
| `python -m pip check` | clean | **`No broken requirements found.`** | Pass |

Test delta is **0**, as required: no product file and no test file was touched. Every count written into the Matrix Test cell was taken from this run, not copied from any prior record.

## 10. Files changed

| File | Action |
|---|---|
| `spec/04-requirements-catalog.md` | **Modified** — 4 insertions, 3 deletions |
| `spec/governance/traceability-matrix.md` | **Modified** — 2 insertions, 2 deletions |
| `tasks/GOV-010-…-work-order.md` | **Created** (previously untracked) — **Status row unedited** |
| `tasks/GOV-010-…-execution-record.md` | **Created** — this file |
| `tasks/IR-057-gov-010-…-review.md` | **Created** — session-level review |

`wheelhouse/` was not entered, read, hashed, staged, or committed.

## 11. Non-goals confirmed

Independently verified as untouched by `git diff --name-status` and `git diff --stat`:

| Non-goal | Confirmation |
|---|---|
| Product code (`desktop_app/**`) | Absent from the diff; byte-identical |
| Tests (`tests/**`) | Absent from the diff; byte-identical |
| ADRs (`adr/**`), RCRs | Absent |
| ET-057 Work Order, ET-057 Execution Record, IR-055, IR-056 | Absent — no committed ET/IR/GOV document was edited |
| GOV-008, GOV-009 documents; ET-054 evidence boundary; ET-055/ET-056 addenda | Absent |
| `pyproject.toml`; package `__init__.py` files | Absent |
| Every other `spec/**` file, including all EDS documents | Absent |
| GUI, Shell, `main.py`, `__main__.py`, entry point | None created; none exists |
| PyInstaller `.spec`, build, `dist/`, binary, checksum, smoke test, security review, SBOM, disclosure | None created; none exists |
| Requirement text, identifiers, numbering, scope | Unchanged — the Normative Requirements table was not touched |
| New ADR or RCR | None required, none created |
| `wheelhouse/` | Untouched, still `?? wheelhouse/` |
| ET-058 | Not authorized, not scoped, not prepared, not started; no `ET-058` file exists |
| Push, tag, GitHub Release | None performed |

## 12. Deviations

**Three, all disclosed here and each cross-referenced to where it occurs.** This record does not declare "None" while describing departures elsewhere — the drafting lesson IR-056 recorded as O-8.

| # | Deviation | Disclosure |
|---|---|---|
| **D-1** | **The Work Order's Status row was deliberately *not* updated to `Executed`.** This departs from the ET-055 / ET-056 / ET-057 convention of recording execution in the Work Order's own Status field, and follows the GOV-009 convention instead (its Work Order retains `Authorized — not executed` at HEAD). The reason is IR-056 **O-1**: editing a Work Order that has never existed as a committed object produces a provenance claim no later reviewer can verify. Leaving it unedited means the committed blob *is* the authored document. The cost is that a reader of the Work Order alone sees `Proposed — not authorized for execution` on a document that was executed; §2 and §3 of this record, and IR-057, carry the executed state. Recorded here rather than left to inference | §2, §3 |
| **D-2** | **IR-057 is produced in the same session, by the same agent, as this execution — and as the Work Order's own authoring.** Work Order §11 item 8 and §17 require "a reviewer **separate from the executing role**". That control is **not satisfied**, so Definition of Done item 8 remains **open** and GOV-010's status is `Complete — independent review pending`, never `Closed`. IR-057 states this limitation in its own text and claims no organizational independence. A separate-party review (**IR-058**) is required for organization-independent closure, exactly as IR-055 → IR-056 went for ET-057 | §14; IR-057 |
| **D-3** | **The Matrix Status cell carries a range-row guard sentence beyond Work Order §8 M8's literal text.** M8 required only that "consumer integration pending" become complete while the other elements are retained. The executing instruction's Phase E5 additionally required that a range row must not imply the rest of REQ-12201..12222 is implemented, so the Status cell now enumerates REQ-12210's confirmation surface, REQ-12201, REQ-12205, REQ-12208, REQ-12212, REQ-12214..12217, REQ-12221, and REQ-12222 as **not implemented**. This adds a restriction, promotes nothing, and duplicates a statement the Catalog already makes; it is nonetheless content beyond M8 and is recorded rather than absorbed | §6 M8 |

None of the three widened scope, weakened a control, touched a forbidden file, or promoted any requirement state.

## 13. Release blockers

GOV-010 discharges exactly one of IR-056's six, and no record produced here may imply otherwise.

| ID | State after GOV-010 |
|---|---|
| **RB-1** — frozen binary end-to-end unproven | **Standing.** No `.spec`, build, or binary exists |
| **RB-2** — no Desktop Shell, GUI, or entry point | **Standing** |
| **RB-3** — no PyInstaller `.spec`, build, `dist/`, or binary | **Standing** |
| **RB-4** — REQ-12214..REQ-12217 not started | **Standing** |
| **RB-5** — no push, tag, or Release authorization | **Standing.** `main` is ahead 10 / behind 0 after this commit; `origin/main` remains at `v0.2.0` (`e8e906e`) |
| **RB-6** — Catalog and Matrix stale | **Discharged** by §5 and §6 |

**v0.3.0 remains not release-ready.**

## 14. Final status

```
Complete — independent review pending
```

GOV-010 is **not Closed**. All authorized reconciliation work is executed, every acceptance criterion that this role can discharge is discharged, and the full suite is unchanged at 335 passed / 1 skipped / 2 warnings with a test delta of 0. Definition of Done item 8 — an independent review by a reviewer separate from the executing role — remains **open** (§12 D-2). Closure requires **IR-058**, an organization-independent review by a separate party.

**No push, no tag, no GitHub Release. No amend, squash, or rebase of any existing commit. ET-058 not authorized, not scoped, and not started.**

## Traceability

GOV-010 (this record); GOV-010 Work Order (**Proposed — not authorized for execution**, unedited); IR-057 (session-level review); IR-058 (required for organization-independent closure — **not authorized here**); IR-056 (organization-independent, O-1..O-10, RB-1..RB-6, commit `738cf7669f04e796ff33e63db3b8675e72a4e4c0`, **unmodified**); IR-055 (session-level supporting review, **unmodified**); ET-057 Work Order and Execution Record (commit `eece362289ecb9ffb32b63656d8a9d5abd160664`, **unmodified**); ADR-0012 **D7**/**D9** (Accepted, unmodified); RCR-007 (Approved, unmodified) REQ-12213, with REQ-12202/12203/12204/12219/12220 preserved as boundary constraints; DOC-004 **v1.11.0 → v1.12.0** clauses (b), (c), (d); `spec/governance/traceability-matrix.md` (GOV-001) `REQ-12201..12222` row and GOV-008 section prose; GOV-003 (requirement-change process; catalog/traceability update precedent, IR-041); GOV-004 (evidence-boundary method); GOV-008 (Complete, IR-048); GOV-009 (Complete/Closed, IR-052, IR-053, IR-054) — the direct method precedent, with IR-054's O-1, O-2, O-5 (first half), and O-6 carried forward unclosed; ET-054 (evidence boundary — no Independent Review exists); ET-055, ET-056 and their governance addenda; IR-049, IR-050, IR-051; EDS-ET-001, EDS-LC-001, EDS-TRACE-001, EDS-RUNTIME-001, EDS-IR-001.
