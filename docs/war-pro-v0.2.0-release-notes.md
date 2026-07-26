# WAR Pro v0.2.0 Release Notes

## Document Metadata

| Field | Value |
|---|---|
| Document ID | REL-NOTES-002 |
| Version | 0.2.0 |
| Status | **Draft** |
| Date | 2026-07-26 |
| Owner | Release Engineering Lead / Governance Maintainer |
| Work order | WO-RL-003 — v0.2.0 Release Notes Preparation |
| Scope | Documents the Knowledge Repository capability and its governance chain, closed under ET-047 through ET-052 and WO-RL-001/WO-RL-002. Documentation only; creates no Contract, Schema, ADR, Runtime, or release artifact. |

**This document is a Draft.** It describes work that is implemented and governance-reviewed but **not released**: no v0.2.0 Release Candidate commit, tag, or GitHub Release exists. See "Known Limitations" below.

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

The following are **not yet complete**, and are the reason this document's Status remains **Draft**:

- **Release Declaration**: exists (`docs/war-pro-v0.2.0-release-declaration.md`, WO-RL-004), but its own Status is likewise **Draft** — it has not been finalized or authorized for release.
- **RC Commit**: does not exist. `HEAD`, `main`, `origin/main`, and `v0.1.0^{}` all still resolve to the immutable `434cf37c06c7f8652a28f9cda9fa30b99646c365` baseline; every v0.2.0-related change remains an uncommitted working-tree diff.
- **Final Release Package**: not complete. `spec/governance/release-readiness-checklist.md` section G (Release Package) requires a release-candidate-specific record identifying version, target commit, and required artifacts; none of that exists yet.
- **Tag**: does not exist. `git tag -l` shows only `v0.1.0`.
- **GitHub Release**: does not exist.

Additionally, dependency-security/freshness evidence supporting this work is time-bound and expires **2026-07-31** (`tasks/ET-041-dependency-security-and-freshness-evidence-renewal-plan.md` cadence); it must be renewed before any actual release step occurs after that date.

**Status remains Draft until a Release Candidate commit, a finalized Release Declaration, a completed Release Package, a tag, and a Release Authorization decision all separately exist**, per `spec/governance/release-readiness-checklist.md`, the sole formal Release Gate for this and every WAR Pro version.

## Traceability

References ADR-0009, ADR-0010, ADR-0011; ET-047, ET-047-A, ET-047-B, ET-048, ET-048-R1, ET-049, ET-050 (Deferred), ET-051, ET-051-R1, ET-052; IR-042-B, IR-042-D, IR-043, IR-043-R1, IR-044, IR-045, IR-046, IR-046-R1, IR-047; `tasks/RR-001-v0.2.0-release-readiness-review.md`; `tasks/RC-001-v0.2.0-release-candidate-readiness.md`; `spec/governance/release-readiness-checklist.md`; `spec/governance/traceability-matrix.md`.

## Revision History

| Version | Date | Change |
|---|---|---|
| 0.2.0-draft | 2026-07-26 | Initial Draft v0.2.0 Release Notes under WO-RL-003. Not released. |
| 0.2.0-draft-r1 | 2026-07-26 | WO-RR-003 reconciliation: corrected the "Known Limitations" section, which had stated the Release Declaration did not exist. It was created by WO-RL-004 after this document was first written. Status remains Draft; no other content changed. |
