# ADR Index

## Document Metadata

| Field | Value |
|---|---|
| Document ID | ADR-INDEX |
| Version | 1.0.0 |
| Status | Released ? WAR Pro v1.0 governance index |
| Owner | Chief Architect |
| Approver | Product Owner |
| Effective date | 2026-07-18 |
| Related documents | DOC-001, DOC-002, GOV-002, GOV-003 |

## Purpose and Scope

Provide the authoritative index for Architecture Decision Records. No new architecture decision is created by this index.

## Normative Rules

- ADR identifiers use the format defined in GOV-002.
- ADRs are required for material Architecture changes, layer dependency changes, and Evidence-to-Knowledge dependency proposals.
- ADRs shall record status, context, decision, alternatives, impact, migration implications, and related requirements.

## Informative Notes

The existing approved baseline decisions were made in project conversation before this repository index existed. They are treated as baseline context; backfilling individual ADR files is `TBD` and is not required to complete ET-000.

## ADR Lifecycle Statuses

| Status | Meaning |
| --- | --- |
| Proposed | Under consideration; not authoritative. |
| Accepted | Approved and currently authoritative. |
| Superseded | Replaced by a named later ADR. |
| Deprecated | Still retained for history but should not guide new design without review. |
## Index

| ADR ID | Title | Status | Notes |
|---|---|---|---|
| ADR-0002 | Clarify Gate 2 Deliverables and Concrete Schema Boundary | Accepted | Governance clarification; no Master Architecture change. |
| ADR-0003 | Establish Implementation Baseline A2 and Review Tiers | Accepted | Governance maturity; no Master Architecture change. |
| ADR-0004 | Adopt Interface First and Change Impact Indicator | Accepted | Design-governance decision; no layer dependency change. |
| ADR-0005 | Strengthen Design Review Traceability and Interface Governance | Accepted | DR-001 comments; no layer dependency change. |
| ADR-0006 | Establish ADR Lifecycle and Interface Versioning Governance | Accepted | DR-002 comments; no layer dependency change. |
| ADR-0007 | Adopt Read-only Evidence Integration Boundary | Accepted | IR-008 approved; governs separately authorized read-only Evidence implementation. |
| ADR-0008 | Adopt JSON Schema Runtime Validation for Contract Structure | Accepted | Adopts `jsonschema` as a mandatory runtime dependency, approves the eight-package ET-026 runtime closure, and fixes the Schema / Python validator responsibility boundary; ET-026 implementation still requires requirement-change authorization. |

## Constraints

This index shall not be used to create an ADR merely to fill a missing specification.

## Acceptance Criteria

- ADR numbering and mandatory content are defined.
- The absence of an ET-000 ADR is explicitly recorded.

## Traceability

Implements REQ-00016 and REQ-00020.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-18 | Initial ADR index; no ADR required for ET-000. |
| 1.1.0 | 2026-07-19 | Added ADR-0002. |
| 1.2.0 | 2026-07-19 | Added ADR-0003. |
| 1.3.0 | 2026-07-19 | Added ADR-0004. |
| 1.4.0 | 2026-07-19 | Added ADR-0005. |
| 1.5.0 | 2026-07-19 | Added ADR lifecycle statuses and ADR-0006. |
| 1.6.0 | 2026-07-19 | Added proposed ADR-0007 for ET-013 design review. |



| 1.7.0 | 2026-07-19 | Aligned ADR-0007 to Accepted following IR-008 approval. |
| 1.8.0 | 2026-07-21 | Added proposed ADR-0008 for JSON Schema runtime validation. |
| 1.9.0 | 2026-07-22 | Aligned ADR-0008 to Accepted following Product and Architecture Review. |

