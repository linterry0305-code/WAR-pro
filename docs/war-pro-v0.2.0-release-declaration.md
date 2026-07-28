# WAR Pro v0.2.0 Release Declaration

## 1. Document Metadata

| Field | Value |
|---|---|
| Document ID | REL-DECL-002 |
| Version | 0.2.0 |
| Status | **Final — Pending Publication** |
| Scope | Declares the current governance and evidence state of the v0.2.0 Knowledge Repository capability. Documentation only; creates no Contract, Schema, ADR, Runtime, Release Candidate, tag, or release artifact. |
| Date | 2026-07-26 (originally); status converged 2026-07-28 under WO-RL-008 |
| Work order | WO-RL-004 — v0.2.0 Release Declaration Preparation; status reconciled under WO-RL-008 — v0.2.0 Final Release Commit Preparation |
| Authority | Release Engineering Lead / Governance Maintainer |

## 2. Repository Identity (re-verified 2026-07-26, read-only)

| Item | Value |
|---|---|
| `HEAD` | `434cf37c06c7f8652a28f9cda9fa30b99646c365` |
| Branch | `main` |
| `origin/main` | `434cf37c06c7f8652a28f9cda9fa30b99646c365` |
| Tag | Only `v0.1.0`. **No `v0.2.0` tag exists.** |
| Version metadata | `pyproject.toml`: `version = "0.2.0"` (updated under WO-RL-001; confirmed still `0.2.0` at this record's preflight) |

### Working tree summary

`git status --short` reports 82 entries at this record's preflight (before this record's own file is added): the pre-existing 6 modified tracked files (`adr/ADR-INDEX.md`, `docs/war-pro-v1.0-release-declaration.md`, `pyproject.toml`, `spec/04-requirements-catalog.md`, `spec/governance/release-readiness-checklist.md`, `spec/governance/traceability-matrix.md`, `war_pro/knowledge/__init__.py`), plus the untracked Knowledge Repository ADRs/docs/schemas, the full ET-039 through ET-052 / IR-034 through IR-047 / RCR / GOV / RR-001 / RC-001 task-record set, the Runtime module and its test file, `docs/war-pro-v0.2.0-release-notes.md` (WO-RL-003), and the pre-existing local `wheelhouse/` directory (not inspected or touched here). No commit has been made against any of it; `HEAD` remains the immutable v0.1.0 baseline.

## 3. Release Scope

This declaration covers only what has actually been implemented, tested, and independently reviewed: a bounded, read-only, file-backed **Knowledge Repository** capability (`war_pro/knowledge/repository.py`, exposed as `KnowledgeRepository`) that resolves an existing, immutable Knowledge/Source Registry pair by exact identifier/topic/source/effective-period selector, validates it through the existing `KnowledgeValidationPipeline`, and returns one deterministic terminal receipt (hybrid success/failure, or a privacy-safe invalid-request receipt) for every outcome. It is governed by KREP Contract 1.2.0 and five schemas under `schemas/knowledge/`.

No feature outside that boundary is included. In particular, this declaration does **not** cover: market-data acquisition, AI analysis, scoring, recommendations, a scheduler, a database, an external API, or any integration into Research or Presentation — none of these exist in the Repository and none is claimed here.

## 4. Included Evidence

