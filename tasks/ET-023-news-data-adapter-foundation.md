# ET-023 — News Data Adapter Foundation

## Task metadata

| Field | Value |
|---|---|
| Status | Completed — IR-018 Approved |
| Version | 1.0.0 |
| Owner | Chief Software Architect / Knowledge Architecture Owner / Data Integration Architect |
| Depends on | ET-018 through ET-022 (closed) |
| Related requirements | REQ-11501–REQ-11510 |

## Purpose

Transform one caller-provided Official News Input into a validated ET-018 Knowledge Record and an in-memory ET-019 Official News Source Registry entry.

## In scope

- Pure News Data Adapter and versioned News Input Contract.
- Source registration, metadata, Coverage/Gap/version rules, and ET-020 validation integration.
- Specifications, tests, traceability, Completion Report, Architecture Impact Assessment, and IR-018 package.

## Explicitly out of scope

No external retrieval, Crawler, RSS, HTTP, API, cache, persistence, Repository, Query, Search, AI, LLM, Summary, Sentiment, Opinion, Topic Classification, Trend/Event Detection, Research, Decision, Recommendation, Scoring, Scheduler, database, UI, Multi-source aggregation, Snapshot, Evidence, or Morning Report work.

## Definition of Done

- [x] Official News Input transforms to Knowledge Record.
- [x] Official News Source Registry entry is generated in memory.
- [x] ET-020 accepts generated outputs as valid.
- [x] Metadata, Coverage/Gap, compatibility, and version rules are documented.
- [x] Deterministic and hash consistency tests pass.
- [x] Architecture impact is None; backward compatibility is maintained.
- [ ] IR-018 approval recorded.

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-19 | ET-023 implementation submitted for IR-018. |
