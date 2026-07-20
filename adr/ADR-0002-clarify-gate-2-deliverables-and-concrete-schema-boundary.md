# ADR-0002 — Clarify Gate 2 Deliverables and Concrete Schema Boundary

## Document Metadata

| Field | Value |
|---|---|
| Document ID | ADR-0002 |
| Version | 1.0.0 |
| Status | Accepted |
| Owner | Chief Architect |
| Approver | Product Owner |
| Effective date | 2026-07-19 |
| Related documents | DOC-002, GATE-002-READINESS, ET-002 to ET-005 |

## Purpose and Scope

Resolve the governance conflict between the original Gate 2 prerequisite wording and the approved prohibition on Concrete Schema creation before Gate 3.

## Context

The Stage Gate model originally described Gate 2 as requiring Objects, Schemas, Contracts, and Acceptance Criteria. ET-002 through ET-004 and DOC-002 prohibit Concrete Schema implementation before Gate 3. The term `Schemas` was ambiguous and could incorrectly require implementation artefacts during a specification gate.

## Decision

Gate 2 requires:

1. approved Object Catalog entries;
2. approved Logical Contracts;
3. approved Acceptance Criteria; and
4. approved traceability and compatibility planning.

Concrete Schemas are deferred to Gate 3 Implementation Authorization. A Concrete Schema means a machine-enforceable JSON Schema, database schema, API schema, programming-language model, or equivalent executable/implementation-specific contract.

## Alternatives Considered

| Alternative | Decision |
|---|---|
| Create Concrete Schemas at Gate 2 | Rejected: violates current no-schema-before-Gate-3 boundary and prematurely commits implementation choices. |
| Remove all schema language permanently | Rejected: Concrete Schemas remain necessary at implementation time. |
| Interpret `Schemas` as Logical Contracts at Gate 2 | Accepted: preserves specification rigour while keeping Concrete Schemas in the implementation stage. |

## Impact

- No Master Architecture or layer dependency changes.
- Evidence and Knowledge remain independent upstream inputs.
- Gate 2 wording is clarified to `Logical Contracts`.
- Gate 3 remains the earliest stage that may authorise Concrete Schema work.
- Existing ET-002 to ET-004 deliverables satisfy the revised Gate 2 contract requirement.

## Migration

No migration is required because no Concrete Schemas have been created. Governance documents and the traceability matrix require wording updates.

## Normative Rules

- Gate 2 shall not require Concrete Schemas.
- Gate 3 shall be required before creating a Concrete Schema.
- Logical Contracts shall identify object boundaries, required logical attributes, provenance, versions, ownership, and failure behaviour without selecting an implementation format.

## Informative Notes

This ADR clarifies governance only. It does not approve ET-005 completion, production code, a database, API, or frontend.

## Constraints

Any future change to the Evidence/Knowledge relationship, Stage Gate ordering, or Concrete Schema boundary requires a new ADR and review.

## Acceptance Criteria

- Gate 2 conflict is resolved without creating prohibited artefacts.
- Governing documents and traceability records reference the clarified boundary.

## Traceability

Resolves the conflict affecting REQ-00012 through REQ-00016, REQ-00020 through REQ-00024, and REQ-05001 through REQ-05007.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-19 | Approved governance clarification. |
