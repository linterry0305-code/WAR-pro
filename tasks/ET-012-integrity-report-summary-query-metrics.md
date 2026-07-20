# ET-012 — Integrity Report Summary / Query Metrics

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | ET-012 |
| Version | 1.0 |
| Status | Closed ? IR-007 Approved |
| Owner | Lead Engineer |
| Related ADR | ADR-0006 |
| Related requirements | REQ-00047, REQ-00050, REQ-00051, REQ-02001..REQ-02008 |
| Related review | IR-007 |

## Purpose

Create read-only, deterministic observability summaries from existing Validation, Compatibility, Schema Change, and Integrity results.

## Scope

ET-012 adds a Query Metrics Generator, immutable Integrity Report Summary, Summary JSON Schema, focused tests, and IR-007 artifacts.

## Normative Statements

1. The generator SHALL aggregate supplied existing results only and SHALL NOT execute or rewrite their governing logic.
2. Summary output SHALL be deterministic for equivalent inputs and explicitly supplied generation timestamp.
3. Integrity coverage SHALL be calculated only from supplied Integrity Reports.
4. Latest check timestamp SHALL use only existing reports that carry timestamps.

## Informative Notes

Current Integrity Reports do not carry timestamps. They contribute to status and coverage metrics but not the latest-check value; this is disclosed rather than inferred.

## Constraints

- No Validation, Compatibility, Schema Change, Catalog, Contract, Schema, database, API, external source, or Evidence integration change.
- No mutation, repair, persistence, cache, or new rule system.

## Schema Changes

- New: `schemas/data/integrity_report_summary.schema.json` for the Summary Contract only.
- Unchanged: all existing Data result semantics.

## Architecture Impact

None. The generator remains inside `war_pro.data`, consumes existing result objects, and introduces no cross-module dependency.

## Rollback Considerations

The implementation is additive. Rollback removes only summary files, report Schema, exports, focused tests, and governance entries.

## Deliverables

- `QueryMetricsGenerator` and immutable `IntegrityReportSummary`.
- Stable, machine-readable Summary Contract.
- Summary JSON Schema, focused tests, completion report, traceability update, and IR-007 package.

## Acceptance Criteria

- Existing status distributions, Schema Change counts, integrity coverage, latest timestamp, and report counts are summarized deterministically.
- Empty inputs are represented explicitly without inferred values.
- Focused and full regression suites pass.
- IR-007 is submitted before ET-012 is closed.

## Traceability

| Requirement | Implementation | Test |
| --- | --- | --- |
| REQ-00047 | deterministic summary serialization | repeated-summary test |
| REQ-00050 | summary contract version metadata | Summary Schema test |
| REQ-00051 | compatibility distribution consumes existing result | aggregation test |
| REQ-02001..REQ-02008 | read-only Data governance continuity | focused and regression tests |

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-07-19 | Authorized implementation; submitted for IR-007 after validation. |
| 1.1 | 2026-07-19 | Closed after IR-007 approval. |
