# IR-021 Review Package — ET-026 Research Record JSON Schema Runtime Validation Pilot

| Metadata | Value |
|---|---|
| Review | IR-021 |
| Task | ET-026 |
| Status | **Approved — closed by Architecture / Implementation Review** |
| Governing standard | EDS-001 |
| Governing decision | ADR-0008, Accepted 2026-07-22, commit `ae69bfe` |
| Requirement authorization | RCR-001, Approved 2026-07-22, commit `4fb204d` |
| Review level | Implementation Review per GOV-005; Architecture judgement is held by ADR-0008 and is not re-opened here |
| Architecture impact | Low and contained — confirmed against the delivered implementation in `ET-026-architecture-impact-assessment.md` |

**This package holds implementation, test, and traceability evidence for S1 through S8, submitted 2026-07-22 at commit `35a98c250fb559869d174ca1276edfcec7b1562f`.** That evidence-submission history is preserved below and is not overwritten by this closure. Architecture / Implementation Review has since reviewed that evidence and recorded its Decision — **Approve, unconditional** — in the Decision Record section. The decision was issued by the reviewer; it is not, and has never been, self-declared by the ET-026 implementer.

## Purpose

Define the review thresholds IR-021 will apply to ET-026 before any closure decision, so the acceptance bar is fixed before implementation rather than negotiated after it.

## Required review checks

Each check is answered PASS, FAIL, or NEEDS-CLARIFICATION with file and line evidence. **A FAIL on any check in the blocking group prevents approval.**

### Blocking group

Each row's "Evidence provided at S8" cites what was produced by the implementer; that column is evidence, not a verdict. The "Reviewer verdict" column records Architecture / Implementation Review's own judgment as part of the Decision Record below — it was entered by the reviewer at closure, not self-declared by the ET-026 implementer at S8.

| # | Check | Evidence required | Evidence provided at S8 | Reviewer verdict |
|---|---|---|---|---|
| 1 | The installed dependency set is exactly the approved eight-package closure at the approved pins, with no extras | `pyproject.toml`; the pinned install record; the environment listing | `pyproject.toml` `[project.dependencies]`; `docs/et-026-s2-manifest-and-wheelhouse-install-record.md`; `pip check` — no broken requirements | **Pass** |
| 2 | Installation used exact pins, hash verification, a single official PyPI source, and `--only-binary=:all:`, with a recorded Windows CPython 3.11+ wheelhouse procedure | The install record and procedure document | `docs/et-026-s1-supply-chain-and-wheelhouse-record.md`; `docs/et-026-s2-manifest-and-wheelhouse-install-record.md`; `wheelhouse/` verified at S8 to hold 12 `.whl` files and zero source distributions | **Pass** |
| 3 | `jsonschema.FormatChecker` is explicitly enabled and the `date-time` checker is asserted registered at runtime; absence fails closed and does not degrade to annotation-only behaviour | Implementation and the registration assertion test | `war_pro/research/foundation.py` `_build_schema_validator()`; `test_s4_format_checker_is_attached_to_the_fixed_schema_validator`, `test_s4_builder_fails_closed_when_the_date_time_checker_is_missing` (commit `32bde9f`) | **Pass** |
| 4 | An invalid `created_at` fails closed, proven by a test that recomputes the canonical `content_hash` first and asserts no `content_hash` finding | Test evidence | `test_s5_invalid_date_time_produces_a_schema_format_finding` via the shared `_findings()` helper, which asserts no `content_hash`-prefixed finding on every call (commit `4bc5708`) | **Pass** |
| 5 | Schemas load only from a closed set of fixed in-repository paths; no public interface accepts a caller-supplied schema | Implementation and test evidence | `_SCHEMA_DIRECTORY` / `_SCHEMA_PATHS` in `war_pro/research/foundation.py`; `test_s3_schema_path_is_closed_and_derived_from_the_package`, `test_s3_no_public_interface_can_supply_or_select_a_schema` (commit `d7f1877`) | **Pass** |
| 6 | No remote `$ref` resolution, HTTP or HTTPS retrieval, dynamic schema URI, or externally sourced schema; validation produces no network I/O | Retrieval-prohibition tests plus the runtime boundary inspection recorded in the Completion Report | `test_s7_schema_declares_no_ref_or_dynamic_resolution_keywords`, `test_s7_validation_and_build_perform_no_network_io` (commit `44f9c44`); static import scan in `tasks/ET-026-completion-report.md` Runtime Boundary section | **Pass** |
| 7 | No structure rule is enforced in both the schema and Python; each removal is matched to the schema constraint that replaces it | Diff review against the schema | S6 19-row removal matrix, `tasks/ET-026-research-record-schema-runtime-validation-pilot.md` S6 section (commit `9e02766`) | **Pass** |
| 8 | **The two REQ-11803 checks survive**: the semantic-version form of `aggregation_reference.version` and the non-empty form of `aggregation_reference.aggregation_id` | Implementation and dedicated tests | `_aggregation_reference_findings()` in `war_pro/research/foundation.py`; `test_s6_req_11803_checks_are_retained_and_not_replaced_by_the_schema` | **Pass** |
| 9 | Python retains the semantic rules: multiset correspondence, canonical hash recomputation, upstream validation evidence semantics, and fail-closed behaviour | Implementation and test evidence | `_retention_findings`, `_hash`/`_hash_material`, `_validation_evidence_findings` in `war_pro/research/foundation.py`; `test_s6_retained_semantic_checks_still_fire_without_schema_help`, `test_s6_canonical_hash_remains_an_independent_python_protection` | **Pass** |
| 10 | All 24 schema constraints are enforced at runtime and each is covered by a test that can trigger an invalid result | Constraint coverage test | S7 24-row coverage matrix, `tasks/ET-026-research-record-schema-runtime-validation-pilot.md` S7 section (commit `44f9c44`). 23 of the 24 rows are covered by a test that directly and independently triggers an invalid result through the formal `ResearchValidator.validate()` path. Row 8 (`/properties/content_hash` `pattern`) is also rejected through the formal path, but there it always co-occurs with the Python canonical-hash finding rather than appearing in isolation; its `pattern` keyword is covered instead by `test_s7_content_hash_pattern_is_independently_provable_at_the_schema_validator_level`, which calls the module-level schema validator directly. Documented as a formal-path logical limitation, not a coverage gap. | **Pass** |
| 11 | The existing 116 regression tests pass, with new ET-026 tests counted separately | Full `pytest -q` output | Full regression **156 passed** at S8; the 116 baseline plus ET-026 additions (S3 +6, S4 +6, S5 +6/-1, S6 +16/~4, S7 +7/~2) are itemized per stage in `tasks/ET-026-completion-report.md` | **Pass** |
| 12 | No file under `schemas/`, `war_pro/data`, `war_pro/evidence`, or `war_pro/presentation` is changed | `git show --name-only` on the ET-026 commit | Every ET-026 commit (`1086e19` through `44f9c44`) touches only `war_pro/research/foundation.py`, `tests/test_research_foundation.py`, `pyproject.toml`, `requirements-et026.txt`, `docs/et-026-*`, and ET-026/IR-021 governance documents | **Pass** |
| 13 | No prohibited runtime capability was introduced | Import and dependency inspection | Static AST import scan of `war_pro/research/foundation.py`, recorded in `tasks/ET-026-completion-report.md` Runtime Boundary section — no AI, network, database, cache, or scheduler import present | **Pass** |
| 14 | Architecture Impact is recorded as contained rather than `None`, citing ADR-0008 | `ET-026-architecture-impact-assessment.md` | `tasks/ET-026-architecture-impact-assessment.md`, reconfirmed against the delivered implementation at S8; records Low and contained, citing ADR-0008 | **Pass** |
| 15 | Backward compatibility is Maintained: no schema content, `$id`, `schema_version`, record shape, or public interface change | Contract inspection | `schemas/research/research_record.schema.json` unchanged by ET-026 (no ET-026 commit touches `schemas/`); `war_pro.research.__all__` unchanged, confirmed by `test_s3_no_public_interface_can_supply_or_select_a_schema` | **Pass** |

