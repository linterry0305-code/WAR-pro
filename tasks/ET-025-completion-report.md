# ET-025 Completion Report

| Metadata | Value |
|---|---|
| Task | ET-025 |
| Status | Closed — IR-020 approved |
| Date | 2026-07-20 |
| Governing standard | EDS-001 |

| Closure field | Value |
|---|---|
| IR-020 decision | Approved by Architecture / Implementation Review |
| Remediation commit | `2192770` — `fix(et-025): enforce research contract boundaries` |
| D1 to D4 | Passed re-review |

## Purpose

Record the implemented ET-025 deliverables and self-review evidence.

## Completed work

- Added a versioned Research Record Contract and JSON Schema.
- Added `ResearchBuilder` and `ResearchValidator` in `war_pro.research`.
- Enforced valid Aggregation input, deterministic canonical hashing, full reference/provenance preservation, and fail-closed validation.
- Added focused Research Foundation tests.

## Files added

- `war_pro/research/__init__.py`
- `war_pro/research/foundation.py`
- `schemas/research/research_record.schema.json`
- `tests/test_research_foundation.py`
- `spec/research/v1.1-research-foundation-specification.md`
- `spec/research/v1.1-research-validation-specification.md`
- `spec/research/v1.1-research-provenance-specification.md`
- `spec/research/v1.1-research-requirements.md`
- `tasks/ET-025-research-layer-foundation.md`
- `tasks/ET-025-completion-report.md`
- `tasks/ET-025-architecture-impact-assessment.md`
- `tasks/IR-020-et-025-research-layer-foundation.md`

## Files modified

- `spec/governance/traceability-matrix.md`
- `war_pro/research/foundation.py` — IR-020 D1 to D3 contract-boundary enforcement in `ResearchValidator`.
- `tests/test_research_foundation.py` — IR-020 D4 fail-closed contract-violation tests.

## IR-020 remediation (Return for changes)

IR-020 found that `ResearchValidator` accepted records that violated the Research Record Contract as long as the canonical hash was recomputed, so REQ-11704, REQ-11706, and REQ-11709 were not enforceable.

- D1 — Validation evidence is now enforced: `validation_evidence` must be an object carrying all three declared fields; `aggregation_validation_status` must be exactly `"valid"`; `constituent_validation` must be an array whose `knowledge_id` / `source_registry_id` multiset matches `knowledge_references`, with every constituent `overall_status` exactly `"valid"`.
- D2 — Any top-level field outside the Research Record Contract is rejected, including `ranking_score` and `recommendation`.
- D3 — Reference integrity is validated by identity, not count: `citation_references`, `coverage_declarations`, and `gap_declarations` must correspond one-to-one to the `knowledge_references` `knowledge_id` multiset; `source_registry_references` must correspond to the retained source identity and version; `aggregation_reference` must carry a non-empty `aggregation_id`, a semantic `version`, the supported contract version, and a valid hash.
- D4 — Added 6 fail-closed tests covering invalid upstream validation status, missing and mismatched constituent evidence, inconsistent citation / coverage / gap / source declarations, undeclared `ranking_score` and `recommendation`, an incomplete `aggregation_reference`, and an untampered record remaining valid. Every tampered case recomputes the canonical `content_hash` and asserts that no `content_hash` finding is present.

No capability was added. The Builder is unchanged and remains read-only, stateless, and deterministic; the only upstream dependency is still the public Aggregation validator; no JSON Schema package or other dependency was introduced.

Superseded pre-remediation evidence: 5 focused / 103 full regression, recorded before commit `893745a` and before the IR-020 D1 to D4 changes.

## Validation and regression

| Check | Result |
|---|---|
| Research Record JSON Schema syntax | PASS |
| ET-025 focused tests | 11 passed |
| Full regression | 116 passed |
| Architecture impact | None |
| Backward compatibility | Maintained |

## EDS-001 self review

| EDS concern | Result |
|---|---|
| Architecture boundary | PASS — only Aggregation public validator is consumed. |
| Runtime boundary | PASS — no prohibited runtime capability or import. |
| Contract / validation | PASS — contract, hash, reference, provenance and fail-closed behavior tested. |
| Regression | PASS — 116 tests passed. |
| Traceability / deliverables | PASS — REQ-11701 through REQ-11710 and IR-020 package added. |

## Remaining risks / open issues

Research analysis remains deliberately unspecified and unauthorized.

D5 — carrying the Aggregation non-action provenance flags into the Research Record — is an unauthorized future improvement and is not part of ET-025 closure.

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-20 | Initial completion report. |
| 1.1.0 | 2026-07-21 | Recorded the IR-020 reviewer approval and ET-025 closure. |
