# DOC-005 ??WAR Pro Object Catalog

## Document Metadata

| Field | Value |
|---|---|
| Document ID | DOC-005 |
| Version | 1.0.0 |
| Status | Approved — baseline retained; deferred scope remains explicit |
| Owner | Chief Architect |
| Approver | Product Owner |
| Last updated | 2026-07-18 |
| Related documents | DOC-001, DOC-002, DOC-102 to DOC-105 |

## Purpose and Scope

This catalog defines Foundation domain objects and ownership boundaries. It is a conceptual catalogue, not an implementation schema and does not authorise schema creation.

## Normative Object Definitions

| Object ID | Object | Owner | Purpose | Required common metadata |
|---|---|---|---|---|
| OBJ-02001 | DataRecord | Data Layer | Normalised source record | id, version, source, observed_at, retrieved_at, snapshot_id, status |
| OBJ-02002 | DataSnapshot | Data Layer | Immutable collection/version of acquired raw data | id, source, retrieved_at, checksum, status |
| OBJ-02003 | DataQualityAssessment | Data Layer | Dataset quality and validation outcome | id, snapshot_id, dimensions, score, status |
| OBJ-02004 | DataCatalogEntry | Data Layer | Dataset source, schedule, licence, freshness metadata | id, source, update_policy, licence_status, status |
| OBJ-03001 | Evidence | Evidence Layer | Structured observation based on Data | id, asset_ref, category, fact, direction, strength, confidence, provenance, status |
| OBJ-03002 | EvidenceSet | Evidence Layer | Asset/time-scoped evidence collection | id, asset_ref, as_of, evidence_refs, conflicts, coverage, status |
| OBJ-03003 | EvidenceConflict | Evidence Layer | Recorded incompatible data or interpretations | id, evidence_refs, conflict_type, resolution_status |
| OBJ-04001 | Knowledge | Knowledge Layer | Cited, approved investment knowledge | id, title, category, principle, references, version, status |
| OBJ-04002 | KnowledgeReference | Knowledge Layer | Verifiable source citation for Knowledge | id, source_type, title, locator, verification_status |

## Common Object Rules

- All governed objects shall have a unique identifier, version, status, created timestamp, updated timestamp, and references appropriate to their layer.
- Extensions may be added through versioned metadata; they shall not silently alter the meaning of core fields.
- Object ownership is exclusive: another layer may reference an object but may not mutate it outside its owner contract.

## Informative Notes

Research, Review, Decision, and Presentation object definitions are intentionally `TBD`. They must not be inferred from this Foundation catalog.

## Constraints

- This catalog does not define JSON, database, API, or programming-language schemas.
- Concrete field formats, validation rules, and compatibility rules remain blocked pending the applicable ET and Gate 3 authorisation.

## Acceptance Criteria

- Each Foundation object has one owner and purpose.
- Evidence and Knowledge objects remain distinct and independently owned.
- No future-layer object is prematurely specified as an implementation contract.

## Traceability

| Object | Requirements |
|---|---|
| OBJ-02001..02004 | REQ-02001..02008 |
| OBJ-03001..03003 | REQ-03001..03010 |
| OBJ-04001..04002 | REQ-04001..04008 |

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0-draft | 2026-07-18 | Initial Foundation object catalog. |