### Non-blocking group

| # | Check | Evidence required | Evidence provided at S8 | Reviewer verdict |
|---|---|---|---|---|
| 16 | Schema execution is centralized at a single call site so it can be disabled in one line | Implementation | `_schema_findings()` is the only call site invoking `_RESEARCH_RECORD_SCHEMA_VALIDATOR.iter_errors()` in `war_pro/research/foundation.py` | **Pass** |
| 17 | The advisory check was re-run at the pinned versions and its result recorded without describing an empty result as zero risk | The install record | `docs/et-026-s1-supply-chain-and-wheelhouse-record.md`; restated in `tasks/ET-026-completion-report.md` Advisory and Supply-chain Position section with the zero-risk qualification preserved | **Pass** |
| 18 | Traceability was updated before IR submission per EDS-TRACE-001 | GOV-001 | `spec/governance/traceability-matrix.md` REQ-11801 through REQ-11808 updated at S8 to Implemented — pending IR-021 review | **Pass** |
| 19 | Findings remain deterministically ordered and the report shape is unchanged | Implementation and tests | `test_s5_schema_findings_are_sorted_and_reproducible`; `ResearchValidationReport` dataclass fields (`status`, `validation_version`, `findings`) unchanged since ET-025 | **Pass** |

All 19 checks — 15 blocking, 4 non-blocking — are recorded Pass by Architecture / Implementation Review. No FAIL or NEEDS-CLARIFICATION was recorded on any check.

## Out of scope for IR-021

IR-021 does not review, and shall not approve: ET-024 or the Aggregation contract; the second pilot; D5; DOC-004 backfill of REQ-116xx and REQ-117xx; ET-025 legacy metadata; CI; lockfile policy; the v1.0 frozen path. Per GOV-005 an Implementation Review shall not approve work outside its maturity level, and shall not re-open the architecture decision recorded in ADR-0008.

## Decision rules

