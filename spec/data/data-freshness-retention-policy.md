# Data Freshness and Retention Policy

## Document Metadata

| Field | Value |
|---|---|
| Document ID | DATA-003 |
| Version | 1.0.0 |
| Status | Approved — baseline retained; deferred scope remains explicit |
| Owner | Data Layer |
| Approver | Product Owner |
| Last updated | 2026-07-19 |
| Related documents | DOC-102, DATA-001, DATA-002, ET-002 |

## Purpose and Scope

Define the governing policy for freshness, raw-data retention, and stale-data disclosure. Dataset-specific durations are deliberately not assumed.

## Normative Policy

- Each DataCatalogEntry shall identify a source update policy and expected publication cadence once verified.
- Each DataSnapshot shall record retrieval time; observed time shall be retained when supplied by the source.
- A downstream consumer shall be able to determine whether a record is fresh, stale, unavailable, or of unknown freshness.
- Raw Data snapshots shall be immutable after acquisition.
- Retention duration, archival location, deletion policy, and legal hold policy shall be specified per approved source before production ingestion.
- A stale or cached dataset shall not be presented as current without explicit age disclosure.

## Informative Notes

Expected daily, monthly, quarterly, and event-driven data patterns have been discussed, but actual thresholds depend on verified source publication schedules and are `TBD`.

## Constraints

- No data deletion, archiving, cache, or scheduler implementation is authorised.
- Retention must respect applicable source terms and law; no duration is assumed.

## Acceptance Criteria

- The policy distinguishes snapshot time, observation time, freshness status, and retention.
- Undefined dataset-specific values are marked `TBD`.

## Traceability

Implements REQ-02002, REQ-02003, REQ-02005 through REQ-02008.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0-draft | 2026-07-19 | Initial freshness and retention policy. |

