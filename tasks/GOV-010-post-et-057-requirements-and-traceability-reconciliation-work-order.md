# GOV-010 - Post-ET-057 Requirements and Traceability Reconciliation (Work Order)

| Field | Value |
|---|---|
| Status | **Proposed — not authorized for execution.** This document confers no execution authority on itself. No reconciliation content has been applied by it, and none may be applied until a separate, explicit authorization instruction is issued |
| Date | 2026-07-29 |
| Governing process | `spec/governance/requirement-change-process.md` (GOV-003); EDS-001 (`EDS-ET-001`, `EDS-TRACE-001`, `EDS-IR-001`, `EDS-RUNTIME-001`) |
| Raised by | IR-056 Observation **O-9** and follow-up **F-1**; IR-055 Observation **O-3** and follow-up **F-2**; ET-057 Work Order §13, which reserved "GOV-010 (or next available GOV) — Catalog/Matrix reconciliation" for exactly this work |
| Requirement authority | `tasks/RCR-007-windows-desktop-mvp-authorization.md` (Approved, unmodified) REQ-12201..12222, in particular REQ-12213 |
| Architecture authority | `adr/ADR-0012-windows-desktop-mvp-architecture.md` **D7** (Accepted, unmodified) |
| Baseline at authoring | Repository root `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`; branch `main`; HEAD `738cf7669f04e796ff33e63db3b8675e72a4e4c0`; Parent `eece362289ecb9ffb32b63656d8a9d5abd160664`; Subject `docs(ir-056): close et-057 independent review`; `git status --short` = `?? wheelhouse/` only; `v0.2.0^{}` = `origin/main` = `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`; ahead 9 / behind 0 |
| Identifier check | `GOV-010` **unclaimed**. `GOV-001`..`GOV-009` are all assigned (GOV-001 `spec/governance/traceability-matrix.md`; GOV-002 `spec/governance/versioning-policy.md`; GOV-003 `spec/governance/requirement-change-process.md`; GOV-004 `spec/governance/document-approval-workflow.md`; GOV-005 `spec/governance/review-levels.md`; GOV-006 `spec/governance/review-package-standard.md`; GOV-007 `spec/design/interface-versioning-policy.md`; GOV-008 and GOV-009 in `tasks/`). The only occurrence of `GOV-010` in the tree is the forward reservation in the ET-057 Work Order §13. Next available Independent Review identifier: **IR-057** (highest existing is IR-056; `IR-057` returns no hit anywhere) |

## EDS-ET-001 field conformance

| # | `EDS-ET-001` required field | Section |
|---|---|---|
| 1 | Background | §1 |
| 2 | Objective | §2 |
| 3 | Architecture Boundary | §3.1 |
| 4 | Required Work | §7, §8 |
| 5 | Deliverables | §5 |
| 6 | Definition of Done | §11 |
| 7 | Runtime Boundary | §14 |
| 8 | Backward Compatibility | §15 |
| 9 | Architecture Impact | §16 |
| 10 | Validation plan | §12 |
| 11 | Regression plan | §12.2 |

Additional sections required by the commissioning instruction: Scope (§3), Non-goals (§4), Inputs and dependencies (§6), Authorized files (§5.1), Forbidden files (§5.2), Observation disposition (§9), Acceptance criteria (§10), Commit boundary (§13), Independent review requirement (§17), Push/Tag/Release prohibition (§18), ET-058 prohibition (§19).

---

## 1. Background

ET-057 (`eece362289ecb9ffb32b63656d8a9d5abd160664`) integrated `ResourceLocator` into `AnalysisService`'s default config-directory resolution. IR-055 (session-level) and IR-056 (organization-independent, `738cf766…`) both approved it; ET-057 is **Closed**.

ET-057's own Work Order §4 and §6.2 forbade it from touching `spec/04-requirements-catalog.md` or `spec/governance/traceability-matrix.md`, and IR-056 was likewise forbidden. That prohibition was correct — it prevented an executing role from editing the registry that judges it — but its consequence is that **two authoritative governance records now assert facts that HEAD contradicts**:

| Record | Statement | State at HEAD |
|---|---|---|
| `spec/04-requirements-catalog.md:56` clause (c) | "production consumer integration — **not completed**: no runtime code constructs `AnalysisService` with a Resource-Locator-supplied config directory" | **False.** `desktop_app/application/analysis_service.py:100-101` does exactly that whenever the caller supplies no `config_dir` |
| `spec/governance/traceability-matrix.md:407` Implementation cell | "Production consumer integration **pending** — no runtime code constructs `AnalysisService` with a Resource-Locator-supplied config directory; `analysis_service.py` **still** derives its default config root from `Path(__file__).resolve().parents[2]`" | **False on both counts.** The consumer exists, and `git grep -n "parents\[2\]" -- desktop_app` returns no match |
| `spec/governance/traceability-matrix.md:403` section prose | "`desktop_app/` exists with three modules and **three test modules**" | **False.** Four test modules exist since ET-057 added `tests/test_desktop_app_analysis_service_resource_resolution.py` |

