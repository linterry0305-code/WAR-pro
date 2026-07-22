# IR-022 Review Package — ET-027 Aggregation Contract JSON Schema Runtime Validation Pilot

| Metadata | Value |
|---|---|
| Review | IR-022 |
| Task | ET-027 |
| Status | **Approved -- closed by Architecture / Implementation Review** |
| Governing standard | EDS-001 |
| Governing decision | ADR-0008, Accepted 2026-07-22, commit `ae69bfe` |
| Requirement authorization | RCR-002, Approved 2026-07-22, commit `9ade957` |
| Review level | Implementation Review per GOV-005; Architecture judgement is held by ADR-0008 and is not re-opened here |
| Architecture impact | **Low and contained**, confirmed against `ET-027-architecture-impact-assessment.md` |

**This package records the completed S7 evidence and the reviewer decision.** ET-027 S1 through S7 are complete; the decision below was issued by Architecture / Implementation Review, not pre-filled by the implementer.

## Purpose

Define the review thresholds IR-022 will apply to ET-027 before any closure decision, so the acceptance bar is fixed before implementation rather than negotiated after it.

## Required review checks

Each check is answered PASS, FAIL, or NEEDS-CLARIFICATION with file and line evidence. **A FAIL on any check in the blocking group prevents approval.**

### Blocking group

| # | Check | Evidence required |
|---|---|---|
| 1 | The installed dependency set is exactly the approved eight-package closure at the approved pins, with no drift, no addition, no removal, and no re-pin | S1 re-verification record; `pyproject.toml`; the environment listing |
| 2 | `jsonschema.FormatChecker` is explicitly enabled and the `date-time` checker is asserted registered at runtime for `generated_at`; absence fails closed and does not degrade to annotation-only behaviour | Implementation and the registration assertion test |
| 3 | An invalid `generated_at` fails closed, proven by a test that recomputes the canonical `content_hash` first and asserts no `content_hash` finding | Test evidence |
| 4 | Schemas load only from a closed set of fixed in-repository paths; no public interface accepts a caller-supplied schema | Implementation and test evidence |
| 5 | All six of the schema's `#/$defs/...` local references are traversed by a test with network-socket construction blocked, proving zero network I/O across the full traversal — not a single spot check | Test evidence |
| 6 | No `$ref` value exists outside the `#/$defs/...` form, and none of `$dynamicRef`, `$recursiveRef`, `$dynamicAnchor`, or `$recursiveAnchor` is present or reachable | Schema-document scan test |
| 7 | No structure rule is enforced in both the schema and Python; each removal is matched to the schema constraint that replaces it via a documented, line-by-line equivalence proof (REQ-11908) | S5 removal matrix; diff review against the schema |
| 8 | **The eight REQ-11903 checks survive**: (1) `source_registry_references` length correspondence to `knowledge_references`; (2) `source_registry_references[i].source_id` positional correspondence to `knowledge_references[i].source_registry_id`; (3) `source_registry_references[i].version` positional correspondence to `knowledge_references[i].source_registry_version`; (4) `provenance.constituent_validation` length correspondence to `knowledge_references`; (5) its `(knowledge_id, source_registry_id)` multiset correspondence to `knowledge_references`; (6) every `constituent_validation[i].overall_status` exactly `valid`; (7) length correspondence of `citation_references`, `coverage_declarations`, and `gap_declarations` to `knowledge_references`; (8) their `knowledge_id` multiset correspondence to `knowledge_references` | Implementation and dedicated tests |
| 9 | Python retains canonical `content_hash` recomputation over canonical material — a separate Python semantic protection from the eight REQ-11903 checks in check 8, not one of them | Implementation and test evidence |
| 10 | **34 of the schema's 35 non-`type` structural and format constraints** (count re-confirmed at ET-027 S1) are enforced at runtime and each is covered by a test that directly and independently triggers an invalid result through the formal `AggregatedKnowledgeValidator.validate()` path. The 35th, `content_hash` `pattern`, is also rejected through that path but there necessarily co-occurs with the Python canonical-hash finding (check 9) — a malformed hash can never simultaneously equal the canonical digest. Its `pattern` keyword must instead be proven independently using the module-level schema validator, bypassing canonical recomputation. **This is a formal-path logical limitation, not a coverage gap; IR-022 must not expect an impossible 35-way isolated formal-path proof.** | Constraint coverage matrix; isolated schema-validator test for `content_hash` pattern |
| 11 | The existing 156 regression tests pass, with new ET-027 tests counted separately | Full `pytest -q` output |
| 12 | No file under `schemas/`, `war_pro/data`, `war_pro/evidence`, `war_pro/presentation`, or `war_pro/research` is changed | `git show --name-only` on the ET-027 commit(s) |
| 13 | No prohibited runtime capability was introduced | Import and dependency inspection |
| 14 | Architecture Impact is recorded as contained rather than `None`, citing ADR-0008 and RCR-002 | `ET-027-architecture-impact-assessment.md` |
| 15 | Backward compatibility is Maintained: no schema content, `$id`, `schema_version`, record shape, or public interface change | Contract inspection |

