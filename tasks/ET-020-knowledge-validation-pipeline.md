# ET-020 — Knowledge Validation Pipeline

## Task metadata

| Field | Value |
|---|---|
| Status | Closed — IR-015 Approved |
| Version | 1.0.0 |
| Owner | Knowledge Governance Architect / Validation Pipeline Owner |
| Product baseline | WAR Pro v1.1 |
| Depends on | ET-018 (closed), ET-019 (closed) |
| Related requirements | REQ-11201–REQ-11210 |

## Purpose

Implement a deterministic, read-only validation pipeline for an in-memory Knowledge Record and Knowledge Source Registry entry.

## In scope

- Knowledge contract, reference, citation, coverage, gap, compatibility, and source-registry validation.
- A stable, machine-readable Knowledge Validation Report and JSON Schema.
- Focused and regression tests.

## Explicitly out of scope

- Historical, macro, news, or multi-source acquisition.
- Repository, search, scheduler, AI, Knowledge Engine, Decision, Recommendation, database, API, and UI capabilities.
- Any modification to Snapshot, Evidence, v1.0 Data Foundation, or existing contracts.

## Completion criteria

1. The pipeline accepts only in-memory inputs and performs no retrieval, persistence, or mutation.
2. Reports retain stage-level findings and deterministic ordering.
3. The report contract validates as Draft 2020-12 JSON Schema.
4. Compatibility is evaluated only against declared Knowledge and Source Registry compatibility metadata.
5. Targeted tests and full regression pass.

## Architecture impact

None. This task adds a Knowledge Layer validation capability only and preserves the approved independent Evidence and Knowledge upstream boundaries.

## Definition of Done

- [x] Knowledge Validation Pipeline implemented.
- [x] Validation contract and JSON Schema established.
- [x] Required validation areas covered.
- [x] Backward compatibility maintained.
- [x] No prohibited capability introduced.
- [ ] IR-015 approval recorded.

## Traceability

See `spec/governance/traceability-matrix.md`, ET-020 extension.

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-19 | ET-020 implementation submitted for IR-015. |