This is the same class of defect GOV-009 was raised to fix after ET-054/055/056, and it recurs for the same structural reason: implementation lands in one authorized commit, and the registry that describes it may only be corrected by a separately authorized governance item afterwards. GOV-009's remediation is the direct precedent, and IR-054 approved it.

Nothing here is a new decision. REQ-12213's *meaning* is unchanged; only the recorded *state* of its implementation has moved, and the record has not followed.

## 2. Objective

Bring `spec/04-requirements-catalog.md` and `spec/governance/traceability-matrix.md` into agreement with the Repository at HEAD after ET-057, so that **no governance document asserts a fact contradicted by HEAD**, while preserving every boundary that remains true:

- REQ-12213 stays **partially implemented**; frozen binary end-to-end stays **Pending**.
- REQ-12214..REQ-12217 stay **not implemented**.
- Release blocking stays **Yes**.

and additionally record the formal disposition of IR-056's ten observations, so that each is either closed, assigned, or explicitly retained rather than left to drift.

**This Work Order completes no requirement.** It changes no requirement text, grants no implementation authority, and authorizes nothing about packaging, release, ET-058, or the Desktop Shell.

## 3. Scope

### 3.1 Architecture Boundary (`EDS-ET-001` field 3)

Governance-document work only, confined to two `spec/` files plus new `tasks/` records. No Contract, Schema, Runtime engine, API surface, CLI, GUI, dependency, packaging artifact, product behaviour, or test is created, changed, or authorized. No executable code path is touched.

Out of bounds: `desktop_app/**`, `tests/**`, `evidence/`, `decision/`, `committee/`, `reports/`, `war_pro/`, `scripts/`, `config/`, `schemas/`, `templates/`, `examples/`, `pyproject.toml`, `wheelhouse/`, every ADR and RCR, every EDS document, and **every already-committed ET, IR, and GOV document without exception**.

### 3.2 In scope

1. `spec/04-requirements-catalog.md` — the `REQ-12201..12222` constraint bullet (line 56), the document version, the `Last updated` field, and one new revision-history row.
2. `spec/governance/traceability-matrix.md` — the `REQ-12201..12222` row (line 407) and the GOV-008 section prose immediately above it (line 403).
3. `tasks/GOV-010-…-execution-record.md` — created at execution time.
4. `tasks/IR-057-gov-010-…-review.md` — created by a separate reviewer.
5. This Work Order.

## 4. Non-goals

Explicitly **not** delivered, authorized, prepared, or implied:

- Any change to requirement text, numbering, scope, or meaning. No requirement is added, withdrawn, renumbered, re-scoped, or reworded.
- Any GUI, `tkinter`, Desktop Shell, `main.py`, `__main__.py`, entry point, console script, or composition root.
- Any PyInstaller `.spec`, build, `dist/`, `build/`, binary, checksum, smoke test, security review, SBOM, disclosure document, Release Note, or release gate discharge.
- Any change to `desktop_app/**`, `tests/**`, any V1 engine, `pyproject.toml`, or the ADR-0008 / RCR-001 eight-package closure.
- Any new ADR or RCR. **If execution finds that the correction cannot be expressed without changing a requirement's meaning or scope, execution SHALL stop and raise an RCR or ADR instead of proceeding** (§16).
- Any edit to the ET-057 Work Order, the ET-057 Execution Record, IR-055, IR-056, or any other committed ET/IR/GOV document. **Retrospective rewriting of committed history is prohibited** (§9, O-1/O-2).
- **Pre-existing hygiene defects are out of scope and must not be opportunistically fixed:** the mangled `??` character sequences in both files' headings (IR-054 O-5), the Catalog revision-history row-ordering defect where `1.9.0` sits between `1.6.0` and `1.7.0` (IR-054 O-6), and the Traceability Matrix's own metadata `Version | 1.0.0` contradicting its Revision History's latest row `2.8.0` with no row added by GOV-003, GOV-008, or GOV-009 (**found while authoring this Work Order; pre-existing; not caused by ET-057**). Each predates this work and belongs to a documentation-hygiene item of its own. Reordering committed revision-history rows would itself be history rewriting.
- Splitting the `REQ-12201..12222` matrix range row into per-ID rows (IR-054 O-1) or making the catalog bullet ID-exhaustive (IR-054 O-2). Both are genuine improvements and both would enlarge this task from a correction into a restructuring. See §9.
- Any `war_pro/` capability, network call, or Knowledge Repository integration.
- Any push, tag, GitHub Release, or `wheelhouse/` entry, read, hash, stage, or commit.
- **ET-058 and every later ET are not authorized, not scoped, and not prepared by this document.**

