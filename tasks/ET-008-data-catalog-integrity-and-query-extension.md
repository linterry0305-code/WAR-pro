# ET-008 — Data Catalog Integrity and Query Extension

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | ET-008 |
| Version | 0.1-proposed |
| Status | Closed ? IR-003 Approved |
| Owner | Lead Engineer |
| Related ADR | ADR-0002 through ADR-0006 |
| Related requirements | REQ-00010, REQ-00011, REQ-00034..REQ-00037, REQ-02001..REQ-02008 |
| Related reviews | IR-001, IR-002 |

## Purpose

Propose the next controlled Data Foundation task: extend the in-memory Data Catalog with read-only discovery and snapshot-integrity verification, while keeping storage and external ingestion out of scope.

## Scope

If authorized, ET-008 will add deterministic catalog queries for known Sources and Snapshots, and a content-hash integrity verification capability for a supplied snapshot payload. It will add focused unit/contract tests and an IR-003 review package.

## Normative Statements

1. New catalog queries SHALL be read-only and return immutable values.
2. Integrity verification SHALL compare a supplied deterministic payload digest with the stored Source Snapshot content hash and return an explicit governed result.
3. Unknown sources or snapshots SHALL retain the explicit NotFound boundary.
4. ET-008 SHALL NOT select a database, fetch external data, introduce persistence, or change IF-DAT-001 semantic fields.

## Informative Notes

The proposed integrity function supports later ingestion work by checking a payload before it can be trusted as a snapshot. It is not an external downloader or a persistent repository.

## Interfaces Affected

| Interface | Proposed effect | Stability |
| --- | --- | --- |
| IF-DAT-001 | Add read-only catalog discovery and integrity-verification capability within existing Data ownership | Experimental |

## Schema Changes

None proposed. The three v0.2 Data Concrete Schemas remain unchanged.

## Architecture Impact

None. The task stays inside `war_pro.data`, uses the Platform error boundary, and does not create Data-to-Evidence, Data-to-Knowledge, or Evidence-to-Knowledge coupling.

## Rollback Considerations

ET-008 would be additive to the Data catalog and tests. Rolling back removes the new methods and their tests without changing Schema, existing records, or legacy modules.

## Dependencies

- ET-006 and ET-007 closed.
- IF-DAT-001 v0.2 metadata and GOV-007 remain authoritative.
- Explicit ET-008 authorization.

## Deliverables

- Read-only catalog discovery methods.
- Snapshot-integrity verification capability.
- Focused tests, Completion Report, traceability update, and IR-003 package.

## Constraints

- No database, persistence, API, external data source, legacy Evidence integration, validation pipeline, or downstream engine.
- No schema field or compatibility metadata change.
- Compatibility Report and Schema Change Classification are explicitly deferred to a separate future ET.

## Acceptance Criteria

- Query results are immutable and deterministic.
- Integrity verification passes for matching digest and reports mismatch without fabricating a trusted result.
- Unknown records raise existing explicit contract errors.
- Focused tests and full regression suite pass.
- IR-003 package is submitted before ET-008 is marked complete.

## Traceability

| Requirement | Proposed implementation | Proposed test |
| --- | --- | --- |
| REQ-00010, REQ-00011 | Catalog discovery and integrity audit behavior | ET-008 focused tests |
| REQ-00034 | Existing IF-DAT-001 boundary | contract tests |
| REQ-02001..REQ-02008 | Data Catalog behavior | focused and regression tests |

## Authorization Request

Request authorization to implement ET-008 only within the scope above.

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 0.1-proposed | 2026-07-19 | Initial proposal following IR-002. |
| 1.0 | 2026-07-19 | Authorized, implemented, and submitted for IR-003. |
| 1.1 | 2026-07-19 | Closed following IR-003 approval. |
