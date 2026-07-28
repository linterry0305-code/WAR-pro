# WAR Pro v0.2.0 Release Notes

## Document Metadata

| Field | Value |
|---|---|
| Document ID | REL-NOTES-002 |
| Version | 0.2.0 |
| Status | **Final — Pending Publication** |
| Date | 2026-07-26 (originally); status converged 2026-07-28 under WO-RL-008 |
| Owner | Release Engineering Lead / Governance Maintainer |
| Work order | WO-RL-003 — v0.2.0 Release Notes Preparation; status reconciled under WO-RL-008 — v0.2.0 Final Release Commit Preparation |
| Scope | Documents the Knowledge Repository capability and its governance chain, closed under ET-047 through ET-052 and WO-RL-001/WO-RL-002. Documentation only; creates no Contract, Schema, ADR, Runtime, or release artifact. |

**This document's content is finalized; publication is pending.** Target release: **v0.2.0**. Validated Release Candidate SHA: `3e53142b23b1241bb501d7686c3ab7fde38c34b8` (IR-RL-002 Approved; RA-001 Checklist H Approved for Release, bound to that SHA). A Final Release Commit was prepared under WO-RL-008 to carry this content forward; its SHA is established only once that commit exists (resolve via `git rev-parse HEAD` — not predicted or filled in here). Publication has **not** occurred: no tag exists, no push to `origin/main` has occurred, and no GitHub Release exists. Final authorization for the Final Release Commit still needs to be re-bound (`tasks/RA-001-v0.2.0-release-authorization-assessment.md` §8.9; `tasks/FR-001-v0.2.0-final-release-commit-record.md`). See "Known Limitations" below.

## Release Summary

v0.2.0 adds a bounded, read-only, file-backed **Knowledge Repository** to WAR Pro: a deterministic lookup boundary that resolves an existing, immutable Knowledge/Source Registry pair by identifier, topic, source, and effective period, validates it through the existing validation pipeline, and returns one terminal receipt for every outcome. It does not add market-data acquisition, AI analysis, scoring, recommendations, scheduling, a database, or an external API, and it does not change the frozen v1.0 product path.

## Major Changes

- **Knowledge Repository Runtime.** A package-fixed manifest, closed-path artifact loading, exact conjunctive selector resolution, inclusive effective-period checking, and published/approved lifecycle eligibility, implemented in `war_pro/knowledge/repository.py` and exposed as `KnowledgeRepository`. (`tasks/ET-048-knowledge-repository-runtime-execution-record.md`; `tasks/IR-043-R1-et-048-runtime-implementation-rereview.md`)
- **Runtime Remediation.** A follow-up correction to the initial Runtime implementation: hybrid and invalid-request receipt IDs were fixed to conform to their schemas, and focused-test coverage was expanded from 4 to 11 tests with schema-conformance assertions on every terminal response and receipt. (`tasks/ET-048-R1-runtime-remediation-record.md`; `tasks/IR-043-R1-...md`)
- **Governance Improvements.** The requirement-traceability record (GOV-001) was found to have briefly and incorrectly linked a deferred, never-registered capability to the Knowledge Repository's requirement range; this was identified, fully reverted, and independently re-reviewed. (`tasks/ET-051-R1-traceability-correction-execution-record.md`; `tasks/IR-046-R1-et-051-traceability-correction-rereview.md`)
- **Release Readiness Improvements.** The release-readiness record was reconciled to reflect the closed governance chain, a formal checklist-based readiness recommendation was completed, and project version metadata was updated in preparation for a future Release Candidate. (`tasks/RR-001-v0.2.0-release-readiness-review.md`; `tasks/ET-052-v0.2.0-release-readiness-recommendation-execution-record.md`; WO-RL-001)

No feature beyond the items above is included. No functionality that remains unimplemented, unreviewed, or Deferred (see ET-050 under Governance Highlights) is described as delivered.

## Governance Highlights

- **ET-049 — Integration scope reconciliation.** Found that the Knowledge Repository's planned "Integration" work (validator reuse and receipt production) was already fully delivered by ET-048; no additional Runtime, Contract, or Schema change was required. Closed; reviewed and Approved by IR-044. This confirmed the Runtime implementation needed no further integration work before release preparation could proceed. (`tasks/ET-049-knowledge-repository-integration-scope-reconciliation-execution-record.md`; `tasks/IR-044-et-049-integration-scope-reconciliation-review.md`)
- **ET-051 — Integration/Release evidence consolidation.** Re-verified the full ET-047 through ET-050 governance chain, re-ran focused tests, full regression, schema validation, `pip check`, and `git diff --check`, and consolidated them into a single evidence package. Closed on its corrected basis after ET-051-R1 reverted an introduced traceability defect. Reviewed and Approved by IR-046, then IR-046-R1. This established the evidence base that the release-readiness recommendation (ET-052) relied on. (`tasks/ET-051-integration-release-evidence-consolidation-execution-record.md`; `tasks/ET-051-R1-traceability-correction-execution-record.md`)
- **ET-052 — v0.2.0 Release Readiness Recommendation.** Applied `spec/governance/release-readiness-checklist.md` section by section against the Repository's actual state and recommended **Not Ready**, because no release candidate, version metadata, release notes, or release declaration existed at that time. Reviewed and Approved by IR-047. This is the formal gate decision this Release Notes document itself operates under. (`tasks/ET-052-v0.2.0-release-readiness-recommendation-execution-record.md`; `tasks/IR-047-et-052-v0.2.0-release-readiness-recommendation-review.md`)
- **WO-RL-001 — Version metadata preparation.** Updated `pyproject.toml` from `0.1.0` to `0.2.0`, confirmed as the Repository's sole version source, with `pip check` and `git diff --check` passing. This closed one of the two gaps (Repository section F) that ET-052 had found incomplete.
- **WO-RL-002 — Release Candidate readiness assessment.** Produced `tasks/RC-001-v0.2.0-release-candidate-readiness.md`, confirming checklist sections A through F are now Completed and sections G (Release Package) and H (Release Authorization) remain unmet, and that no Release Candidate can yet be created. This Release Notes document is one of the items RC-001 identified as still needed.

