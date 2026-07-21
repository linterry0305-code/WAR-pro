# ET-024 — Multi-source Aggregation Foundation

## Task metadata

| Field | Value |
|---|---|
| Status | Closed — IR-019 approved |
| Remediation commit | `893745a` (`893745ae237d2d485376105db835feb50a65e539`) |
| Version | 1.0.0 |
| Governance | EDS-001 |
| Owner | Chief Software Architect / Knowledge Architecture Owner / Data Integration Architect |
| Depends on | ET-018 through ET-023 (closed) |
| Related requirements | REQ-11601–REQ-11610 |

## Background

Historical, Macro, and News Knowledge sources are closed, governed, and individually validated.

## Objective

Build a new Aggregated Knowledge Contract and deterministic, read-only reference-graph engine only.

## Architecture boundary

Allowed: new Aggregation Contract, schema, reference graph, contract validator, constituent ET-020 reuse, tests, documentation.

Forbidden: modification to existing contracts; content merge/fusion; conflict resolution; source selection; Analysis; Inference; Decision; Recommendation; Scoring; AI/LLM; Research; Repository; Search; Scheduler; any Runtime Intelligence.

## Required work

- Aggregation Contract and Schema.
- Reference-graph-only Aggregation Engine.
- Provenance, source/citation/version retention.
- Constituent ET-020 integration and Aggregation Contract validation.
- Coverage/Gap/compatibility documentation and tests.

## Definition of Done

- [x] Aggregation Contract and schema established.
- [x] Multiple valid Knowledge Records aggregate as a reference graph.
- [x] All provenance facts are retained.
- [x] ET-020 validates every constituent and invalid input fails closed.
- [x] Deterministic hash test passes.
- [x] No aggregation behavior crosses into Research Layer.
- [x] IR-019 approval recorded.

## Closure

| Field | Value |
|---|---|
| IR-019 decision | Approved |
| Decided by | Architecture Review / Implementation Review |
| Basis commit | `893745a` — `fix(et-024): enforce aggregation contract boundaries` |
| ET-024 focused tests | 12 passed |
| Full regression | 110 passed |

IR-019 round 1 returned ET-024 for changes; C1 Contract-boundary enforcement and C2 fail-closed tests were applied and resubmitted. The approval recorded here was issued by the reviewer, not declared by the implementer.
