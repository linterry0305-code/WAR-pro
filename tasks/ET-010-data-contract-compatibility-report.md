# ET-010 — Data Contract Compatibility Report

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | ET-010 |
| Version | 1.0 |
| Status | Closed ? IR-005 Approved |
| Owner | Lead Engineer |
| Related ADR | ADR-0006 |
| Related requirements | REQ-00047, REQ-00050, REQ-00051, REQ-02001..REQ-02008 |
| Related reviews | IR-002, IR-004 |

## Purpose

Define a standard, deterministic Compatibility Report that turns the existing schema compatibility checks into a structured artifact suitable for CI, release review, and audit.

## Scope

ET-010 adds a Data-owned compatibility-report object and generator for the three Data Concrete Schemas. The report will summarize schema identity, version, stability, compatibility result, breaking changes, and deprecated metadata. It will add focused tests and an IR-005 package.

## Normative Statements

1. The Compatibility Report SHALL be deterministic for identical prior/current schemas and explicitly supplied report timestamp.
2. The report SHALL include schema identifier, current version, stability, compatibility result, breaking-change findings, deprecated metadata, and report version.
3. The generator SHALL reuse the existing compatibility assessment rather than duplicate its decision rules.
4. ET-010 SHALL NOT modify existing Data schemas, Data record semantics, the validation pipeline, or any cross-module boundary.

## Informative Notes

This task produces an internal report object only. A persisted, externally published, or CI-uploaded report format is intentionally deferred.

## Interfaces Affected

| Interface | Proposed effect | Stability |
| --- | --- | --- |
| IF-DAT-001 | Add Data-owned compatibility observability around existing schema governance | Experimental |

## Schema Changes

- New: `schemas/data/compatibility_report.schema.json` for the Compatibility Report contract only.
- Unchanged: Source Definition, Source Snapshot, and Data Record Schema semantics.
## Architecture Impact

None. The work stays within `war_pro.data`, reuses ET-007 compatibility logic, and adds no dependency on Validation Pipeline, Evidence, Knowledge, or external systems.

## Rollback Considerations

ET-010 would be additive under `war_pro.data` and focused tests. Rollback removes only the report generator, exports, and tests.

## Dependencies

- ET-007 and ET-009 closed.
- GOV-007 remains authoritative.
- Explicit ET-010 authorization.

## Deliverables

- Immutable Compatibility Report object and deterministic generator.
- Focused compatibility-report tests.
- Completion Report, updated traceability, and IR-005 review package.

## Constraints

- No changes to existing Data schemas or semantics; no Schema Change Classification, Validation Report Schema, Pipeline Metrics, database, API, external source, or Evidence integration.
- No changes to the existing compatibility decision semantics without a separate ADR/ET.

## Acceptance Criteria

- Report includes every required field in a stable ordering.
- Compatible and breaking schema comparisons produce explicit report findings.
- Identical inputs produce identical report content.
- Focused and full regression suites pass.
- IR-005 is submitted before ET-010 is marked complete.

## Traceability

| Requirement | Proposed implementation | Proposed test |
| --- | --- | --- |
| REQ-00047 | report stability field | compatibility-report tests |
| REQ-00050 | schema/version metadata report | compatibility-report tests |
| REQ-00051 | breaking finding report | compatibility-report tests |
| REQ-02001..REQ-02008 | Data schema governance continuity | focused and regression tests |

## Authorization Request

IR-005 approved on 2026-07-19. ET-010 is closed.

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 0.1-proposed | 2026-07-19 | Initial proposal following IR-004. |
| 1.0 | 2026-07-19 | Authorized and implemented; submitted for IR-005. |
| 1.1 | 2026-07-19 | Closed after IR-005 approval. |
