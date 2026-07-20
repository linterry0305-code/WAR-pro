# Foundation Contract Map

## Document Metadata

| Field | Value |
|---|---|
| Document ID | INT-001 |
| Version | 1.0.0 |
| Status | Approved — baseline retained; deferred scope remains explicit |
| Owner | Foundation Integration |
| Approver | Product Owner |
| Last updated | 2026-07-19 |
| Related documents | DOC-105, DATA-002, EVD-001, KNO-001, ADR-0002 |

## Purpose and Scope

Define the Foundation-level logical contract map among Data, Evidence, and Knowledge without creating Concrete Schemas or runtime integration.

## Normative Contract Map

| Producer | Consumer | Logical exchange | Required invariants |
|---|---|---|---|
| Data Layer | Evidence Layer | Governed DataRecord, DataSnapshot, DataQualityAssessment | provenance, version, status, freshness/quality limitations, ownership retained by Data |
| Data Layer | Knowledge Layer | None required | Knowledge does not require Data for its core contract |
| Evidence Layer | Knowledge Layer | None | No direct dependency permitted |
| Knowledge Layer | Evidence Layer | None | No direct dependency permitted |
| Evidence Layer + Knowledge Layer | Future Research Layer | Evidence and Knowledge as independent inputs | object version, source/reference provenance, status, limitation visibility |

- A logical contract shall identify producer, consumer, object class, ownership, required provenance, version, status, and failure behaviour.
- No consumer may mutate an object owned by its producer.
- Future Research may combine Evidence and Knowledge but may not redefine their underlying Facts or approved Knowledge.

## Informative Notes

Concrete serialization, field names, schemas, storage, APIs, and runtime sequencing are deferred to Gate 3 or later.

## Constraints

- No Evidence-to-Knowledge or Knowledge-to-Evidence dependency is created.
- No integration code, schema, database, API, or scheduler is authorised.

## Acceptance Criteria

- Every Foundation cross-layer relationship is explicit.
- The map preserves architecture direction and ownership.

## Traceability

Implements REQ-05001 through REQ-05004 and REQ-05007; references REQ-01001 through REQ-01004.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0-draft | 2026-07-19 | Initial Foundation contract map. |

