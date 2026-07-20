# IR-006 — ET-011 Schema Change Classification

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | IR-006 |
| Version | 1.0 |
| Status | Approved |
| Owner | Lead Engineer |
| Approver | Product Owner / Architecture Authority |
| Related task | ET-011 |
| Related ADR | ADR-0002 through ADR-0006 |
| Related requirements | REQ-00047, REQ-00050, REQ-00051, REQ-02001..REQ-02008 |

## Purpose

Submit ET-011 for review of classification-versus-compatibility separation, taxonomy stability, deterministic output, and Data-only boundary compliance.

## Scope

Review only the Schema Change Classifier, its report Schema, exports, focused tests, and related governance updates.

## Normative Statements

1. IR-006 SHALL confirm that classification does not become a second compatibility assessment.
2. IR-006 SHALL confirm that every reported change is atomic and sorted deterministically.
3. IR-006 SHALL confirm that Compatibility Hint merely reflects a supplied existing result.

## Informative Notes

The reserved `rename` and `unknown` taxonomy values are intentionally not inferred in this task.

## Constraints

- No review approval authorizes Schema Change automation, migration, mutation, external publication, CI upload, or Evidence integration.
- No new Architecture decision is implied by this review.

## Review Package

| Required item | Evidence |
| --- | --- |
| Completion Report | ET-011-REPORT |
| Updated Documents | ET-011 task, traceability, backlog |
| Architecture Impact | None |
| ADR | No new ADR required |
| Open Issues | DEV-001 remains non-blocking and unrelated |
| Self Review | ET-011-REPORT |
| Authorization Request | Request ET-011 completion approval only |

## Acceptance Criteria

- Focused tests verify additions, removals, type changes, constraints, metadata, deprecation, supplied hints, invalid contract input, and report Schema.
- Full regression suite passes.
- Documentation and traceability checks pass.

## Traceability

| Requirement | Review evidence |
| --- | --- |
| REQ-00047 | Deterministic atomic-change test |
| REQ-00050 | Version metadata report contract test |
| REQ-00051 | Existing Compatibility Result hint test |
| REQ-02001..REQ-02008 | Data-only boundary and regression evidence |

## Self Review

Focused Schema Change Classification tests: **4 passed**. Full regression suite: **45 passed**. Report-contract structural check: **PASS**. No architecture impact or new ADR required.

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-07-19 | Initial IR-006 review package. |
| 1.1 | 2026-07-19 | Recorded IR-006 approval and ET-011 closure. |