### Non-blocking group

| # | Check | Evidence required |
|---|---|---|
| 16 | Schema execution is centralized at a single call site so it can be disabled in one line | Implementation |
| 17 | D5 and the Research Record contract (`war_pro/research/`) remain untouched by ET-027 | `git show --name-only` |
| 18 | Traceability was updated before IR submission per EDS-TRACE-001 | GOV-001 |
| 19 | Findings remain deterministically ordered and the report shape is unchanged | Implementation and tests |

## Out of scope for IR-022

IR-022 does not review, and shall not approve: the Research Record contract or reopening ET-026 / IR-021; D5; ET-018 through ET-023; the v1.0 frozen path; CI; lockfile policy; any third pilot. Per GOV-005 an Implementation Review shall not approve work outside its maturity level, and shall not re-open the architecture decisions recorded in ADR-0008 or RCR-002.

## Decision rules

- IR-022 records **Approve**, **Approve with conditions**, or **Return for changes**.
- A FAIL on any blocking check prevents approval.
- The decision is issued by the reviewer. It shall not be self-declared by the ET-027 implementer, and no result may be pre-filled in this package.
- Per EDS-LC-001, ET-027 is eligible for closure only after an approved IR and a traceability update.

## Evidence package

S7 evidence submitted and reviewed: implementation baseline `24854b6` plus S6 test baseline `3460988`; evidence package includes the S1 record, Completion Report, AIA, and unchanged schema. The review baseline for this closure is commit `5912043`.

## Verification results

Recorded and independently verified for the closure decision.

| Check | Result |
|---|---|
| ET-027 focused tests | 80 passed |
| Full regression | 224 passed |
| Runtime boundary check | Passed: fixed path, no caller schema, no network |
| Local-$ref six-reference traversal check | Passed: all six traversed under blocked socket |
| Dependency drift check | Passed at S1; pip check clean |

## Traceability

REQ-11901 through REQ-11908; ET-027; RCR-002 (`9ade957`); ADR-0008 (`ae69bfe`); EDS-001, EDS-VAL-001, EDS-RUNTIME-001, EDS-TRACE-001, EDS-LC-001; GOV-005.


## Decision Record

| Field | Value |
|---|---|
| Decision | **Approve** (unconditional) |
| Decided by | Architecture / Implementation Review |
| Evidence baseline | 5912043 |
| Independent verification | pip check clean; focused 80 passed; full regression 224 passed |
| Reviewer verdicts | **19/19 checks Pass** |
| Self-approval status | Decision issued by reviewer; not self-declared |

## Recommendation

None beyond the Decision Record.

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-22 | Initial IR-022 review plan. Thresholds fixed in advance; no evidence, result, or decision recorded. |
| 1.1.0 | 2026-07-22 | Architecture / Implementation Review completed: 19/19 checks Pass and Decision = Approve unconditional at evidence baseline `5912043`. |
