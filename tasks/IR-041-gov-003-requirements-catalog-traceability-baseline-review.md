# IR-041 - GOV-003 Requirements Catalog / Traceability Baseline Review

## Document metadata

| Field | Value |
|---|---|
| Status | Approved with follow-up gate |
| Review type | Independent Requirements, Governance, and Architecture Review |
| Date | 2026-07-24 |
| Reviewed work | GOV-003 - Requirements Catalog / Traceability Baseline Update |
| Baseline verified | `HEAD`, `main`, `origin/main`, and `v0.1.0^{}` -> `434cf37c06c7f8652a28f9cda9fa30b99646c365` |
| Branch / upstream | `main` / `origin/main` |
| Decision scope | Catalog and traceability baseline only; no product, Contract, Schema, Runtime, API, or implementation authorization |

## Evidence reviewed

- `spec/04-requirements-catalog.md` (DOC-004 v1.9.0)
- `spec/governance/traceability-matrix.md` (GOV-001)
- `tasks/GOV-003-requirements-catalog-traceability-baseline-update.md`
- `tasks/RCR-004-knowledge-repository-requirement-baseline-authorization.md`
- `tasks/RCR-004-ADR-0009-decision-package.md`
- `adr/ADR-0009-propose-bounded-file-backed-knowledge-repository.md`
- `adr/ADR-INDEX.md`
- `tasks/IR-039-et-046-knowledge-repository-discovery-and-requirement-adr-authorization-review.md`
- GOV-003 Requirement Change Process

## Findings

1. **Catalog and traceability are consistent.** DOC-004 contains exactly one `REQ-12101..12109` range row and GOV-001 contains exactly one corresponding grouped row. Both identify RCR-004, KREP-V02-DECISION-001, ADR-0009 as Proposed, the no-implementation boundary, and the ET-047 / ET-048 gate.
2. **The registered baseline is traceable.** The catalog wording captures the approved bounded repository scope, including fixed-manifest membership, exact deterministic selection, lifecycle/effective-period eligibility, validation reuse, hybrid receipt ownership, no-network operation, fail-closed outcomes, compatibility preservation, and release evidence.
3. **GOV-003 remained governance-only.** The current tracked diff is limited to `adr/ADR-INDEX.md`, the v1.0 release declaration, DOC-004, and GOV-001. GOV-003 did not modify Contract, Schema, Runtime, API, code, tests, or dependencies. Regression was not rerun because the reviewed change is Markdown-only and contains no executable artifact.
4. **ADR-0009 remains Proposed.** Its own metadata and ADR index both retain Proposed status. GOV-003 does not accept the ADR or authorize ET-047 / ET-048.
5. **The authorization gate is explicit.** GOV-001 and GOV-003 state that ET-047 needs a separate Work Order after IR-041 and that ET-048 remains blocked.
6. **Pre-authorization records retain time-bound wording.** ADR-0009 and the RCR-004 decision package say that REQ-12101..12109 are not yet registered. That was correct when those proposed records were created, but is now superseded by DOC-004 v1.9.0 and GOV-001. The records must not be rewritten as historical evidence; the future ADR status-update record must explicitly reconcile the current state before ADR-0009 can become Accepted.

## Known Governance Boundary

No standalone Repository file for **IR-040** was found. GOV-003 records IR-040 by identifier and relies on the previously supplied explicit approval as its authorization source. This review preserves that fact as an evidence boundary: it does not fabricate, backdate, or reconstruct an IR-040 review artifact.

The boundary does not invalidate the observable DOC-004 / GOV-001 registration or their mutual consistency. It does mean that a future ADR acceptance record must cite the available approval source transparently and must not claim a Repository-resident IR-040 file exists.

## Decision

**Approved with follow-up gate.** GOV-003 correctly establishes the REQ-12101..12109 requirements and traceability baseline, within its documentation-only scope.

This approval does not:

- change ADR-0009 from Proposed to Accepted;
- authorize ET-047 or ET-048;
- create a Contract, Schema, Runtime, API, code, test, dependency, or release change; or
- resolve the separate ET-053 lifecycle-status reconciliation scope.

## ADR-0009 readiness

ADR-0009 is **ready for a separate, explicit acceptance decision**, provided that decision:

1. records Product Owner and Architecture approval using the actual available approval source;
2. updates the live ADR / ADR index wording to distinguish the historical candidate state from the now-registered DOC-004 v1.9.0 baseline; and
3. retains the Known Governance Boundary above without inventing IR-040 evidence.

The acceptance decision must remain documentation-only. ET-047 may be considered only after ADR-0009 is actually Accepted and a separate Work Order authorizes the Contract / Schema scope. ET-048 remains blocked.

## Verification

| Check | Result |
|---|---|
| `HEAD`, `main`, `origin/main`, `v0.1.0^{}` alignment | Pass - all resolve to `434cf37c06c7f8652a28f9cda9fa30b99646c365`. |
| `git diff --check` | Pass. |
| Reviewed Markdown trailing whitespace | Pass. |
| Cross-reference existence | Pass for the named RCR-004, decision package, ADR-0009, DOC-004, GOV-001, GOV-003, and IR-039 artifacts. |
| Requirement uniqueness | Pass - one `REQ-12101..12109` grouped row in DOC-004 and one in GOV-001. |
| Traceability completeness | Pass within the Known Governance Boundary. |
| ADR-0009 lifecycle state | Pass - remains Proposed. |
| Regression | Not run - review is Markdown-only with no executable change. |

## Follow-up

Create a separate **ADR-0009 Acceptance and Current-State Reconciliation** decision record. It must preserve historical proposal records, disclose the missing standalone IR-040 artifact, align live ADR wording with the registered requirements, and seek explicit ADR acceptance. Only after that decision is recorded may a separate ET-047 Contract / Schema Work Order be proposed. No ET-048 authorization is granted.