## 5. Deliverables

### 5.1 Authorized files

| File | Action |
|---|---|
| `spec/04-requirements-catalog.md` | **Modify** — §7 only |
| `spec/governance/traceability-matrix.md` | **Modify** — §8 only |
| `tasks/GOV-010-post-et-057-requirements-and-traceability-reconciliation-work-order.md` | This file |
| `tasks/GOV-010-post-et-057-requirements-and-traceability-reconciliation-execution-record.md` | **Create** at execution time |
| `tasks/IR-057-gov-010-post-et-057-requirements-and-traceability-reconciliation-review.md` | **Create** — Independent Review |

No other file may be created or modified.

### 5.2 Forbidden files (non-exhaustive, all enforced)

`desktop_app/**`; `tests/**`; `evidence/**`; `decision/**`; `committee/**`; `reports/**`; `war_pro/**`; `scripts/**`; `config/**`; `schemas/**`; `templates/**`; `examples/**`; `pyproject.toml`; `requirements-et026.txt`; `wheelhouse/**`; `adr/**`; every `spec/**` file other than the two named in §5.1 — including `spec/02-engineering-standards.md`, `spec/governance/requirement-change-process.md`, `spec/governance/versioning-policy.md`, `spec/governance/review-levels.md`, `spec/governance/review-package-standard.md`, and every `EDS` document; and **every pre-existing `tasks/**` document**, specifically `tasks/ET-057-*`, `tasks/IR-055-*`, `tasks/IR-056-*`, `tasks/GOV-008-*`, `tasks/GOV-009-*`, `tasks/ET-054-evidence-boundary.md`, `tasks/ET-055-*`, `tasks/ET-056-*`, and `tasks/RCR-007-*`.

## 6. Inputs and dependencies

| Input | Role | State |
|---|---|---|
| ET-057 commit `eece362289ecb9ffb32b63656d8a9d5abd160664` | The change whose state must be recorded | Committed; parent `6e8267ad…` |
| IR-056 commit `738cf7669f04e796ff33e63db3b8675e72a4e4c0` | Organization-independent approval and the source of O-1..O-10 | Committed; **read-only input, not modified** |
| IR-055 | Session-level supporting review | Committed; read-only, not modified |
| ADR-0012 D7 | Architecture authority | Accepted, unmodified; no amendment required |
| RCR-007 REQ-12213 | Requirement authority | Approved, unmodified; no amendment required |
| GOV-009 Work Order, Execution Record, IR-052/IR-053/IR-054 | Method precedent for a Catalog/Matrix reconciliation | GOV-009 **Complete / Closed** (IR-054 §21). No open GOV item covers this topic |
| GOV-003 | Requirement-change process | The governing process for a registry correction |
| `EDS-TRACE-001` | Requires the Traceability Matrix to be current before IR submission | The rule this work discharges for ET-057 |
| `desktop_app/application/analysis_service.py`, `desktop_app/resource_locator.py`, `tests/test_desktop_app_analysis_service_resource_resolution.py` | The evidence being recorded | **Read-only inputs; not modified** |

**No new ADR, RCR, or GOV decision is required.** Recording the true implementation status of an already-authorized requirement range is a registry correction, not a decision — the reasoning GOV-009 §9 established and IR-054 approved.

**Prerequisite check:** no open governance item takes priority. GOV-009 is closed. ET-053 remains an unfiled reservation for an unrelated DOC-004/GOV-001 lifecycle-status reconciliation and is not a prerequisite. RCR-004/005/006 and ADR-0009/0010/0011 concern the Knowledge Repository, out of v0.3.0 scope per ADR-0012 D1. IR-054's O-1..O-10 and IR-056's O-1..O-10 are all non-blocking; those this work disposes of are listed in §9.

## 7. Required Catalog changes

All changes are confined to `spec/04-requirements-catalog.md`.

