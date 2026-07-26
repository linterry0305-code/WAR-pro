# ET-040 - REQ-116xx / REQ-117xx Requirements Catalog Gap Decision

| Field | Value |
|---|---|
| Status | Completed - governance and documentation only; ready for IR review |
| Work type | Architecture Review / Technical Lead / Governance Review |
| Verification date | 2026-07-24 |
| Release baseline | `v0.1.0^{}` -> `434cf37c06c7f8652a28f9cda9fa30b99646c365` |
| Scope | Requirements Catalog index reconciliation only; no product implementation authorization |

## Scope

Decide whether REQ-11601 through REQ-11610 and REQ-11701 through REQ-11710 have a Requirements Catalog registration gap, and make the smallest evidence-supported governance correction. This work does not change product behaviour, runtime code, APIs, schemas, schema semantics, test expectations, dependencies, release artifacts, tags, remotes, or `wheelhouse/`.

## Actual Repository State

At review start, `HEAD` was `434cf37c06c7f8652a28f9cda9fa30b99646c365` on `main`, tracking `origin/main`; annotated `v0.1.0` pointed at the same commit. The working tree contained the expected post-release changes: modified `docs/war-pro-v1.0-release-declaration.md`, untracked `tasks/ET-039-post-release-phase-1-baseline-and-backlog.md`, and the pre-existing untracked `wheelhouse/` directory. ET-039 was present.

## Evidence and Catalog Policy

| Evidence | Finding |
|---|---|
| `spec/04-requirements-catalog.md` (DOC-004) | Authoritative requirement-ID registry; IDs are immutable, wording belongs to source documents, and its former constraint explicitly identified the REQ-116xx / REQ-117xx registration gap. |
| `spec/knowledge/v1.1-aggregation-requirements.md` | Defines REQ-11601 through REQ-11610, including source wording and RCR-002 identity-preservation statement. |
| `spec/research/v1.1-research-requirements.md` | Defines REQ-11701 through REQ-11710, including source wording and RCR-001 identity-preservation statement. |
| `spec/governance/traceability-matrix.md` (GOV-001) | Has one closed, IR-approved traceability row for every REQ-11601..11610 and REQ-11701..11710 item. |
| ET-024 / IR-019 | Closed and approved Aggregation evidence identifies `war_pro/knowledge/aggregation.py`, the Aggregation schema, and `tests/test_knowledge_aggregation.py`. |
| ET-025 / IR-020 | Closed and approved Research evidence identifies `war_pro/research/foundation.py`, the Research schema, and `tests/test_research_foundation.py`. |

DOC-004 requires an immutable ID registry and specifies that detailed wording remains in the authoritative source. GOV-001 requires an approved requirement to have a traceability row or approved `N/A` rationale. GOV-001 already has the required rows, but DOC-004 lacked both ranges; therefore the gap was a catalog-index omission, not missing requirement, implementation, schema, test, or review evidence. Runtime code and tests contain no embedded REQ-116xx or REQ-117xx identifiers; their traceability is documented through specifications, GOV-001, and ET/IR evidence.

## Decision Matrix

| Requirement IDs | Classification | Evidence | Decision |
|---|---|---|---|
| REQ-11601..11610 | Implementation/test evidence but catalog missing | Authoritative requirement block, GOV-001 rows, ET-024 closure, IR-019 approval, Aggregation code/schema/tests | Formally register the existing range in DOC-004 as an index entry. Preserve source wording and closed-task evidence. |
| REQ-11701..11710 | Implementation/test evidence but catalog missing | Authoritative requirement block, GOV-001 rows, ET-025 closure, IR-020 approval, Research code/schema/tests | Formally register the existing range in DOC-004 as an index entry. Preserve source wording and closed-task evidence. |
| Any item in either range | Duplicate/alias | No duplicate ID or conflicting definition found in repository search | No alias or duplicate record created. |
| Any item in either range | Retired/not to be registered | No retirement, withdrawal, supersession, or approved `N/A` rationale found | Do not mark any item retired or excluded. |
| Any item in either range | Evidence insufficient/blocking | No | No blocker remains for catalog registration; this does not authorize future product work. |

## Governance Decision

Approve a non-retroactive catalog-index reconciliation. DOC-004 now registers both existing ranges with range-level summaries and references to their authoritative specifications and closed ET/IR records. The catalog does not duplicate detailed wording, acceptance criteria, or new sources. This avoids altering historical ET-024 / IR-019 and ET-025 / IR-020 baselines while satisfying DOC-004's registry role and GOV-001's catalog-to-traceability policy.

## Changes and Non-Changes

| File | Change | Reason |
|---|---|---|
| `spec/04-requirements-catalog.md` | Added REQ-11601..11610 and REQ-11701..11710 index rows, reconciled the former open-gap constraint, and recorded version 1.8.0 history. | Complete the authoritative registry using existing evidence only. |
| `tasks/ET-040-requirements-catalog-gap-decision.md` | Added this decision record. | Make scope, evidence, classifications, non-retroactivity, and verification auditable. |

No runtime, API, schema, schema semantic, test, dependency, release, tag, remote, commit, or `wheelhouse/` change was made. No new requirement wording, acceptance criterion, source, alias, or lifecycle claim was invented. Existing ET-039 and release-declaration working-tree changes were not modified.

## Risk and Verification

Risk is limited to documentation-index accuracy. IR review should confirm the range summaries remain faithful indexes of the named source records; authoritative wording remains in those sources.

| Check | Result |
|---|---|
| Repository / baseline / working-tree inspection | PASS - recorded above before ET-040 changes. |
| REQ-116xx / REQ-117xx repository search | PASS - definitions, specifications, GOV-001 rows, ET/IR evidence, implementation, schemas, and focused tests inventoried. |
| Catalog structure and policy review | PASS - DOC-004 uses ID, Summary, Source rows; detailed wording stays in source documents. |
| Requirements/document consistency check | PASS - every newly cataloged range has the corresponding source requirement block and ten GOV-001 rows. |
| Aggregation focused tests | PASS - `tests/test_knowledge_aggregation.py`: 80 passed. |
| Research focused tests | PASS - `tests/test_research_foundation.py`: 65 passed. |
| Full regression | PASS - `pytest -q`: 238 passed. |
| `pip check` | PASS - no broken requirements found. |
| Schema syntax | PASS - both Aggregation and Research schemas pass Draft 2020-12 validation. |
| `git diff --check` | PASS. |

## IR Readiness and Next Step

ET-040 is ready for IR review; all required ET-040 verification is complete. The recommended next Work Order is an ET-040 IR package/review decision only; it must verify this non-retroactive reconciliation and must not expand into product implementation. After approval, ET-041 (dependency-security and freshness evidence renewal plan) remains the next independently scoped post-release candidate.