- IR-021 records **Approve**, **Approve with conditions**, or **Return for changes**.
- A FAIL on any blocking check prevents approval.
- The decision is issued by the reviewer. It shall not be self-declared by the ET-026 implementer, and no result may be pre-filled in this package.
- Per EDS-LC-001, ET-026 is eligible for closure only after an approved IR and a traceability update.

## Decision Record

| Field | Value |
|---|---|
| Decision | **Approve** (unconditional) |
| Decided by | Architecture / Implementation Review |
| Decision date | 2026-07-22 |
| Evidence baseline | S8 submission commit `35a98c250fb559869d174ca1276edfcec7b1562f` — `docs(et-026): submit IR-021 evidence package` |
| Independent verification | `pip check` — no broken requirements; `pytest -q` — **156 passed** |
| Blocking checks | 15 of 15 — Pass |
| Non-blocking checks | 4 of 4 — Pass |
| Conditions | None. The approval is unconditional. |

**This decision was issued by Architecture / Implementation Review. It is not, and is not represented as, self-approval by the ET-026 implementer.** Per EDS-LC-001, ET-026 is closed by this approved IR together with the traceability update in `spec/governance/traceability-matrix.md`.

## Evidence package

Populated by ET-026 at S8, 2026-07-22.

| Item | Location | State |
|---|---|---|
| Implementation | `war_pro/research/foundation.py` | Produced 2026-07-22 — commits `d7f1877`, `32bde9f`, `4bc5708`, `9e02766` |
| Tests | `tests/test_research_foundation.py` | Produced 2026-07-22 — commits `d7f1877`, `32bde9f`, `4bc5708`, `9e02766`, `44f9c44`; 156 passed in full regression |
| Manifest | `pyproject.toml` | Produced 2026-07-22 — commit `f671e2d` |
| Pinned install record and hashes | `docs/et-026-s1-supply-chain-and-wheelhouse-record.md`, `docs/et-026-s2-manifest-and-wheelhouse-install-record.md` | Produced 2026-07-22 |
| Wheelhouse procedure | Same S1/S2 records; `wheelhouse/` verified at S8 to hold 12 `.whl`, 0 source distributions | Produced 2026-07-22; local, untracked, not committed |
| Completion Report | `tasks/ET-026-completion-report.md` | Produced 2026-07-22 |
| Architecture impact | `tasks/ET-026-architecture-impact-assessment.md` | Present; reconfirmed against the delivered implementation 2026-07-22 |
| Contract | `schemas/research/research_record.schema.json` — consumed unchanged | Unchanged by design; no ET-026 commit touches `schemas/` |
| Traceability | `spec/governance/traceability-matrix.md` | Updated 2026-07-22 — REQ-11801 through REQ-11808 recorded as Implemented — pending IR-021 review |

## Verification results

Recorded 2026-07-22, at S8 evidence submission. These are objective run results, not a reviewer judgment.

| Check | Result |
|---|---|
| ET-026 focused tests | `tests/test_research_foundation.py` — 51 passed (S7 figure; file grew across S3–S7) |
| Full regression | `pytest -q` — **156 passed** |
| Runtime boundary check | PASS by inspection — static import scan finds no network-capable module; `test_s7_validation_and_build_perform_no_network_io` and `test_s7_schema_declares_no_ref_or_dynamic_resolution_keywords` both pass; see `tasks/ET-026-completion-report.md` Runtime Boundary section |
| Installation integrity check | `pip check` — no broken requirements; `wheelhouse/` verified at S8 to hold 12 `.whl`, 0 source distributions |

These are implementer-reported run results supplied as evidence. They are not a substitute for the reviewer's own verification, and none of them constitutes the check-by-check PASS/FAIL verdicts reserved for the reviewer in the tables above.

## Traceability

REQ-11801 through REQ-11808; ET-026; RCR-001 (`4fb204d`); ADR-0008 (`ae69bfe`); EDS-001, EDS-VAL-001, EDS-RUNTIME-001, EDS-TRACE-001, EDS-LC-001; GOV-005.

## Recommendation

None beyond the Decision Record above. Architecture / Implementation Review approved ET-026 unconditionally; no follow-up condition, deferred item, or recommendation is attached to the closure.

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-22 | Initial IR-021 review plan. Thresholds fixed in advance; no evidence, result, or decision recorded. |
| 1.1.0 | 2026-07-22 | S8 evidence submission. Populated the Evidence package, Verification results, and per-check Evidence provided columns for all 19 blocking and non-blocking checks, with commit SHAs and file/test citations. Architecture Impact confirmed against the delivered implementation. Decision and Recommendation remain unfilled: no PASS/FAIL verdict, Approve/Return decision, or recommendation is recorded, and none is self-declared by the ET-026 implementer. |
| 1.2.0 | 2026-07-22 | Architecture / Implementation Review recorded its Decision: **Approve, unconditional**, evidence baseline commit `35a98c25`. All 19 blocking and non-blocking checks recorded Pass by the reviewer. Independent verification: `pip check` clean, `pytest -q` 156 passed. IR-021 is closed. The S8 evidence-submission history above is preserved unchanged. This decision was issued by the reviewer, not self-declared by the ET-026 implementer. |
