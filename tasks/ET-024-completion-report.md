# ET-024 Completion Report — Multi-source Aggregation Foundation

## Status

Closed — IR-019 approved.

| Field | Value |
|---|---|
| IR-019 decision | Approved by Architecture / Implementation Review |
| Remediation commit | `893745a` — `fix(et-024): enforce aggregation contract boundaries` |
| ET-024 focused tests | 12 passed |
| Full regression | 110 passed |

## Completed summary

- New `AggregatedKnowledgeRecord` Contract and JSON Schema.
- `KnowledgeAggregationEngine` builds a deterministic reference graph for multiple independently governed Knowledge Records.
- `AggregatedKnowledgeValidator` validates only graph shape, source linkage, declared provenance, and canonical hash.
- Each constituent pair is revalidated with ET-020; any invalid constituent fails closed.
- Citations, Source Registry references, versions, Coverage, and Gaps are preserved per constituent.

## IR-019 remediation (Return for changes)

IR-019 found that the Aggregation ≠ Merge guarantee was produced by the engine construction path only and was not enforced by the Contract validator, so a hand-built merge-style record validated as `valid`.

- C1 — `AggregatedKnowledgeValidator.validate()` now fails closed on: `aggregation_mode` other than `reference_graph_only`; any non-action flag that is not exactly `False`; `constituent_validation` that is missing, is not an array, does not have one entry per Knowledge reference, does not match the reference-graph `knowledge_id` / `source_registry_id` edges, or reports a constituent that is not ET-020 valid; `citation_references` / `coverage_declarations` / `gap_declarations` whose count or `knowledge_id` multiset does not correspond one-to-one to `knowledge_references`; and any top-level field outside the Aggregation Contract.
- C2 — Added fail-closed tests that rebuild the canonical `content_hash` after tampering, so no test can pass through hash mismatch alone.
- No new capability was introduced. The validator still performs no ET-020 rule duplication, no interpretation, ranking, scoring, conflict resolution, or trust decision; the engine is unchanged.

## Added files

- `war_pro/knowledge/aggregation.py`
- `schemas/knowledge/aggregated_knowledge_record.schema.json`
- `tests/test_knowledge_aggregation.py`
- ET-024 specifications and IR-019 package.

## Modified files

- `war_pro/knowledge/__init__.py` — export approved Aggregation interfaces.
- `spec/governance/traceability-matrix.md` — ET-024 extension and governance status alignment.
- EDS-001 records — aligned to Accepted status.
- `war_pro/knowledge/aggregation.py` — IR-019 C1 Contract-boundary enforcement in `AggregatedKnowledgeValidator`.
- `tests/test_knowledge_aggregation.py` — IR-019 C2 fail-closed Contract-violation tests.

## Test summary

| Check | Result |
|---|---|
| ET-024 focused tests | 12 passed |
| Full regression | 110 passed |
| Aggregation Schema syntax | PASS |
| EDS-001 boundary check | PASS |
| ET-024 deliverable check | PASS |

Superseded pre-remediation evidence: 5 focused / 98 full regression, recorded before ET-025 and before the IR-019 C1 and C2 changes.

## Architecture impact

None. ET-024 is a new, additive Knowledge Layer Contract and does not modify ET-018 through ET-023, v1.0, Snapshot, Evidence, or Morning Report.

## Backward compatibility

Maintained. Existing contracts are consumed unchanged.

## Runtime boundary

No AI, LLM, Research, Summary, Sentiment, Topic Classification, Knowledge Fusion, Knowledge Merge, Inference, Decision, Recommendation, Scoring, Portfolio, Scheduler, Repository, Search, Analysis, Prediction, or Runtime Intelligence was introduced.

## Self review

- [x] EDS-001 lifecycle and ET boundary followed.
- [x] Aggregation ≠ Merge is structurally represented in provenance and enforced by the Contract validator.
- [x] All constituent validation uses ET-020.
- [x] No prohibited runtime capability added.
- [x] Verification results recorded.
- [x] IR-019 re-review decision recorded (not self-declared).
