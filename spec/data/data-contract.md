# Data Layer Contract

## Document Metadata

| Field | Value |
|---|---|
| Document ID | DATA-002 |
| Version | 1.0.0 |
| Status | Approved — baseline retained; deferred scope remains explicit |
| Owner | Data Layer |
| Approver | Product Owner |
| Last updated | 2026-07-19 |
| Related documents | DOC-102, DOC-005, DATA-001, ET-002 |

## Purpose and Scope

Define the logical input, output, provenance, validation, and failure contract for the Data Layer. This is not a JSON, database, API, or programming-language schema.

## Normative Contract

### Inputs

The Data Layer may receive external provider records only through a provider-specific adapter once the source is approved.

### Outputs

| Output | Minimum required attributes |
|---|---|
| DataRecord | Object ID, version, source identity, observed time when available, retrieval time, snapshot ID, status |
| DataSnapshot | Object ID, source ID, retrieval time, immutable raw reference, checksum where available, status |
| DataQualityAssessment | Object ID, target record/snapshot, completeness, freshness, reliability, consistency, availability where applicable, status |
| DataCatalogEntry | Source ID, domain, update policy, licence/terms status, retrieval status, quality status |

### Validation and Failure Behaviour

- Validation shall check structure, types, ranges, critical-field absence, duplicate keys, and freshness according to an approved future dataset rule.
- Invalid or incomplete data shall be marked with an explicit status and limitation.
- Cached data may be provided only with retrieval age and source limitation disclosure.
- The Data Layer shall never generate investment interpretation or a substitute value for missing source data.

## Informative Notes

Dataset-specific primary keys, data formats, range bounds, update windows, cache duration, and checksum algorithms are `TBD` because their definition depends on verified source contracts.

## Constraints

- This contract does not permit database tables, concrete schemas, adapters, schedulers, downloaders, credentials, or API clients.
- Downstream layers must not call external providers directly.

## Acceptance Criteria

- Logical outputs align with OBJ-02001 through OBJ-02004.
- Required provenance and failure information is specified.
- All concrete field-format choices remain explicitly blocked rather than inferred.

## Traceability

Implements REQ-02002 through REQ-02008; maps to OBJ-02001 through OBJ-02004.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0-draft | 2026-07-19 | Initial logical Data Layer contract. |

