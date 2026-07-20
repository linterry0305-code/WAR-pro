# DOC-103 ??Chapter 03: Evidence Layer

## Document Metadata

| Field | Value |
|---|---|
| Document ID | DOC-103 |
| Version | 1.0.0 |
| Status | Approved — baseline retained; deferred scope remains explicit |
| Owner | Chief Architect |
| Approver | Product Owner |
| Last updated | 2026-07-18 |
| Related documents | DOC-001, DOC-002, DOC-005, DOC-102 |

## Purpose and Scope

The Evidence Layer transforms governed Data into structured, traceable observations. It does not make investment decisions, alter Data, or hide disagreement.

## Normative Requirements

- **REQ-03001** ??Every Evidence object shall have a unique identifier, version, category, asset reference where applicable, timestamp, provenance, and status.
- **REQ-03002** ??Evidence shall include a human-readable fact and a machine-readable value or reference sufficient to reproduce the observation.
- **REQ-03003** ??Direction, strength, confidence, and quality shall be distinct fields or concepts; they shall not be conflated.
- **REQ-03004** ??Evidence provenance shall reference governed DataRecord or DataSnapshot identifiers.
- **REQ-03005** ??Evidence quality shall consider completeness, freshness, source reliability, consistency, and explainability.
- **REQ-03006** ??Evidence confidence shall describe confidence in interpretation, not substitute for data quality.
- **REQ-03007** ??Evidence shall define validity or freshness treatment appropriate to its category; expired evidence shall be down-weighted or excluded according to future approved rules.
- **REQ-03008** ??Conflicting evidence shall be preserved and recorded as EvidenceConflict rather than silently overwritten.
- **REQ-03009** ??EvidenceSet shall report coverage and material data gaps; insufficient coverage shall constrain downstream confidence.
- **REQ-03010** ??Generated text may assist with unstructured extraction only when its claims are validated against source material; it shall not create unsupported facts.

## Informative Notes

Initial categories include Fundamental, Valuation, Technical, Institutional, Macro, ETF, Event, and Market. Exact extraction formulas, weights, lifetimes, and thresholds are `TBD` pending a dedicated approved contract.

## Constraints

- Evidence is not a recommendation, prediction, or decision.
- The Evidence Layer may not use Knowledge as a substitute for missing Data.
- Concrete schemas and extraction code are prohibited until Gate 3.

## Acceptance Criteria

- Every Evidence concept has provenance, time, quality, and a status.
- Data conflicts and interpretation conflicts are preserved.
- Evidence coverage and missing inputs are visible to downstream consumers.

## Traceability

Implements REQ-03001..03010; maps to OBJ-03001..03003.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0-draft | 2026-07-18 | Initial Evidence Layer specification. |

