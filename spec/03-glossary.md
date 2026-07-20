# DOC-003 ??WAR Pro Glossary

## Document Metadata

| Field | Value |
|---|---|
| Document ID | DOC-003 |
| Version | 1.0.0 |
| Status | Approved — baseline retained; deferred scope remains explicit |
| Owner | Chief Architect |
| Approver | Product Owner |
| Last updated | 2026-07-18 |
| Related documents | DOC-001, DOC-002, DOC-005 |

## Purpose and Scope

This glossary is the authoritative vocabulary for the Foundation specification. It prevents the same term from being used with conflicting meanings.

## Normative Definitions

| Term | Definition |
|---|---|
| Data | Validated record acquired from an external or approved internal source. |
| Raw Data | Unmodified acquired source record or file. |
| Snapshot | Immutable reference to a source dataset at a specific retrieval time. |
| Evidence | Traceable, structured observation derived from governed Data. |
| Knowledge | Cited, approved, relatively stable domain principle or methodology. |
| Research | Traceable analysis that combines Evidence and Knowledge; future scope. |
| Review | Framework-based evaluation of Research; future scope. |
| Decision | Integration of Research and Review; future scope. |
| Claim | A research-level statement requiring evidence support; future scope. |
| Hypothesis | Explicitly uncertain proposition that is not a fact. |
| Inference | A stated interpretation derived from cited inputs; not a fact. |
| Repository | Component responsible for storing, querying, versioning, and retrieving one object class. |
| Contract | Explicit agreement for a component's inputs, outputs, constraints, and failure behaviour. |
| Requirement | Unique, verifiable, normative statement identified by a REQ ID. |
| ADR | Architecture Decision Record for a material architecture change or conflict. |
| ET | Engineering Task that implements approved requirements. |
| Traceability | Ability to link a downstream artefact back to its governing requirement and source artefacts. |
| Quality | Assessment of a source or object? completeness, freshness, reliability, and consistency. |
| Confidence | Confidence in an interpretation; distinct from data quality. |
| Coverage | Degree to which required evidence is available for an analysis. |

## Informative Notes

Evidence is not Knowledge: Evidence describes an observed condition; Knowledge provides a cited framework for interpreting that condition. Neither is a Decision.

## Constraints

New terms affecting two or more modules require addition to this glossary before use in normative specifications.

## Acceptance Criteria

- Terms used by DOC-000 through DOC-105 have one authoritative definition.
- Data, Evidence, Knowledge, Research, Review, and Decision are explicitly distinct.

## Traceability

Supports REQ-00007, REQ-00017, REQ-01002, and REQ-01003.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0-draft | 2026-07-18 | Initial glossary baseline. |

