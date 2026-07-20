# Module Responsibility Matrix

## Document Metadata

| Field | Value |
|---|---|
| Document ID | ARC-001 |
| Version | 1.0.0 |
| Status | Approved |
| Owner | Chief Architect |
| Approver | Product Owner |
| Effective date | 2026-07-19 |
| Related documents | DOC-001, DOC-005, DOC-101, ET-001 |

## Purpose and Scope

Define the responsibility and ownership boundaries of WAR Pro modules. This is a logical architecture matrix, not a source-code package plan.

## Normative Rules

| Module | Owns | May consume | Shall not do |
|---|---|---|---|
| Data Layer | DataRecord, DataSnapshot, DataQualityAssessment, DataCatalogEntry | External source records | Interpret investments, create Evidence, or make decisions |
| Evidence Layer | Evidence, EvidenceSet, EvidenceConflict | Governed Data objects | Mutate Data, use Knowledge as data, or make decisions |
| Knowledge Layer | Knowledge, KnowledgeReference | Approved cited source material | Consume Evidence, store market facts, or make decisions |
| Research Layer (future) | Research objects ??TBD | Evidence and Knowledge | Create facts or mutate upstream objects |
| Review Layer (future) | Review objects ??TBD | Research and Knowledge | Acquire source data or modify Evidence |
| Decision Layer (future) | Decision objects ??TBD | Research and Review | Modify upstream objects |
| Presentation Layer (future) | Rendered report/view objects ??TBD | Approved Decision outputs | Analyse, score, or create Evidence |

## Informative Notes

Scheduler, logging, storage, configuration, and catalogue capabilities are platform concerns. Their physical deployment and implementation are `TBD`.

## Constraints

- This matrix does not authorise source directories, classes, schemas, API endpoints, databases, or services.
- A module may reference an upstream object through an approved contract but may not alter an object outside its ownership.

## Acceptance Criteria

- Every defined Foundation object has one owning module.
- No responsibility contradicts DOC-001 or DOC-101.
- Evidence and Knowledge have no direct dependency.

## Traceability

Implements REQ-01002, REQ-01005, REQ-01008 through REQ-01012; references OBJ-02001..02004, OBJ-03001..03003, and OBJ-04001..04002.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-19 | Initial module responsibility matrix. |

