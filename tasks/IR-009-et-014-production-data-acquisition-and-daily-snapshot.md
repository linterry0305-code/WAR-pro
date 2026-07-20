# IR-009 — ET-014 Production Data Acquisition and Daily Snapshot

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | IR-009 |
| Version | 1.0 |
| Status | Approved — ET-014 Closed |
| Owner | Lead Engineer |
| Related task | ET-014 |
| Related product baseline | MVP-DEF-001 |
| Related MVP blocker | Governed production data acquisition and daily Snapshot |

## Purpose

Request implementation review of ET-014's single official-source, manual Snapshot acquisition path.

## Scope

Review only the TWSE acquisition boundary, governed Snapshot contract, focused tests, official connectivity check, source catalog update, and traceability evidence.

## Normative Statements

1. IR-009 SHALL verify that ET-014 addresses only MVP Blocking Capability #1.
2. IR-009 SHALL verify that source retrieval is manual, single-source, and fail closed.
3. IR-009 SHALL verify Snapshot reproducibility and successful reuse of existing validation.
4. IR-009 SHALL verify that no prohibited Evidence, scheduling, analysis, presentation, API, database, or UI work was introduced.

## Informative Notes

The official source is TWSE OpenAPI `MI_INDEX`. It is selected for this first governed data path only; no claim is made that it resolves the independent Evidence Integration or end-to-end morning-brief blockers.

## Constraints

Approval of IR-009 must not be interpreted as release authorization for WAR Pro v1.0.

## Review Package

| Required item | Evidence |
| --- | --- |
| Completion Report | ET-014-REPORT |
| Updated documents | ET-014 task, Data Source Catalog, Traceability Matrix |
| Architecture Impact | None |
| ADR | No new ADR required |
| Open issues | Source availability is an external runtime condition; no fallback source is authorized. DEV-001 remains non-blocking. |
| Self Review | ET-014-REPORT |
| Test Results | Focused ET-014 tests: 6 passed; full regression: 54 passed |

## Acceptance Criteria

- A manual acquisition obtains official-source bytes and returns a `valid` governed package.
- Repeated valid input is content-identical and uses a stable Snapshot identifier.
- Invalid and unavailable source conditions fail closed.
- No legacy, Evidence, or downstream modules are modified.

## Traceability

See ET-014-REPORT and GOV-001 ET-014 trace extension.

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-07-19 | Initial IR-009 submission. |


