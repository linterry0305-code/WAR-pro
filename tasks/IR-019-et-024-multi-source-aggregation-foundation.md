# IR-019 Review Package — ET-024 Multi-source Aggregation Foundation

## Submission status

**Approved** — closed by Architecture / Implementation Review.

| Round | Outcome |
|---|---|
| 1 | Return for changes — C1 Contract-boundary enforcement and C2 fail-closed tests required. |
| 2 | Resubmitted for re-review — C1 and C2 applied; decision pending at time of submission. |
| 3 | **Approved** — Architecture / Implementation Review accepted the remediation and closed IR-019. |

## Decision

| Field | Value |
|---|---|
| Decision | Approved |
| Decided by | Architecture Review / Implementation Review |
| Decision basis commit | `893745a` (`893745ae237d2d485376105db835feb50a65e539`) — `fix(et-024): enforce aggregation contract boundaries` |
| ET-024 focused tests | 12 passed |
| Full regression | 110 passed |
| Required review checks | All seven recorded as passing |

The approval was issued by the reviewer. It was not self-declared by the ET-024 implementer, and the implementer did not record it before the reviewer decision existed.

## Governance

Review under EDS-001.

## Required review checks

1. New contract is additive and does not modify ET-018/019/020.
2. Aggregation preserves every constituent source, citation, version, Coverage, and Gap.
3. Aggregation ≠ Merge: no content rewrite, duplicate elimination, conflict resolution, trust selection, ranking, weighting, inference, score, recommendation, or decision.
4. Every constituent uses ET-020 and invalid input fails closed.
5. Aggregation validation checks only the new graph contract and does not recreate ET-020 rules.
6. Determinism, schema, focused tests, full regression, EDS runtime boundary, and deliverable checks pass.
7. Architecture impact and backward compatibility are None / Maintained.

## Evidence package

| Item | Location |
|---|---|
| Engine / validator | `war_pro/knowledge/aggregation.py` |
| Contract schema | `schemas/knowledge/aggregated_knowledge_record.schema.json` |
| Specification | `spec/knowledge/v1.1-aggregation-specification.md` |
| Validation report | `spec/knowledge/v1.1-aggregation-validation-report.md` |
| Coverage / compatibility | `spec/knowledge/v1.1-aggregation-coverage-gap-compatibility.md` |
| Requirements | `spec/knowledge/v1.1-aggregation-requirements.md` |
| Focused tests | `tests/test_knowledge_aggregation.py` |
| Impact assessment | `tasks/ET-024-architecture-impact-assessment.md` |

## Verification results

| Check | Result |
|---|---|
| ET-024 focused tests | 12 passed |
| Full regression | 110 passed |
| Aggregation Schema syntax | PASS |
| Runtime Boundary Check | PASS |
| Deliverable Check | PASS |
| EDS-001 Governance Check | PASS |

Round 1 recorded 5 focused / 98 full regression. That evidence predates ET-025 and the C1 / C2 changes and is superseded by the figures above.

## Round 1 findings and remediation

| Finding | Remediation | Re-review evidence | Status |
|---|---|---|---|
| C1 — Contract validator did not enforce the Aggregation ≠ Merge provenance flags, constituent validation evidence, record-scoped declaration correspondence, or undeclared top-level fields. | `AggregatedKnowledgeValidator.validate()` now fails closed on each case; the engine and ET-018 to ET-023 are unchanged. | `war_pro/knowledge/aggregation.py` @ `893745a` | Closed |
| C2 — No test proved a tampered record fails on contract grounds rather than hash mismatch. | Added violation tests that recompute the canonical `content_hash` after tampering and assert no `content_hash` finding is present. | `tests/test_knowledge_aggregation.py` @ `893745a` | Closed |

## Outcome

ET-024 is approved and closed under EDS-001. All EDS-001 check evidence is recorded as passing at commit `893745a`.
