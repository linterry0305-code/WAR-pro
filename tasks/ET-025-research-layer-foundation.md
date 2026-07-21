# ET-025 — Research Layer Foundation

| Metadata | Value |
|---|---|
| Task | ET-025 |
| Status | Closed — IR-020 approved |
| Remediation commit | `2192770` (`21927700dc0a6a2d6cd069a9fdc8ae711cc6384f`) |
| Governing standard | EDS-001 |
| Architecture impact | None |
| Backward compatibility | Maintained |

## Purpose

Implement the smallest executable Research Layer Foundation: a deterministic Research Record built only from a valid Aggregated Knowledge Record.

## Scope

Delivered: Contract, JSON Schema, Builder, Validator, provenance, focused tests, specifications, traceability, completion report, and IR-020 package.

## Normative boundary

The task shall follow EDS-001. The Builder shall be read-only, stateless, deterministic, and fail closed. Research is restricted to references, provenance, metadata, contracts, and validation.

## Constraints

No AI, LLM, reasoning, analysis, inference, summary, recommendation, decision, scoring, ranking, fusion, conflict resolution, trust decision, search, repository, scheduler, database, cache, or network capability is included. Snapshot, Evidence, Knowledge, and Aggregation contracts are not modified.

## Acceptance criteria

Focused tests prove valid generation, determinism, immutable-source behavior, provenance/coverage/gap preservation, and fail-closed invalid Aggregation handling. Full regression shall pass.

## Traceability

REQ-11701 through REQ-11710; see the matrix and IR-020 package.

## Closure

- [x] IR-020 approval recorded.

| Field | Value |
|---|---|
| IR-020 decision | Approved |
| Decided by | Architecture Review / Implementation Review |
| Basis commit | `2192770` — `fix(et-025): enforce research contract boundaries` |
| ET-025 focused tests | 11 passed |
| Full regression | 116 passed |
| D1 to D4 | Passed re-review |

IR-020 round 1 returned ET-025 for changes; D1 to D3 contract-boundary enforcement and D4 fail-closed tests were applied and resubmitted. The approval recorded here was issued by the reviewer, not declared by the implementer.

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-20 | ET-025 implementation completed pending review. |
| 1.1.0 | 2026-07-21 | Recorded IR-020 approval and ET-025 closure. |
