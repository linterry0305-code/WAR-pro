# ET-024 — Multi-source Aggregation Foundation

## Task metadata

| Field | Value |
|---|---|
| Status | Completed — pending IR-019 review |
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
- [ ] IR-019 approval recorded.