## Compatibility

- **Breaking changes: none.** No existing v1.0 contract, API, or runtime behavior was changed. `war_pro/data/`, `war_pro/evidence/`, and `war_pro/presentation/` were not touched by any v0.2.0 work (confirmed by repeated `git status` review across ET-051, ET-051-R1, and ET-052).
- **Contract: additive only.** The Knowledge Repository introduces a new KREP Contract (version 1.2.0) and its own request/response/receipt/manifest schemas. It reuses the existing Knowledge Record, Source Registry, and Validation Report contracts unchanged and does not modify any existing contract's structure or semantics.
- **Schema: additive only.** Five new schemas were added under `schemas/knowledge/knowledge_repository_*.schema.json` (manifest 1.1, request 1.0, receipt 1.0, invalid_request_receipt 1.0, response 1.1). No existing schema file was modified. All five independently pass JSON Schema Draft 2020-12 meta-schema validation and local cross-schema `$ref` resolution (`tasks/ET-052-...execution-record.md` §2).
- **Runtime compatibility.** The Knowledge Repository is a new, internal, package-fixed module (`war_pro/knowledge/repository.py`) with no network access, no caller-selected paths, and no dependency change: the same eight exact runtime pins remain unchanged (`pip check` passes with no broken requirements). It has no consumer outside its own test suite; it is not wired into Research, Presentation, or any existing v1.0 path.

## Known Limitations

As of this document's WO-RL-008 status convergence (2026-07-28), the following remain **not yet complete**, and are the reason this document's Status is **Final — Pending Publication** rather than a claim of release:

- **Release Declaration**: content finalized under the same WO-RL-008 convergence (`docs/war-pro-v0.2.0-release-declaration.md`); its Status is likewise **Final — Pending Publication**, not authorized for release.
- **Final Release Commit**: a Final Release Commit was prepared under WO-RL-008 with parent `3e53142b23b1241bb501d7686c3ab7fde38c34b8`. Its own SHA is not predicted here; resolve via `git rev-parse HEAD` after that commit exists.
- **Final Release Commit independent validation**: not yet performed. The validated RC SHA (`3e53142b23b1241bb501d7686c3ab7fde38c34b8`) was independently validated (IR-RL-002); the Final Release Commit itself has not yet undergone its own independent validation.
- **Release Authorization re-binding**: not yet performed. `tasks/RA-001-v0.2.0-release-authorization-assessment.md` recorded `Approved for Release` bound only to the RC SHA; per that record's own rule (§8.9), this Authorization is void with respect to any new `HEAD`. The Final Release Commit's authorization status is `Pending Final Validation and Re-authorization` (`tasks/FR-001-v0.2.0-final-release-commit-record.md`).
- **Tag**: does not exist. `git tag -l` shows only `v0.1.0`. No `v0.2.0` tag has been created.
- **Push**: `origin/main` has not been updated.
- **GitHub Release**: does not exist.

Additionally, dependency-security/freshness evidence supporting this work is time-bound and expires **2026-07-31** (`tasks/ET-041-dependency-security-and-freshness-evidence-renewal-plan.md` cadence); as of 2026-07-28 it remains valid, with 3 days remaining. It must be renewed before any actual release step occurs after 2026-07-31.

**This document's Status will not read `Released` or `Published` until the Final Release Commit has been independently validated, Release Authorization has been explicitly re-bound to that commit's exact SHA, a `v0.2.0` tag has been created pointing at it, it has been pushed, and a GitHub Release has been created** — per `spec/governance/release-readiness-checklist.md`, the sole formal Release Gate for this and every WAR Pro version.

## Traceability

References ADR-0009, ADR-0010, ADR-0011; ET-047, ET-047-A, ET-047-B, ET-048, ET-048-R1, ET-049, ET-050 (Deferred), ET-051, ET-051-R1, ET-052; IR-042-B, IR-042-D, IR-043, IR-043-R1, IR-044, IR-045, IR-046, IR-046-R1, IR-047; `tasks/RR-001-v0.2.0-release-readiness-review.md`; `tasks/RC-001-v0.2.0-release-candidate-readiness.md`; `spec/governance/release-readiness-checklist.md`; `spec/governance/traceability-matrix.md`.

## Revision History

| Version | Date | Change |
|---|---|---|
| 0.2.0-draft | 2026-07-26 | Initial Draft v0.2.0 Release Notes under WO-RL-003. Not released. |
| 0.2.0-draft-r1 | 2026-07-26 | WO-RR-003 reconciliation: corrected the "Known Limitations" section, which had stated the Release Declaration did not exist. It was created by WO-RL-004 after this document was first written. Status remains Draft; no other content changed. |
| 0.2.0-final-pending-publication | 2026-07-28 | WO-RL-008 status convergence: Status changed from `Draft` to `Final — Pending Publication` to reflect that release content is finalized and a Final Release Commit has been prepared. "Known Limitations" rewritten to reflect the Final Release Commit, pending independent validation, and pending Release Authorization re-binding. Does **not** claim Published/Released, tag existence, push, or GitHub Release. No release content beyond this status/limitations text was changed. |
