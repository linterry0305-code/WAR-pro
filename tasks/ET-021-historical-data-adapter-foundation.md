# ET-021 — Historical Data Adapter Foundation

## Task metadata

| Field | Value |
|---|---|
| Status | Completed — IR-016 Approved |
| Version | 1.0.0 |
| Owner | Chief Software Architect / Knowledge Architecture Owner / Data Integration Architect |
| Depends on | ET-018, ET-019, ET-020 (closed) |
| Related requirements | REQ-11301–REQ-11309 |

## Purpose

Transform caller-provided official historical market facts into a validated ET-018 Knowledge Record and an in-memory ET-019 Source Registry registration.

## In scope

- Historical Data Adapter and source-contract mapping.
- Deterministic historical metadata.
- Coverage, gaps, source registration, and ET-020 validation integration.
- Input JSON Schema, documentation, focused tests, traceability, and IR-016 package.

## Explicitly out of scope

No external acquisition, repository, search, Research, Macro, News, Multi-source, Scheduler, AI, Five Wisdom, Decision, Recommendation, Scoring, Snapshot, Evidence, Morning Report, API, database, or UI.

## Definition of Done

- [x] Caller-provided Historical Data transforms to a Knowledge Record.
- [x] Source Registry registration is generated in memory.
- [x] ET-020 accepts the generated outputs as valid.
- [x] Historical coverage/gaps and compatibility rules are documented.
- [x] Focused tests and regression pass.
- [x] Architecture impact is None; backward compatibility is maintained.
- [ ] IR-016 approval recorded.

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-19 | ET-021 implementation submitted for IR-016. |
