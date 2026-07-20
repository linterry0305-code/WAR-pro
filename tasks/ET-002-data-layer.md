# ET-002 ??Data Layer Specification Finalization

## Document Metadata

| Field | Value |
|---|---|
| Document ID | ET-002 |
| Version | 1.0.0-draft |
| Status | Closed ? Foundation & Governance completed |
| Owner | Lead Engineer |
| Approver | Product Owner |
| Effective date | 2026-07-19 |
| Related documents | GATE-001, DOC-102, DATA-001 to DATA-003 |

## Purpose and Scope

Formalise the Data Layer source register, logical contracts, freshness/retention policy, and Data Layer traceability. This ET does not implement the Data Layer.

## Normative Scope

ET-002 shall only create or revise Data Layer specification artefacts authorised by Gate 1.

## Informative Notes

Source verification and concrete contract details will need follow-up work after legal/technical source review. They are not inferred by ET-002.

## Inputs

| Input | Status |
|---|---|
| Gate 1 Approval | Available |
| DOC-001 / DOC-002 / DOC-005 | Available |
| DOC-102 Data Layer | Available |
| ET-001 completion report | Available |

## Outputs

Approved-for-review Data source, logical contract, and freshness/retention specifications; no executable artefacts.

## Dependencies

- Gate 1 Approval Record (GATE-001).
- ET-000 and ET-001 completion reports.
- DOC-102 and OBJ-02001 through OBJ-02004.

## Deliverables

| Deliverable | Location | Status |
|---|---|---|
| Data Source Catalog | `spec/data/data-source-catalog.md` | Complete draft |
| Data Layer Contract | `spec/data/data-contract.md` | Complete draft |
| Freshness and Retention Policy | `spec/data/data-freshness-retention-policy.md` | Complete draft |
| ET-002 Completion Report | `tasks/ET-002-completion-report.md` | Pending self-review |

## Constraints

- No source endpoint, credential, adapter, downloader, scheduler, storage, schema, code, database, API, or frontend implementation.
- No unverified source becomes approved by this ET.
- ET-003 and ET-004 are separate authorised tasks and are not modified by this ET.

## Acceptance Criteria

1. Candidate sources have explicit verification status.
2. Logical Data outputs preserve provenance and failure disclosure.
3. Freshness and retention unknowns are explicit.
4. No prohibited implementation artefacts are created.

## Definition of Done

- All Data specification deliverables pass document-structure review.
- Missing source and operational details are listed as `TBD`.
- Traceability matrix is updated.
- No ADR is needed or an approved ADR exists.
- ET-002 completion report is submitted for review.

## Traceability

Implements REQ-02001 through REQ-02008.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0-draft | 2026-07-19 | Initial ET-002 task document. |

