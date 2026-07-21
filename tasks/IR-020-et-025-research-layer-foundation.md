# IR-020 Review Package — ET-025 Research Layer Foundation

| Metadata | Value |
|---|---|
| Review | IR-020 |
| Task | ET-025 |
| Status | IR-020 remediation applied; submitted for re-review |
| Governing standard | EDS-001 |
| Architecture impact | None |

## Purpose

Provide the implementation-review evidence for ET-025.

## Scope verification

| Required capability | Evidence | Result |
|---|---|---|
| Research Record Contract and JSON Schema | `foundation.py`; `schemas/research/research_record.schema.json` | PASS |
| Valid Aggregation input only | `AggregatedKnowledgeValidator` gate | PASS |
| Read-only/stateless deterministic Builder | `ResearchBuilder`; determinism test | PASS |
| Reference/provenance/coverage/gap retention | focused provenance test | PASS |
| Contract, reference, version, hash, provenance validation | `ResearchValidator` | PASS |
| Fail closed | invalid Aggregation test | PASS |

## Boundary compliance

| Boundary | Result |
|---|---|
| No Aggregation / Knowledge Contract modification | PASS |
| Evidence remains independent | PASS |
| No analysis, inference, summary, decision, scoring, ranking, fusion, conflict resolution, trust decision | PASS |
| No prohibited runtime capability | PASS |
| No v1.0 Architecture change | PASS |

## Review rounds

| Round | Outcome |
|---|---|
| 1 | Return for changes — D1 to D3 contract-boundary enforcement and D4 fail-closed tests required. |
| 2 | Submitted for re-review — D1 to D4 applied; decision pending. |

## Round 1 findings and remediation

| Finding | Remediation | Re-review evidence |
|---|---|---|
| D1 — `ResearchValidator` checked only that `validation_evidence` existed, so an upstream `aggregation_validation_status` of `invalid`, a wrong-typed object, and emptied or mismatched constituent evidence all validated. | Validation evidence is enforced by shape, status, multiset correspondence to `knowledge_references`, and per-constituent `overall_status`. | `war_pro/research/foundation.py` |
| D2 — Undeclared top-level fields such as `ranking_score` and `recommendation` validated. | Any field outside the Research Record Contract is rejected. | `war_pro/research/foundation.py` |
| D3 — Reference integrity was validated by count only, so declarations bound to unknown `knowledge_id` values validated. | Identity-based multiset correspondence for declarations and source references, plus full `aggregation_reference` field validation. | `war_pro/research/foundation.py` |
| D4 — No test proved a tampered record fails on contract grounds rather than hash mismatch. | 6 tests that recompute the canonical `content_hash` after tampering and assert no `content_hash` finding is present. | `tests/test_research_foundation.py` |

## Test results

| Check | Result |
|---|---|
| ET-025 focused tests | 11 passed |
| Full regression | 116 passed |
| Research schema syntax | PASS |

Round 1 recorded 5 focused / 103 full regression. That evidence predates commit `893745a` and the D1 to D4 changes and is superseded by the figures above.

## Traceability

REQ-11701 through REQ-11710 are added to `spec/governance/traceability-matrix.md`.

## Self review

The implementation uses Aggregation validation as its upstream acceptance gate and preserves all upstream references. It contains no logic that derives a market, source-quality, or investment conclusion.

## Recommendation

**Resubmit ET-025 for IR-020 re-review.** The IR-020 decision remains open and is not declared by the implementer.

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-20 | Initial IR-020 package. |
| 1.1.0 | 2026-07-21 | Recorded round 1 Return for changes, D1 to D4 remediation, and re-review evidence. |
