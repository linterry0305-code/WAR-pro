# Foundation Compatibility and Migration Policy

## Document Metadata

| Field | Value |
|---|---|
| Document ID | INT-002 |
| Version | 1.0.0 |
| Status | Approved — baseline retained; deferred scope remains explicit |
| Owner | Foundation Integration |
| Approver | Product Owner |
| Last updated | 2026-07-19 |
| Related documents | DOC-002, DOC-105, GOV-002, GOV-003, ADR-0002 |

## Purpose and Scope

Define compatibility and migration rules for Foundation logical contracts before implementation begins.

## Normative Policy

- A Logical Contract change shall identify affected producer/consumer pairs, object IDs, requirement IDs, ETs, future tests, and migration implications.
- Backward-compatible additions may use a MINOR version; incompatible removals or semantic changes require a MAJOR version and migration plan.
- Deprecated logical attributes or contracts shall remain identifiable until an approved retirement plan is executed.
- A Concrete Schema may be created only after Gate 3 approval and shall map to its Logical Contract version.
- No migration may silently alter raw Data snapshots, Evidence provenance, or Knowledge citations.

## Informative Notes

Concrete migration scripts, storage adapters, and compatibility-test tooling are `TBD` because they depend on later implementation choices.

## Constraints

This policy does not authorise a database, storage technology, data migration, or Concrete Schema.

## Acceptance Criteria

- Contract compatibility has a clear relationship to versions and migration planning.
- The policy preserves immutable source and provenance records.

## Traceability

Implements REQ-00012 through REQ-00015 and REQ-05005.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0-draft | 2026-07-19 | Initial compatibility and migration policy. |

