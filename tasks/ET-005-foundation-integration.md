# ET-005 — Foundation Integration Specification

## Document Metadata

| Field | Value |
|---|---|
| Document ID | ET-005 |
| Version | 1.0.0-draft |
| Status | Closed ? Foundation & Governance completed |
| Owner | Lead Engineer |
| Approver | Product Owner |
| Effective date | 2026-07-19 |
| Related documents | ADR-0002, DOC-105, INT-001 to INT-003 |

## Purpose and Scope

Formalise Foundation cross-layer Logical Contracts, compatibility/migration policy, and validation strategy. This ET does not implement integration.

## Normative Scope

ET-005 shall preserve the approved architecture and ADR-0002 boundary: Gate 2 uses Logical Contracts; Concrete Schemas are deferred to Gate 3.

## Informative Notes

ET-005 provides the last specification package before a Gate 3 Implementation Authorization review. It does not grant that authorization itself.

## Inputs

| Input | Status |
|---|---|
| ADR-0002 | Approved |
| ET-002 Data Layer Specifications | Approved |
| ET-003 Evidence Layer Specifications | Approved |
| ET-004 Knowledge Layer Specifications | Approved |
| DOC-105 Foundation Integration | Available |

## Outputs

Approved-for-review Foundation contract map, compatibility/migration policy, and validation strategy; no executable artefacts.

## Dependencies

- Gate 2 approval under ADR-0002.
- ET-002 through ET-004 approved specifications.

## Deliverables

| Deliverable | Location | Status |
|---|---|---|
| Foundation Contract Map | `spec/integration/foundation-contract-map.md` | Complete draft |
| Compatibility and Migration Policy | `spec/integration/foundation-compatibility-and-migration-policy.md` | Complete draft |
| Foundation Validation Strategy | `spec/integration/foundation-validation-strategy.md` | Complete draft |
| Completion Report | `tasks/ET-005-completion-report.md` | Complete draft |

## Constraints

- No production code, Concrete Schema, database, API, frontend, ET-006, or deployment work.
- No Master Architecture or layer dependency change.
- No direct Evidence/Knowledge dependency.

## Acceptance Criteria

1. Cross-layer Foundation relationships are explicit and owned.
2. Logical Contract compatibility and future migration are defined.
3. Future validation is traceable without selecting an implementation framework.
4. No prohibited artefact is created.

## Definition of Done

- All ET-005 deliverables pass document-structure review.
- Gate 2 governance updates and ADR-0002 are recorded.
- Traceability is updated for Foundation Integration.
- No unresolved architecture conflict exists.

## Traceability

Implements REQ-05001 through REQ-05007 and supports REQ-00009 through REQ-00016.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0-draft | 2026-07-19 | Initial ET-005 task document. |
