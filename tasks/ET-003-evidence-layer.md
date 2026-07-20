# ET-003 — Evidence Layer Specification Finalization

## Document Metadata

| Field | Value |
|---|---|
| Document ID | ET-003 |
| Version | 1.0.0-draft |
| Status | Closed ? Foundation & Governance completed |
| Owner | Lead Engineer |
| Approver | Product Owner |
| Effective date | 2026-07-19 |
| Related documents | GATE-001, DOC-103, EVD-001 to EVD-003, ET-002 |

## Purpose and Scope

Formalise Evidence logical contract, quality/validity policy, conflict treatment, and Coverage handling. This ET creates no executable implementation.

## Normative Scope

ET-003 shall preserve provenance, fact/inference separation, and the independent Evidence/Knowledge relationship.

## Informative Notes

Numerical scoring, extraction formulas, source hierarchy values, and lifetimes are deliberately deferred until verified data contracts and a separate approved scoring specification exist.

## Inputs

| Input | Status |
|---|---|
| Gate 1 Approval | Available |
| DOC-102 Data Layer | Available |
| DATA-001 to DATA-003 | Available as ET-002 output |
| DOC-103 Evidence Layer | Available |
| DOC-005 Object Catalog | Available |

## Outputs

Approved-for-review Evidence contract and policies; no executable artefacts.

## Dependencies

- GATE-001.
- ET-002 Data Layer specification artefacts.
- DOC-103 and OBJ-03001 through OBJ-03003.

## Deliverables

| Deliverable | Location | Status |
|---|---|---|
| Evidence Layer Contract | `spec/evidence/evidence-contract.md` | Complete draft |
| Quality and Validity Policy | `spec/evidence/evidence-quality-validity-policy.md` | Complete draft |
| Conflict and Coverage Policy | `spec/evidence/evidence-conflict-coverage-policy.md` | Complete draft |
| Completion Report | `tasks/ET-003-completion-report.md` | Complete draft |

## Constraints

- No production code, schema, database, API, frontend, ET-005, or ET-006.
- No Knowledge dependency or architectural change.
- No numeric scoring or unverified source hierarchy.

## Acceptance Criteria

1. Every Evidence concept has provenance, status, and a clear fact/inference boundary.
2. Quality, confidence, and validity are distinct.
3. Conflicts and missing coverage remain visible.
4. No prohibited implementation artefact exists.

## Definition of Done

- All listed deliverables pass document-structure review.
- Traceability is ready for update after review approval.
- No ADR is required or any required ADR is approved.
- All deferred details are explicitly `TBD`.

## Traceability

Implements REQ-03001 through REQ-03010.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0-draft | 2026-07-19 | Initial ET-003 task document. |