| # | Location | Required change |
|---|---|---|
| C1 | Line 56, `REQ-12201..12222` bullet — commit anchor | Re-anchor from "As of commit `e524ece55fdec6102fda14524bfa0553d60d54cb`" to the ET-057 commit `eece362289ecb9ffb32b63656d8a9d5abd160664`. The old anchor is not false, but it is two commits stale and is what makes clause (c) read as current |
| C2 | Line 56, clause **(c)** | Replace "**production consumer integration — not completed**: no runtime code constructs `AnalysisService` with a Resource-Locator-supplied config directory" with a statement that consumer integration **is implemented**: `AnalysisService` resolves its default config directory through `ResourceLocator().config_dir()` per instance, never at import time, fail-closed, with explicit `config_dir` injection retaining priority (ET-057, ADR-0012 D7) |
| C3 | Line 56, clause **(b)** | Extend from component tests to include the ET-057 integration tests: `tests/test_desktop_app_analysis_service_resource_resolution.py` (16 cases), reviews **IR-055** (session-level) and **IR-056** (organization-independent) |
| C4 | Line 56, clause **(d)** | **Retain unchanged in substance.** Frozen runtime end-to-end remains **not completed**: no PyInstaller `.spec` file, build, or binary exists. It may be extended only to note that the resolution *seam* is verified by controlled `sys.frozen`/`sys._MEIPASS` simulation, which is **not** a binary end-to-end demonstration |
| C5 | Line 56, REQ-12213 constraint sentence | Update "must not be recorded as satisfied, verified, closed, or complete **until (c) and (d) are discharged**" to reference **(d) only**, since (c) is now discharged. The prohibition itself is **retained verbatim in force** — REQ-12213 remains **partially implemented** |
| C6 | Line 56, not-implemented list | **Retain unchanged.** REQ-12210's user-confirmation surface, REQ-12201, REQ-12205, REQ-12208, REQ-12212, REQ-12214..12217, REQ-12221, REQ-12222 all remain **not implemented** — independently confirmed at HEAD |
| C7 | Line 56, authorization sentence | Extend "beyond the separately authorized ET-054/ET-055/ET-056 work already committed" to include **ET-057**. The sentence's force — that this registration authorizes no GUI, `.spec`, binary build, Contract, Schema, Runtime, API, dependency, or release change — is retained verbatim |
| C8 | Line 8 | Document version `1.11.0` → **`1.12.0`** (minor increment, per the catalog's own revision practice and the GOV-009 precedent) |
| C9 | Line 12 | `Last updated` `2026-07-24` → the execution date. This is an unavoidable consequence of C8, and incidentally discharges the second half of IR-054 **O-5**. The first half of O-5 (the mangled `??` sequence at line 1) remains out of scope |
| C10 | Revision History, **appended after the last existing row** | One new row: `1.12.0`, execution date, describing this reconciliation against ET-057 `eece362…` and IR-056 `738cf766…`, and stating that no requirement is added, withdrawn, renumbered, re-scoped, or reworded and that no implementation, GUI, packaging, or release authorization is granted. **Appended only — no existing row may be edited, reordered, or removed** |

**Prohibited wording, enforced.** No text produced under C1–C10 may record REQ-12213 — or REQ-12201..12222, or v0.3.0 — as satisfied, verified, closed, complete, fully implemented, binary-verified, or release-ready.

## 8. Required Matrix changes

All changes are confined to `spec/governance/traceability-matrix.md`, and follow GOV-009's in-place method: the matrix records **current** state, and the row is corrected where it stands rather than duplicated into a contradictory second row.

| # | Location | Required change |
|---|---|---|
| M1 | Line 403, GOV-008 section prose | Correct "`desktop_app/` exists with three modules and **three test modules**" to **four** test modules, naming `tests/test_desktop_app_analysis_service_resource_resolution.py` |
| M2 | Line 403, GOV-008 section prose | Add ET-057 (`eece362289ecb9ffb32b63656d8a9d5abd160664`) to the list of separately authorized and committed component work, and note that this section's implementation status was further reconciled by GOV-010 after IR-056 |
| M3 | Line 403, GOV-008 section prose | **Retain unchanged:** "No GUI, Desktop Shell, `main.py`, PyInstaller `.spec` file, build, or binary exists, and no packaging tool has been installed" — independently confirmed still true at HEAD |
| M4 | Line 407, **Object(s)** cell | Add the ET-057 Work Order and Execution Record, and IR-056, alongside the existing entries. Retain the three implementation module paths |
| M5 | Line 407, **Implementation** cell | Delete both false statements — "no runtime code constructs `AnalysisService` with a Resource-Locator-supplied config directory" and "`analysis_service.py` still derives its default config root from `Path(__file__).resolve().parents[2]`". Replace with: production consumer integration **implemented** by ET-057; the default config directory resolves through `ResourceLocator().config_dir()` per instance, lazily, fail-closed, with explicit injection retaining priority; no `parents[N]` resource computation survives in `desktop_app/` outside `resource_locator.py:69`. **Retain**: frozen runtime end-to-end **pending** — no `.spec`, build, or binary; GUI, Desktop Shell, packaging, and release work not started |
| M6 | Line 407, **Test** cell | Update counts to the ET-057 state: four Desktop test modules — `test_desktop_app_analysis_service.py` (11), `test_desktop_app_analysis_service_resource_resolution.py` (16), `test_desktop_app_export_service.py` (17), `test_desktop_app_resource_locator.py` (42 passed, 1 skipped); full regression **335 passed, 1 skipped**, 2 pre-existing `jsonschema` deprecation warnings; `pip check` pass; `git diff --check` pass. **Retain the skip disclosure verbatim in force**: the symlink-escape case is **skipped, not passed**, with IR-051's directory-junction verification named as the equivalent containment evidence |
| M7 | Line 407, **Review** cell | Add **IR-055** (ET-057, session-level, not organizationally independent) and **IR-056** (ET-057 organization-independent closure — Approved with Observation, no defect, no condition). **Retain verbatim**: "ET-054 has no Independent Review — recorded as an evidence boundary, not inferred as approved" |
| M8 | Line 407, **Status** cell | Change "consumer integration pending" to consumer integration **complete**. **Retain unchanged**: frozen runtime end-to-end pending; **overall partially implemented**; REQ-12213 **not satisfied end to end**; **release blocking: Yes** |
| M9 | Whole file | Make **no other edit.** No other row, section, heading, or metadata field may be touched; in particular the matrix's own `Version | 1.0.0` metadata field and its Revision History are out of scope (§4) |

## 9. Observation disposition

Each IR-056 observation is assigned exactly one disposition. The Execution Record SHALL record the outcome of each. **No disposition permits editing a committed document.**

| ID | Subject | Disposition |
|---|---|---|
| **O-1** | ET-057 Work Order `Proposed → Executed` transition not recoverable from Repository history | **Retain as evidence; do not correct.** IR-056 is the permanent, committed record of the finding, which is exactly what it should be. The ET-057 Work Order **must not** be back-edited — doing so would be the retrospective rewriting the finding warns against. The forward process improvement (committing a Work Order in its own commit before execution) is a **separate future governance item**, out of scope here because it would amend process rules rather than correct a registry. The Execution Record SHALL state this disposition explicitly |
| **O-2** | ET-057 Work Order §13 and Traceability line still read `Proposed` while its Status row reads `Executed` | **Retain; do not correct.** Same reasoning as O-1: the document is committed and immutable. The inconsistency errs toward under-claiming authority and misleads no reader who consults the Status row. **No correction note is required** — a correction note that changes no fact adds a document without adding information. Recorded here as the disposition of record |
| **O-3** | `resource_locator.py:69` evaluates `Path(__file__).resolve().parents[1]` at module import | **Product backlog; defer to packaging.** Pre-existing, outside ET-057's scope, reads no process state, cannot raise. Naturally re-examined by the packaging ET that first exercises a real frozen build (RB-1). Not a governance item, not a defect, no action here |
| **O-4** | `ResourceError` can escape `AnalysisService.__init__` but is not re-exported by `desktop_app/application/__init__.py` | **Not a defect; not an ET-058 precondition; product backlog.** It is an unpromised convenience export, not a broken contract: the exception is reachable, documented in the `AnalysisService` class docstring, and importable from `desktop_app.resource_locator`. The right time to decide is when the Desktop Shell decides where `ResourceError` is caught and presented under ADR-0012 D9. **No separate ET is warranted for a re-export alone.** Package exports **must not** be modified by this Work Order |
| **O-5** | Import-inertness test deletes `desktop_app*` from `sys.modules` without restoring | **Test-quality backlog; not a test defect requiring immediate correction, and no effect on any ET-057 conclusion.** IR-056 verified empirically that no order dependence exists today (four Desktop suites re-run with this module first: 86 passed, 1 skipped). The fix — `monkeypatch.delitem` — is trivial and should ride along with whichever future authorized item next touches that file. **Tests must not be modified by this Work Order** |
| **O-6** | Execution Record and IR-055 state "9 test functions"; the file defines 10 | **Sealed by IR-056; no correction document.** The case count (16), which carries all regression arithmetic, is correct in every record. IR-056 records the true count in a committed, organization-independent document, which is the correction. Amending two committed records to change a count that changes no conclusion would cost more integrity than it buys |
| **O-7** | Symlink test skipped (environment cannot create symlinks) | **Retain; revisit at packaging/CI.** Pre-existing, environmental, counted as skipped and never as passed in every record — a discipline the Matrix Test cell must continue to state (M6). No action here |
| **O-8** | Execution Record §11's `Deviations: None` is not fully accurate | **Sealed by IR-056; no correction document, and the Execution Record must not be edited.** IR-056 §16 states the finding, names both items, and explains why it is a classification rather than a concealment failing. That is the durable record. The lesson — that a Deviations section should cross-reference disclosures made elsewhere in the same document — is a drafting convention for future Execution Records, not a defect to be retro-fixed |
| **O-9** | Catalog and Matrix contain statements factually false at HEAD | **This Work Order's entire purpose.** Discharged by §7 and §8. This is the only observation requiring immediate governance correction |
| **O-10** | IR-055 is not organization-independent | **Already discharged by IR-056; record only.** IR-055 said so itself; IR-056 supplied the independence. The Matrix Review cell must reflect both roles accurately (M7). No further action |

**Also disposed of, from IR-054 (carried forward, not closed):** O-1 (matrix range-row granularity) and O-2 (catalog enumeration not ID-exhaustive) are **acknowledged and deliberately deferred** — see §4. Both are structural improvements to how state is presented, not corrections of false statements, and folding them in would convert a bounded correction into a restructuring whose review surface is far larger. They remain open for a future governance item. IR-054's O-5 (second half) is incidentally discharged by C9; IR-054's O-5 (first half) and O-6 remain open documentation-hygiene items.

## 10. Acceptance criteria

Every criterion is verifiable in the Repository alone; **none requires building a binary or running any product code path.**

| # | Criterion | Verification |
|---|---|---|
| A1 | No governance document at HEAD states that no runtime code constructs `AnalysisService` with a Resource-Locator-supplied config directory | `git grep` over `spec/` for that phrasing returns no hit |
| A2 | No governance document at HEAD states that `analysis_service.py` derives its config root from `parents[2]` | `git grep -n "parents\[2\]" -- spec` returns no hit |
| A3 | No governance document at HEAD states `desktop_app/` has three test modules | Manual read of the corrected matrix prose; four are named |
| A4 | REQ-12213 is recorded as **partially implemented** and nowhere as satisfied, verified, closed, complete, fully implemented, binary-verified, or release-ready | Full-text review of both edited passages, plus a grep for completion language in the REQ-12213 and REQ-12201..12222 contexts |
| A5 | Frozen binary end-to-end is recorded as **Pending / not completed** in both documents, and the frozen *simulation* is nowhere described as a binary end-to-end demonstration | Manual read of Catalog clause (d) and the Matrix Implementation and Status cells |
| A6 | REQ-12214..REQ-12217 remain recorded as **not implemented**; release blocking remains **Yes** | Manual read of both documents |
| A7 | Every cited path exists at HEAD and every cited identifier and commit SHA resolves | Each path opened; `git cat-file -t` on `eece362289ecb9ffb32b63656d8a9d5abd160664` and `738cf7669f04e796ff33e63db3b8675e72a4e4c0`; each of ET-054..ET-057, IR-048..IR-057, GOV-008..GOV-010 confirmed present or correctly described as planned |
| A8 | Every test count recorded in the Matrix is independently re-executed, not copied from any record | `pytest` re-run; 11 / 16 / 17 / 42+1 focused and 335 passed, 1 skipped full |
| A9 | No requirement text is added, withdrawn, renumbered, re-scoped, or reworded | Diff review of the `REQ-12201..12222` bullet: only status, evidence, and anchor language changes |
| A10 | Changes confined to §5.1's five paths | `git diff --name-status`; `git diff --stat` empty for `desktop_app/`, `tests/`, `adr/`, `pyproject.toml`, every other `spec/` file, and every pre-existing `tasks/` file |
| A11 | No committed ET, IR, or GOV document is edited; no backdated or retrospective artifact is created | `git diff --name-status` plus confirmation that no `tasks/ET-057-*`, `tasks/IR-055-*`, or `tasks/IR-056-*` path appears |
| A12 | Each IR-056 observation O-1..O-10 has a recorded disposition in the Execution Record matching §9 | Item-by-item read |
| A13 | The Catalog revision history gains exactly one appended row; no existing row is edited, reordered, or removed | Diff review of the Revision History table |
| A14 | Out-of-scope hygiene defects (§4) are demonstrably untouched | Diff review confirms the `??` sequences, the `1.9.0` row position, and the Matrix metadata `Version` field are unchanged |
| A15 | Whitespace clean; dependency integrity unchanged | `git diff --check` exit 0; `python -m pip check` reports `No broken requirements found.` |

## 11. Definition of Done

1. §7's C1–C10 and §8's M1–M9 are implemented exactly, with no additional edit, reflow, or "while I was here" change.
2. A1–A15 all hold.
3. The full suite is **unchanged at 335 passed, 1 skipped, 2 pre-existing warnings**. A documentation-only change must not move either number; any movement is a stop-and-investigate condition, not a number to re-baseline.
4. `python -m pip check` clean; `git diff --check` exit 0.
5. `git diff --name-status` confined to §5.1's paths.
6. The Execution Record states plainly that REQ-12213 remains **partially implemented**, that frozen binary end-to-end is **not** discharged, and that v0.3.0 remains **not release-ready**.
7. The Execution Record records the disposition of every IR-056 observation per §9, and discloses any deviation from §7, §8, or §5.1 **at the point it occurs**, in a Deviations section that cross-references every such disclosure rather than declaring "None" while describing one elsewhere (the drafting lesson of IR-056 O-8).
8. IR-057 is produced by a reviewer **separate from the executing role** and records whether A1–A15 are discharged.
9. One commit. No push, no tag, no GitHub Release.

## 12. Validation plan

### 12.1 Validation (`EDS-ET-001` field 10)

| Check | Method |
|---|---|
| A1 / A2 / A3 — no false statement remains | `git grep` for each retired phrase over `spec/`; manual read of both edited passages in full |
| A4 / A5 / A6 — boundaries preserved | Manual read plus a completion-language grep in the REQ-12213 context |
| A7 — citations resolve | Every path opened at HEAD; `git cat-file -t` on both commit SHAs; identifier existence confirmed by `git grep`/`git ls-files` |
| A8 — counts re-derived | `.venv\Scripts\python.exe -m pytest` re-executed for each focused module and the full suite; counts taken from that output, never from a record |
| A9 / A13 / A14 — no requirement or history drift | Line-by-line diff review of the bullet, the revision-history table, and the untouched hygiene defects |
| A10 / A11 — scope confinement | `git diff --name-status`; `git diff --stat` over the forbidden paths |
| A12 — observation disposition | Item-by-item read of the Execution Record against §9 |
| A15 — whitespace and dependencies | `git diff --check`; `python -m pip check` |

### 12.2 Regression plan (`EDS-ET-001` field 11)

| Item | Value |
|---|---|
| Pre-GOV-010 baseline | **335 passed, 1 skipped**, 2 pre-existing `jsonschema.RefResolver` deprecation warnings (independently re-executed and reproduced by IR-056) |
| Expected post-GOV-010 | **Identical.** 335 passed, 1 skipped, the same 2 warnings |
| Any movement | A **stop-and-investigate** condition. A Markdown-only change that moves a test result means something outside the authorized scope was touched |
| `python -m pip check` | `No broken requirements found.` |

## 13. Commit boundary

One commit containing exactly the §5.1 paths. Suggested subject: `docs(gov-010): reconcile desktop traceability after et-057`.

**No push. No tag. No GitHub Release. No `wheelhouse/` entry, read, hash, stage, or commit. No amend, squash, or rebase of any existing commit.** `git add -A` and `git add .` are prohibited; each path is staged individually.

## 14. Runtime Boundary (`EDS-RUNTIME-001`)

| Capability | Status |
|---|---|
| AI / LLM | Not added |
| Decision / Recommendation / Scoring | Not added |
| Repository / Search | Not added |
| Scheduler / Background Job | Not added |
| Database / Cache | Not added |
| Network Call / Crawler / External API | Not added |
| GUI / Presentation | Not added |
| Packaging / Build tooling | Not added |

Execution touches Markdown documents only; no executable code path is created or altered. Verification: `git diff --name-status` confined to `spec/**.md` and `tasks/**.md`.

## 15. Backward Compatibility

No Contract, Schema, API, file format, CLI, or public Python surface changes. No consumer of the Repository can observe a behavioural difference. `AnalysisService`, `ExportService`, `ResourceLocator`, `AnalysisResult`, `AnalysisError`, `ResourceError`, and every package export are untouched. The dependency closure is untouched.

The only compatibility-relevant change is that two governance documents stop asserting a state contradicted by HEAD — a correction of the record, not of behaviour. `DOC-004` increments `1.11.0` → `1.12.0` per its own revision practice; no requirement is withdrawn, renumbered, or re-scoped.

## 16. Architecture Impact

**None.** No architecture decision is made, amended, or superseded. ADR-0012 remains Accepted and unmodified; RCR-007 remains Approved and unmodified. Recording the true implementation status of an already-authorized requirement range is a registry correction, not a decision — the reasoning GOV-009 §9 established and IR-054 approved.

**No new ADR or RCR is required.** If execution reveals that the correction cannot be expressed without changing a requirement's meaning or scope, or without altering `ResourceLocator`, product code, or a dependency, **execution SHALL stop** and raise an RCR or ADR instead of proceeding.

## 17. Independent review requirement

**IR-057** SHALL be produced by a reviewer separate from the executing role, and SHALL:

- verify A1–A15 directly against the Repository and commit objects, treating this Work Order and the Execution Record as objects under review rather than as sources of truth;
- re-execute the full suite rather than accept any reported count;
- confirm that no committed ET, IR, or GOV document was edited and that no backdated artifact was created;
- confirm that REQ-12213 is nowhere over-claimed and that frozen binary end-to-end remains recorded as Pending;
- state its own independence status plainly — session-level or organization-independent — and claim no more than is true, following the IR-055 → IR-056 precedent;
- record ET-058 as **Not authorized** and Push / Tag / Release as **Not ready**.

## 18. Push / Tag / Release prohibition

**No push. No tag. No GitHub Release.** `main` is ahead 9 / behind 0 of `origin/main`, which remains at `v0.2.0` (`e8e906ec94ffb15f0606f0400c67a2b3685e8c35`). No push authorization exists anywhere in the Repository, and this Work Order grants none. IR-056's RB-1..RB-6 all stand: frozen binary end-to-end unproven, no Desktop Shell or GUI or entry point, no `.spec` or binary, REQ-12214..REQ-12217 not started, no push authorization, and — until this work is executed and reviewed — the Catalog and Matrix are stale.

Discharging RB-6 does **not** discharge RB-1..RB-5, and no record produced by this work may imply otherwise.

## 19. ET-058 prohibition

**ET-058 is not authorized, not scoped, not prepared, and not started.** No `ET-058` file exists in the tree; every occurrence of the identifier is a prohibition. This Work Order creates no ET-058 Work Order and no preparation of one, and nothing in it may be read as authorizing, scoping, or implying any subsequent ET — including the packaging ET that RB-1 will eventually require.

## 20. Explicit prohibitions

No implementation code, test, ADR, RCR, EDS text, `pyproject.toml`, dependency, or committed ET/IR/GOV document may be modified. No backdated or retrospective artifact may be created. No `desktop_app/application/__init__.py` export change. No test-file change. No requirement text change. No `wheelhouse/` entry, read, hash, stage, or commit. No push, no tag, no GitHub Release. No ET-058 Work Order and no preparation of one. No record claiming REQ-12213, REQ-12201..12222, or v0.3.0 is complete, satisfied, verified, closed, or release-ready.

## Traceability

GOV-010 (this Work Order, **Proposed — not authorized for execution**); IR-056 (organization-independent, O-1..O-10 and F-1, commit `738cf7669f04e796ff33e63db3b8675e72a4e4c0`); IR-055 (session-level supporting review, O-3 and F-2); ET-057 Work Order and Execution Record (commit `eece362289ecb9ffb32b63656d8a9d5abd160664`, **unmodified**); ADR-0012 **D7**/**D9** (Accepted, unmodified); RCR-007 (Approved, unmodified) REQ-12213, with REQ-12202/12203/12204/12219/12220 preserved as boundary constraints; DOC-004 v1.11.0 → v1.12.0 clauses (b), (c), (d); `spec/governance/traceability-matrix.md` (GOV-001) `REQ-12201..12222` row and GOV-008 section prose; GOV-003 (requirement-change process, and the catalog/traceability update precedent reviewed by IR-041); GOV-004 (evidence-boundary method); GOV-008 (Complete, IR-048); GOV-009 (Complete/Closed, IR-052, IR-053, IR-054) — the direct method precedent, with IR-054's O-1, O-2, O-5, O-6 carried forward; ET-054 (evidence boundary — no Independent Review exists); ET-055 and ET-056 and their governance addenda; IR-049, IR-050, IR-051 (A-1 and F-1 discharged by ET-057); EDS-ET-001, EDS-LC-001, EDS-TRACE-001, EDS-RUNTIME-001, EDS-IR-001; IR-057 (planned independent review).
