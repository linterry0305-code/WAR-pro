# ET-009 — Data Validation Pipeline

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | ET-009 |
| Version | 0.1-proposed |
| Status | Closed ? IR-004 Approved |
| Owner | Lead Engineer |
| Related ADR | ADR-0002 through ADR-0006 |
| Related requirements | REQ-00010, REQ-00011, REQ-00027, REQ-00034..REQ-00037, REQ-02001..REQ-02008 |
| Related reviews | IR-001, IR-002, IR-003 |

## Purpose

Propose a controlled Data Layer validation pipeline that combines existing Data contract and catalog-integrity checks into one deterministic, structured validation result.

## Scope

If authorized, ET-009 will add a Data-owned pipeline that validates a specified Snapshot and its Records through the existing catalog boundary, returning a structured validation report with result categories and limitations. It will add focused tests, documentation, traceability, and an IR-004 package.

## Normative Statements

1. The pipeline SHALL consume only approved Data Catalog records and shall not fetch, persist, mutate, or transform external source data.
2. Pipeline output SHALL be deterministic for identical catalog state and input payload.
3. The output SHALL distinguish valid, incomplete, invalid, missing-reference, duplicate-identifier, and contract-violation conditions without fabricating a trusted result.
4. The pipeline SHALL remain inside Data ownership and SHALL NOT create an Evidence, Knowledge, Research, or Decision dependency.

## Informative Notes

The pipeline is a standard validation flow, not a generic workflow engine. It prepares governed Data for a future, separately designed Evidence integration boundary.

## Interfaces Affected

| Interface | Proposed effect | Stability |
| --- | --- | --- |
| IF-DAT-001 | Add a Data-owned validation view over existing read contract and integrity capability | Experimental |

## Schema Changes

None proposed. Validation output remains an internal Data object for this task; any new persisted or external schema requires a separate ET.

## Architecture Impact

None. The pipeline depends only on `war_pro.data` and the existing Platform error boundary. It does not create cross-module calls or alter Evidence/Knowledge independence.

## Rollback Considerations

ET-009 would be additive under `war_pro.data` and focused tests. Removing those files restores current Catalog behavior without Schema or legacy migration.

## Dependencies

- ET-006, ET-007, and ET-008 closed.
- Existing IF-DAT-001 and Integrity Taxonomy remain authoritative.
- Explicit ET-009 authorization.

## Deliverables

- Deterministic Data Validation Pipeline and structured validation report.
- Focused validation tests, including fail-closed cases.
- Completion Report, updated traceability, and IR-004 review package.

## Constraints

- No database, API, external source, mutation operation, cache layer, legacy Evidence integration, or cross-module pipeline.
- No Data schema modification.
- Compatibility Report, Schema Change Classification, Integrity Summary, and Query Metrics remain separate future candidates.

## Acceptance Criteria

- Matching valid Snapshot/Records result in a valid structured report.
- Missing, duplicate, invalid, and contract-violation conditions are explicit in the report.
- Identical inputs produce identical report content.
- Focused and full regression suites pass.
- IR-004 is submitted before ET-009 is marked complete.

## Traceability

| Requirement | Proposed implementation | Proposed test |
| --- | --- | --- |
| REQ-00010, REQ-00011 | validation report and auditable result | pipeline tests |
| REQ-00027 | fail-closed invalid/incomplete handling | pipeline tests |
| REQ-00034 | Data-owned published validation behavior | contract tests |
| REQ-02001..REQ-02008 | Snapshot/Record validation continuity | focused and regression tests |

## Authorization Request

Request authorization to implement ET-009 only within the scope above.

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 0.1-proposed | 2026-07-19 | Initial proposal following IR-003. |
| 1.0 | 2026-07-19 | Authorized, implemented, and submitted for IR-004. |`r`n| 1.1 | 2026-07-19 | Closed after IR-004 approval. |
