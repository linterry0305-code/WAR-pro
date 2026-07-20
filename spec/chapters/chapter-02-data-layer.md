# DOC-102 ??Chapter 02: Data Layer

## Document Metadata

| Field | Value |
|---|---|
| Document ID | DOC-102 |
| Version | 1.0.0 |
| Status | Approved — baseline retained; deferred scope remains explicit |
| Owner | Chief Architect |
| Approver | Product Owner |
| Last updated | 2026-07-18 |
| Related documents | DOC-001, DOC-002, DOC-005 |

## Purpose and Scope

The Data Layer acquires, validates, normalises, preserves, catalogues, and provides external data to the Evidence Layer. It performs no investment analysis, scoring, or recommendations.

## Normative Requirements

- **REQ-02001** ??The Data Layer shall prefer official APIs, official open data, official downloads, licensed providers, then public APIs; scraping is a last resort and requires source-term review.
- **REQ-02002** ??Every acquired dataset shall preserve an immutable Raw Data snapshot before transformation.
- **REQ-02003** ??Every DataRecord shall retain source identity, observation time where available, retrieval time, and snapshot reference.
- **REQ-02004** ??External provider integration shall be isolated through provider-specific adapters; downstream layers shall not call external providers directly.
- **REQ-02005** ??Data shall be validated for structure, type, range, missing critical fields, duplicates, and freshness before downstream use.
- **REQ-02006** ??Each dataset shall have a DataQualityAssessment covering completeness, freshness, reliability, consistency, and availability where applicable.
- **REQ-02007** ??Provider failure shall not be concealed; cached data may be used only with its age and limitations disclosed.
- **REQ-02008** ??The Data Catalog shall record source, licence or terms status, update policy, latest retrieval status, and quality status.

## Informative Notes

Candidate V1 sources discussed are TWSE, TPEx, MOPS, FRED, and appropriate official exchange-rate sources. Endpoint selection, licensing verification, credentials, retention windows, and schedules are `TBD`.

## Constraints

- No source shall be assumed licensed merely because it is visible in a web browser.
- API keys must not be committed to source control.
- Schemas, databases, API clients, schedulers, and code are not authorised by this document.

## Acceptance Criteria

- Data responsibilities are limited to governed acquisition and preparation.
- Required provenance and quality properties are defined.
- Failure handling requires disclosure rather than fabrication.
- All data source selections awaiting verification are marked `TBD`.

## Traceability

Implements REQ-02001..02008; maps to OBJ-02001..02004.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0-draft | 2026-07-18 | Initial Data Layer specification. |

