# IR-021 Review Package — ET-026 Research Record JSON Schema Runtime Validation Pilot

| Metadata | Value |
|---|---|
| Review | IR-021 |
| Task | ET-026 |
| Status | **Planned — not submitted; ET-026 not started** |
| Governing standard | EDS-001 |
| Governing decision | ADR-0008, Accepted 2026-07-22, commit `ae69bfe` |
| Requirement authorization | RCR-001, Approved 2026-07-22, commit `4fb204d` |
| Review level | Implementation Review per GOV-005; Architecture judgement is held by ADR-0008 and is not re-opened here |
| Architecture impact | Low and contained — to be confirmed against `ET-026-architecture-impact-assessment.md` |

**This package holds no evidence yet.** ET-026 has not started, no result may be recorded here, and no decision may be entered by the implementer.

## Purpose

Define the review thresholds IR-021 will apply to ET-026 before any closure decision, so the acceptance bar is fixed before implementation rather than negotiated after it.

## Required review checks

Each check is answered PASS, FAIL, or NEEDS-CLARIFICATION with file and line evidence. **A FAIL on any check in the blocking group prevents approval.**

### Blocking group

| # | Check | Evidence required |
|---|---|---|
| 1 | The installed dependency set is exactly the approved eight-package closure at the approved pins, with no extras | `pyproject.toml`; the pinned install record; the environment listing |
| 2 | Installation used exact pins, hash verification, a single official PyPI source, and `--only-binary=:all:`, with a recorded Windows CPython 3.11+ wheelhouse procedure | The install record and procedure document |
| 3 | `jsonschema.FormatChecker` is explicitly enabled and the `date-time` checker is asserted registered at runtime; absence fails closed and does not degrade to annotation-only behaviour | Implementation and the registration assertion test |
| 4 | An invalid `created_at` fails closed, proven by a test that recomputes the canonical `content_hash` first and asserts no `content_hash` finding | Test evidence |
| 5 | Schemas load only from a closed set of fixed in-repository paths; no public interface accepts a caller-supplied schema | Implementation and test evidence |
| 6 | No remote `$ref` resolution, HTTP or HTTPS retrieval, dynamic schema URI, or externally sourced schema; validation produces no network I/O | Retrieval-prohibition tests plus the runtime boundary inspection recorded in the Completion Report |
| 7 | No structure rule is enforced in both the schema and Python; each removal is matched to the schema constraint that replaces it | Diff review against the schema |
| 8 | **The two REQ-11803 checks survive**: the semantic-version form of `aggregation_reference.version` and the non-empty form of `aggregation_reference.aggregation_id` | Implementation and dedicated tests |
| 9 | Python retains the semantic rules: multiset correspondence, canonical hash recomputation, upstream validation evidence semantics, and fail-closed behaviour | Implementation and test evidence |
| 10 | All 24 schema constraints are enforced at runtime and each is covered by a test that can trigger an invalid result | Constraint coverage test |
| 11 | The existing 116 regression tests pass, with new ET-026 tests counted separately | Full `pytest -q` output |
| 12 | No file under `schemas/`, `war_pro/data`, `war_pro/evidence`, or `war_pro/presentation` is changed | `git show --name-only` on the ET-026 commit |
| 13 | No prohibited runtime capability was introduced | Import and dependency inspection |
| 14 | Architecture Impact is recorded as contained rather than `None`, citing ADR-0008 | `ET-026-architecture-impact-assessment.md` |
| 15 | Backward compatibility is Maintained: no schema content, `$id`, `schema_version`, record shape, or public interface change | Contract inspection |

### Non-blocking group

| # | Check | Evidence required |
|---|---|---|
| 16 | Schema execution is centralized at a single call site so it can be disabled in one line | Implementation |
| 17 | The advisory check was re-run at the pinned versions and its result recorded without describing an empty result as zero risk | The install record |
| 18 | Traceability was updated before IR submission per EDS-TRACE-001 | GOV-001 |
| 19 | Findings remain deterministically ordered and the report shape is unchanged | Implementation and tests |

## Out of scope for IR-021

IR-021 does not review, and shall not approve: ET-024 or the Aggregation contract; the second pilot; D5; DOC-004 backfill of REQ-116xx and REQ-117xx; ET-025 legacy metadata; CI; lockfile policy; the v1.0 frozen path. Per GOV-005 an Implementation Review shall not approve work outside its maturity level, and shall not re-open the architecture decision recorded in ADR-0008.

## Decision rules

- IR-021 records **Approve**, **Approve with conditions**, or **Return for changes**.
- A FAIL on any blocking check prevents approval.
- The decision is issued by the reviewer. It shall not be self-declared by the ET-026 implementer, and no result may be pre-filled in this package.
- Per EDS-LC-001, ET-026 is eligible for closure only after an approved IR and a traceability update.

## Evidence package

To be populated by ET-026 at S8. Every row is currently empty.

| Item | Location | State |
|---|---|---|
| Implementation | `war_pro/research/foundation.py` | Not produced |
| Tests | `tests/test_research_foundation.py` | Not produced |
| Manifest | `pyproject.toml` | Not produced |
| Pinned install record and hashes | To be determined by ET-026 | Not produced |
| Wheelhouse procedure | To be determined by ET-026 | Not produced |
| Completion Report | `tasks/ET-026-completion-report.md` | Not produced |
| Architecture impact | `tasks/ET-026-architecture-impact-assessment.md` | Present |
| Contract | `schemas/research/research_record.schema.json` — consumed unchanged | Unchanged by design |

## Verification results

Not recorded. ET-026 has not started.

| Check | Result |
|---|---|
| ET-026 focused tests | Not run |
| Full regression | Not run |
| Runtime boundary check | Not run |
| Installation integrity check | Not run |

## Traceability

REQ-11801 through REQ-11808; ET-026; RCR-001 (`4fb204d`); ADR-0008 (`ae69bfe`); EDS-001, EDS-VAL-001, EDS-RUNTIME-001, EDS-TRACE-001, EDS-LC-001; GOV-005.

## Recommendation

None. No recommendation may be recorded before ET-026 produces evidence.

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-22 | Initial IR-021 review plan. Thresholds fixed in advance; no evidence, result, or decision recorded. |