| Work item | Status | Evidence |
|---|---|---|
| ET-048 Runtime implementation | Closed | `tasks/ET-048-knowledge-repository-runtime-execution-record.md` |
| ET-048-R1 Runtime remediation | Complete; Approved | `tasks/ET-048-R1-runtime-remediation-record.md` |
| IR-043-R1 | **Approved** | `tasks/IR-043-R1-et-048-runtime-implementation-rereview.md` (supersedes `tasks/IR-043-et-048-runtime-implementation-review.md`, which was Not Approved) |
| ET-049 Integration scope reconciliation | Closed | `tasks/ET-049-knowledge-repository-integration-scope-reconciliation-execution-record.md` |
| IR-044 | **Approved** | `tasks/IR-044-et-049-integration-scope-reconciliation-review.md` |
| ET-051 Integration/Release evidence consolidation | Closed on corrected basis | `tasks/ET-051-integration-release-evidence-consolidation-execution-record.md` |
| ET-051-R1 Traceability correction | Complete | `tasks/ET-051-R1-traceability-correction-execution-record.md` |
| IR-046-R1 | **Approved** | `tasks/IR-046-R1-et-051-traceability-correction-rereview.md` (supersedes IR-046's approval of the since-corrected record) |
| ET-052 Release Readiness Recommendation | Complete; recommended **Not Ready** | `tasks/ET-052-v0.2.0-release-readiness-recommendation-execution-record.md` |
| IR-047 | **Approved** | `tasks/IR-047-et-052-v0.2.0-release-readiness-recommendation-review.md` |
| WO-RL-001 Version metadata preparation | Complete | `pyproject.toml` (`0.2.0`); confirmed at this record's §2 |
| WO-RL-002 Release Candidate readiness assessment | Complete; found RC Not Ready | `tasks/RC-001-v0.2.0-release-candidate-readiness.md` |
| WO-RL-003 Release Notes preparation | Complete; Draft | `docs/war-pro-v0.2.0-release-notes.md` |

Every item above is independently Approved or Closed with no open condition, per direct re-read at this record's preflight.

## 5. Release Gate Summary (`spec/governance/release-readiness-checklist.md` — verbatim sections only, no gate added)

| Checklist section | Status |
|---|---|
| A. Governance | **Completed** |
| B. Contract and Schema | **Completed** |
| C. Runtime | **Completed** |
| D. Testing | **Completed** (evidence on record from ET-052; not rerun by this Work Order) |
| E. Environment | **Completed**, with a time-bound caveat: dependency-security/freshness evidence expires 2026-07-31 |
| F. Repository | **Completed** (version metadata closed by WO-RL-001) |
| G. Release Package | **Pending** — no release candidate, and no release-candidate-specific readiness record, exists yet |
| H. Release Authorization | **Not yet applicable** — there is no release candidate to authorize |

This mirrors `tasks/RC-001-v0.2.0-release-candidate-readiness.md` §3, independently re-confirmed for this declaration.

## 6. Outstanding Items

The following do **not** exist and are **not** claimed as complete by this declaration:

- **Release Candidate Commit** — none exists. `HEAD`/`main`/`origin/main`/`v0.1.0^{}` remain the immutable `434cf37` baseline.
- **Final Release Readiness Package** — `spec/governance/release-readiness-checklist.md` section G requires a release-candidate-specific record linking version, target commit, and required artifacts; this cannot exist before a Release Candidate Commit exists.
- **Release Authorization** — not yet applicable; section H requires an identified release commit and an approver's recorded **Approved for Release**, neither of which exists.
- **Tag** — none exists beyond `v0.1.0`.
- **GitHub Release** — none exists.

## 7. Declaration

**This declaration is a draft only.**

WAR Pro v0.2.0 is **not** formally released. The Knowledge Repository capability is implemented, tested, and independently governance-reviewed with no open condition (§4), and checklist sections A through F are Completed (§5). However, per `spec/governance/release-readiness-checklist.md` — the sole formal Release Gate for this and every WAR Pro version — sections G and H remain unmet, and `tasks/RC-001-v0.2.0-release-candidate-readiness.md` and `tasks/ET-052-v0.2.0-release-readiness-recommendation-execution-record.md` both independently confirm the Gate Decision is **Not Ready**. This declaration does not, and cannot, change that Gate Decision. It is not currently sufficient to formally release v0.2.0; a Release Candidate Commit, Release Package record, and explicit Release Authorization must separately exist first.

## 8. Traceability

| Declaration section | Repository Evidence |
|---|---|
| §3 Release Scope | `war_pro/knowledge/repository.py`; `docs/knowledge-repository-contract.md`; ADR-0009, ADR-0010, ADR-0011 (Accepted) |
| §4 Included Evidence — Runtime | ET-048, ET-048-R1, IR-043-R1 |
| §4 Included Evidence — Governance | ET-049, IR-044; ET-051, ET-051-R1, IR-046-R1 |
| §4 Included Evidence — Release Readiness | ET-052, IR-047; `tasks/RR-001-v0.2.0-release-readiness-review.md` |
| §4 Included Evidence — Release Preparation | WO-RL-001; WO-RL-002 (`tasks/RC-001-...md`); WO-RL-003 (`docs/war-pro-v0.2.0-release-notes.md`) |
| §5 Release Gate Summary | `spec/governance/release-readiness-checklist.md`; `spec/governance/traceability-matrix.md` (GOV-001) |
| §6 Outstanding Items | `tasks/RC-001-v0.2.0-release-candidate-readiness.md` §4-§5; `tasks/ET-052-...execution-record.md` §4, §7 |

## 9. Reconciliation note (WO-RL-008, 2026-07-28)

This section is additive only. **§1-§8 above are retained as this document's original 2026-07-26 declaration and are not rewritten or backdated.** At that time, no Release Candidate commit existed, so §5 recorded Section G/H as Pending/Not yet applicable. Since then, in sequence:

- **RC Commit** `3e53142b23b1241bb501d7686c3ab7fde38c34b8` was created and independently validated by **IR-RL-002 — v0.2.0 Release Candidate Baseline Validation** (Approved, bound to that SHA).
- **`tasks/RP-001-v0.2.0-candidate-bound-release-package.md`** bound a Release Package to that SHA; **IR-RL-003** found it Valid, Checklist G **Pass**.
- **`tasks/RA-001-v0.2.0-release-authorization-assessment.md`** recorded Checklist H's designated-approver decision, `Approved for Release`, bound to that same SHA.
- **IR-RL-004** (independent review, provided and confirmed by the user in this session; not filed as a standalone Repository document) subsequently determined that direct publication (tagging) of that RC SHA is **Not Approved**, and required Release Authorization to be re-bound to a new Final Release Commit.
- A **Final Release Commit** was prepared under Work Order **WO-RL-008**, carrying this Release Declaration, the Release Notes, RP-001, RA-001, RR-001, and RC-001 forward as its content, with parent `3e53142b23b1241bb501d7686c3ab7fde38c34b8`.

Reflecting this, this document's Status (§1) is converged to **`Final — Pending Publication`**: its content (§3-§4) is finalized and evidence-complete, but publication has not occurred. Specifically, as of 2026-07-28:

- The Final Release Commit's own SHA is established only once that commit exists — resolve via `git rev-parse HEAD`; it is not predicted here.
- The Final Release Commit has **not** yet undergone independent validation.
- Release Authorization has **not** yet been re-bound to the Final Release Commit's SHA. Its authorization status is **`Pending Final Validation and Re-authorization`** (`tasks/RA-001-...md` §8.9; `tasks/FR-001-v0.2.0-final-release-commit-record.md`).
- **No `v0.2.0` tag exists.** No push to `origin/main` has occurred. **No GitHub Release exists.**

**This document does not declare v0.2.0 published, released, tagged, or pushed.** Those remain separate, explicitly-authorized future actions, gated by the Final Release Commit's independent validation and Release Authorization re-binding.

## Revision History

| Version | Date | Change |
|---|---|---|
| 0.2.0-draft | 2026-07-26 | Initial Draft v0.2.0 Release Declaration under WO-RL-004. Not released. |
| 0.2.0-final-pending-publication | 2026-07-28 | WO-RL-008 status convergence: Status changed from `Draft` to `Final — Pending Publication`; added §9 reconciliation note documenting the RC Commit, IR-RL-002/003/004, RP-001, RA-001, and the Final Release Commit prepared under WO-RL-008. Does **not** claim Published/Released, tag existence, push, or GitHub Release; does not alter §1-§8. |
