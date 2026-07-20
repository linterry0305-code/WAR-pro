# Evidence Layer Contract

## Document Metadata

| Field | Value |
|---|---|
| Document ID | EVD-001 |
| Version | 1.0.0 |
| Status | Approved — baseline retained; deferred scope remains explicit |
| Owner | Evidence Layer |
| Approver | Product Owner |
| Last updated | 2026-07-19 |
| Related documents | DOC-103, DOC-005, DATA-002, ET-003 |

## Purpose and Scope

Define the logical contract through which governed Data becomes Evidence. This is not a concrete schema, storage model, extraction algorithm, or executable implementation.

## Normative Contract

### Inputs

Evidence may consume only validated DataRecord, DataSnapshot, and DataQualityAssessment objects through approved Data contracts.

### Outputs

| Output | Minimum logical attributes |
|---|---|
| Evidence | ID, version, category, fact, asset reference when applicable, observation time, provenance, direction, strength, confidence, quality, validity status |
| EvidenceSet | ID, asset/time scope, Evidence references, conflict references, coverage, data-gap status |
| EvidenceConflict | ID, conflicting Evidence references, conflict type, status, documented rationale |

### Required Boundaries

- Evidence shall state an observed fact or reproducible observation; it shall not state a buy/sell decision.
- Direction, strength, confidence, and quality shall remain separate concepts.
- Provenance shall link each Evidence object to governed Data records or snapshots.
- Generated extraction may create a candidate only when source validation confirms each asserted fact.

## Informative Notes

Candidate categories are Fundamental, Valuation, Technical, Institutional, Macro, ETF, Event, and Market. Concrete field names, data types, extraction formulas, and category-specific thresholds are `TBD`.

## Constraints

- Evidence shall not consume Knowledge as substitute Data.
- No JSON, database, API, repository, LLM prompt, or extraction implementation is authorised.

## Acceptance Criteria

- Outputs align with OBJ-03001 through OBJ-03003.
- Provenance and fact/inference boundaries are explicit.
- No concrete implementation choice is implied.

## Traceability

Implements REQ-03001 through REQ-03004 and REQ-03010; references REQ-02002 through REQ-02007.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0-draft | 2026-07-19 | Initial logical Evidence contract. |

