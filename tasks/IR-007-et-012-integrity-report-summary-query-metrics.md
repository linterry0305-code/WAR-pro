# IR-007 — ET-012 Integrity Report Summary / Query Metrics

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | IR-007 |
| Version | 1.0 |
| Status | Approved |
| Owner | Lead Engineer |
| Approver | Product Owner / Architecture Authority |
| Related task | ET-012 |
| Related ADR | ADR-0002 through ADR-0006 |
| Related requirements | REQ-00047, REQ-00050, REQ-00051, REQ-02001..REQ-02008 |

## Purpose

Submit ET-012 for review of read-only aggregation, deterministic Summary Contract, no-recalculation boundary, and Data-only scope compliance.

## Scope

Review only Query Metrics Generator, Integrity Report Summary, Summary JSON Schema, exports, focused tests, and governance updates.

## Normative Statements

1. IR-007 SHALL confirm that aggregation consumes existing results instead of recreating governance logic.
2. IR-007 SHALL confirm deterministic output, stable fields, explicit empty-input behavior, and read-only operation.
3. IR-007 SHALL confirm no change to Validation, Compatibility, Classification, Integrity, Catalog, or cross-module boundaries.

## Informative Notes

Latest-check timestamp excludes Integrity Reports because their current contract has no timestamp; this is an explicit limitation, not a silent inference.

## Constraints

- IR-007 does not authorize Evidence Integration, external observability export, persistence, a metrics API, cache, or new data collection.
- No review approval creates an Architecture change.

## Review Package

| Required item | Evidence |
| --- | --- |
| Completion Report | ET-012-REPORT |
| Updated Documents | ET-012 task, traceability, backlog |
| Architecture Impact | None |
| ADR | No new ADR required |
| Open Issues | DEV-001 remains non-blocking and unrelated |
| Self Review | ET-012-REPORT |
| Authorization Request | Request ET-012 completion approval only |

## Acceptance Criteria

- Focused tests cover distributions, coverage, timestamps, deterministic output, empty input, and Summary Schema.
- Full regression suite passes.
- Documentation and traceability checks pass.

## Traceability

| Requirement | Review evidence |
| --- | --- |
| REQ-00047 | Deterministic repeated-summary test |
| REQ-00050 | Summary Contract version metadata test |
| REQ-00051 | Existing Compatibility Report distribution test |
| REQ-02001..REQ-02008 | Data-only boundary and regression evidence |

## Self Review

Focused Integrity Report Summary tests: **3 passed**. Full regression suite: **48 passed**. Summary-contract structural check: **PASS**. No architecture impact or new ADR required.

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-07-19 | Initial IR-007 review package. |
| 1.1 | 2026-07-19 | Recorded IR-007 approval and ET-012 closure. |
