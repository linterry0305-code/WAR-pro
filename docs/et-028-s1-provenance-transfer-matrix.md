# ET-028 S1 - Aggregation to Research Provenance Transfer Matrix

| Field | Value |
|---|---|
| Task | ET-028 |
| Stage | S1 |
| Status | **Completed 2026-07-22** |
| Evidence | This matrix; read-only inspection of implementation, schemas, and tests |
| Authorization | ET-028 S1 authorization recorded in the task file |
| Scope | No code, schema, test, manifest, or dependency change |

## Evidence inspected

- `war_pro/knowledge/aggregation.py` record construction: `provenance` fields at lines 243-249.
- `war_pro/research/foundation.py` `ResearchBuilder._record()`: transfer of `constituent_validation` at lines 178-182 and Research provenance at lines 183-190.
- `schemas/knowledge/aggregated_knowledge_record.schema.json`: Aggregation provenance definition.
- `schemas/research/research_record.schema.json`: Research provenance definition.
- `tests/test_knowledge_aggregation.py` and `tests/test_research_foundation.py`: existing provenance and validation evidence tests.

## Field-level transfer matrix

| Source field | Current source meaning | Proposed Research destination | Equivalence decision | S2 implication |
|---|---|---|---|---|
| `provenance.aggregation_mode` | Declares `reference_graph_only`; describes how Aggregation was produced | `aggregation_provenance.aggregation_mode` | Preserve exactly; do not map to `research_mode` | Add explicit target field and const rule |
| `provenance.content_modified` | Aggregation did not modify source content | `aggregation_provenance.content_modified` | Not equivalent to Research `source_content_modified`; scopes differ | Preserve source-scoped fact under its own namespace |
| `provenance.duplicates_removed` | Aggregation did not remove duplicate references/content | `aggregation_provenance.duplicates_removed` | No current Research target; must not be dropped or inferred | Add explicit target field and const rule |
| `provenance.conflicts_resolved` | Aggregation did not resolve conflicts | `aggregation_provenance.conflicts_resolved` | Same label exists in Research, but action scope differs; do not overwrite or collapse | Preserve both fields with distinct namespaces |
| `provenance.trust_decision_made` | Aggregation made no trust decision | `aggregation_provenance.trust_decision_made` | Same label exists in Research, but layer scope differs; do not overwrite or collapse | Preserve both fields with distinct namespaces |
| `provenance.constituent_validation` | ET-020 validation evidence for each constituent | Existing `validation_evidence.constituent_validation` | Already transferred by `ResearchBuilder._record()`; no second copy proposed | Retain existing copy and semantic checks |
| `provenance` unknown/extra fields | Not part of the published Aggregation contract | None | Must fail closed at Aggregation validation; never forward unknown fields | No permissive passthrough |
| Research `provenance.research_mode` | Declares Research reference-only mode | None from Aggregation | Research-local control; not an Aggregation alias | Keep fixed const |
| Research `source_content_modified` | Whether Research modified source content | None from Aggregation | Not equivalent to Aggregation `content_modified`; different actor/layer scope | Keep independently validated |
| Research `analysis_performed`, `inference_performed` | Research action boundary flags | None from Aggregation | No Aggregation source and must remain false | Keep independently validated |
| Research `conflicts_resolved`, `trust_decision_made` | Research-layer action boundary flags | None from Aggregation | Name match is insufficient; values must not be copied across layers | Keep independently validated |

## S1 decision

The safe target shape is a new, explicitly named `aggregation_provenance` object in the Research Record containing the Aggregation-layer `aggregation_mode` and four non-action flags. Existing Research `provenance` flags remain separate. Existing `validation_evidence.constituent_validation` remains the sole transfer of ET-020 constituent evidence.

This is a design decision for S2, not an implementation authorization to change the schema or code in S1.

## Fail-closed and compatibility rules for S2

- Missing, malformed, contradictory, or out-of-domain Aggregation provenance must fail closed; no silent `False` default.
- The Aggregation record remains immutable and is passed as read-only input.
- Existing ET-020 evidence semantics, eight REQ-11903 checks, canonical hash, deterministic findings, and public report shape remain protected.
- Adding `aggregation_provenance` changes the Research Record shape and therefore requires schema, Builder, Validator, focused tests, full regression, and IR-023 evidence.
- No field may be removed from existing Research provenance merely because an Aggregation field has a similar name.

## Verification

Read-only inspection only. No code, schema, test, manifest, dependency, or wheelhouse change was made by S1. The existing regression baseline remains 224 tests passed.

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-22 | Completed S1 field-level provenance transfer matrix. No implementation performed. |
