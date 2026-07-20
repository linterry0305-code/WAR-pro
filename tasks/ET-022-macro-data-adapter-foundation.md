# ET-022 — Macro Data Adapter Foundation

## Task metadata

| Field | Value |
|---|---|
| Status | Completed — IR-017 Approved |
| Version | 1.0.0 |
| Owner | Chief Software Architect / Knowledge Architecture Owner / Data Integration Architect |
| Depends on | ET-018 through ET-021 (closed) |
| Related requirements | REQ-11401–REQ-11410 |

## Purpose

Transform one caller-provided official macroeconomic release into a validated ET-018 Knowledge Record and an in-memory ET-019 Source Registry entry.

## In scope

- Pure Macro Data Adapter and versioned Macro Input Contract.
- Source registration, metadata, coverage/gaps, revision/compatibility rules, and ET-020 validation integration.
- Specifications, tests, traceability, completion report, and IR-017 package.

## Explicitly out of scope

No external data acquisition, cache, persistence, Repository, Query, Search, Research, Macro Analysis, Trend Analysis, Prediction, AI, Five Wisdom, Decision, Recommendation, Scoring, Scheduler, Background Job, database, API, UI, Multi-source aggregation, Snapshot, Evidence, or Morning Report work.

## Definition of Done

- [x] Macro data transforms to Knowledge Record.
- [x] Official Source Registry entry is generated in memory.
- [x] ET-020 accepts generated outputs as valid.
- [x] Metadata, coverage/gap, compatibility, and revision rules are documented.
- [x] Deterministic and hash consistency tests pass.
- [x] Architecture impact is None; backward compatibility is maintained.
- [ ] IR-017 approval recorded.

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-19 | ET-022 implementation submitted for IR-017. |
