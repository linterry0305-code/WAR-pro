# WAR Pro v0.2.0 Release Declaration

## 1. Document Metadata

| Field | Value |
|---|---|
| Document ID | REL-DECL-002 |
| Version | 0.2.0 |
| Status | **Draft** |
| Scope | Declares the current governance and evidence state of the v0.2.0 Knowledge Repository capability. Documentation only; creates no Contract, Schema, ADR, Runtime, Release Candidate, tag, or release artifact. |
| Date | 2026-07-26 |
| Work order | WO-RL-004 — v0.2.0 Release Declaration Preparation |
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

## Revision History

| Version | Date | Change |
|---|---|---|
| 0.2.0-draft | 2026-07-26 | Initial Draft v0.2.0 Release Declaration under WO-RL-004. Not released. |
