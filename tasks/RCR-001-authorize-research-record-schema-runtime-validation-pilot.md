# RCR-001 - Authorize Research Record Schema Runtime Validation Pilot

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | RCR-001 |
| Type | Requirement Change Request |
| Status | **Approved** |
| Approved date | 2026-07-22 |
| Approved by | Product Owner and Architecture Review |
| Owner | Chief Architect |
| Governing process | GOV-003 `requirement-change-process.md` |
| Governing decision | ADR-0008, Accepted 2026-07-22, commit `ae69bfe` |
| Related tasks | ET-025 (Closed - IR-020 approved); future ET-026 / IR-021 (not created) |
| Related documents | RES-V11-001, RES-V11-VALIDATION-001, RES-V11-REQ-001, DOC-004, GOV-001, EDS-001, EDS-VAL-001, DR-002-G |
| New requirements | REQ-11801 through REQ-11808 |

## Purpose

Authorize the requirement baseline for the Research Record Schema Runtime Validation Pilot, so that a future ET-026 may modify artifacts of the closed ET-025 without violating the closed-task boundary.

## What this change request authorizes

RCR-001 authorizes **authoritative document updates only**:

1. Creation of REQ-11801 through REQ-11808 as new, immutable requirement identifiers.
2. Revision of RES-V11-VALIDATION-001 to record the schema execution boundary.
3. Registration of the new requirement block in DOC-004 and GOV-001.
4. This change request and its architecture impact assessment.

## What this change request does NOT authorize

**Implementation remains unauthorized.** Specifically, RCR-001 does not authorize:

- Creating ET-026 or IR-021.
- Changing `war_pro/research/foundation.py` or any other Python module.
- Changing `tests/test_research_foundation.py` or any other test.
- Changing `pyproject.toml`, declaring any dependency, or installing any package.
- Changing any file under `schemas/`.
- Touching ET-024, the Aggregation contract, or the second pilot.
- Touching the v1.0 frozen path: `war_pro/data`, `war_pro/evidence`, `war_pro/presentation`, and their schemas and tests.
- D5, the proposal to carry Aggregation non-action provenance flags into the Research Record.
- Creating CI configuration or deciding lockfile policy, both of which remain `TBD` under DR-002-G normative statement 4.

A separate authorization is required before ET-026 and IR-021 may be created.

## Rationale

EDS-VAL-001 requires that validation "SHALL consume existing authoritative rules where they exist" and "MUST NOT create a second interpretation of the same contract". The Research Record contract currently has two interpretations: the published JSON Schema and the hand-written Python validator.

Two review cycles demonstrated the cost of that duplication. IR-019 returned ET-024 and IR-020 returned ET-025, both because the hand-written validator accepted records that the schema already prohibited. Both were repaired by hand, and residual unenforced constraints remained afterwards in both contracts. Closing them one review cycle at a time does not converge.

ADR-0008 recorded the decision to make JSON Schema the executable source of truth for contract structure and was accepted on 2026-07-22 at commit `ae69bfe`. ADR-0008 deliberately separated acceptance from implementation authorization and required this requirement-change step first.

## Affected closed items

| Item | Status | Effect |
| --- | --- | --- |
| ET-025 | **Remains Closed - IR-020 approved** | Its validator, tests, and validation specification are in the future implementation scope. Its closed status is not reopened or reverted by RCR-001. |
| IR-020 | **Remains Approved** | Its recorded evidence, 11 focused and 116 full regression, stays as the record of that review round. |
| REQ-11701 through REQ-11710 | Closed - IR-020 approved | **Identity preserved.** Their meaning does not change. The pilot changes how structure is validated, not what is required. |
| RES-V11-VALIDATION-001 | Implemented | Revised by RCR-001; see the schema execution boundary section added there. |
| DOC-004, GOV-001 | Approved | Extended with the new requirement block. |

## Requirement identity

Per RES-V11-REQ-001, requirement identifiers are immutable and any changed meaning requires a new identifier.

- REQ-11701 through REQ-11710 **retain their identifiers and meaning**. They are not amended by RCR-001.
- The obligations introduced by ADR-0008 are **new normative statements** and therefore receive a new block: **REQ-11801 through REQ-11808**.
- The identifier range `REQ-118xx` was verified unused across the repository before allocation. These identifiers are newly created and **must never be reassigned to a different meaning**, including if the pilot is later rolled back.

## Validation responsibility boundary

Authoritative for any future implementation of this pilot.

| Rule class | Source of truth | Examples |
| --- | --- | --- |
| Field presence, type, enumeration, constant, pattern, format, array bounds, string length, `additionalProperties` | **JSON Schema** | `research_id` pattern, `status` const `validated`, `created_at` format `date-time`, `provenance` non-action constants, rejection of undeclared fields |
| Cross-field and cross-record relationships | **Python semantic validation** | `citation_references`, `coverage_declarations`, and `gap_declarations` multiset correspondence to `knowledge_references` |
| Canonical identity | **Python semantic validation** | Deterministic `content_hash` recomputation over canonical material |
| Upstream validation evidence semantics | **Python semantic validation** | `aggregation_validation_status` must be exactly `valid`; every constituent `overall_status` must be exactly `valid` |
| Architectural boundary and fail-closed semantics | **Python semantic validation** | Refusing to return a valid artifact for an unproven contract state |

A structure rule must not be expressed in both places. Duplication is treated as a contract defect.

### Checks that must be retained in Python despite appearing structural

The published schema is **not strictly stronger** than the current Python validator. Because schema content modification is out of scope, the following checks have no schema equivalent and must survive any future implementation:

| Check | Why the schema does not cover it |
| --- | --- |
| `aggregation_reference.version` must be a semantic version | The schema declares `type: string` with no `pattern` |
| `aggregation_reference.aggregation_id` must be non-empty after trimming | The schema declares `type: string`, so an empty string satisfies it |

## Conditions on any future ET-026

These conditions derive from ADR-0008 and are recorded here as the requirement baseline. They do not authorize the work.

### Approved eight-package runtime closure

No package may be added to, removed from, or re-pinned within this set without a new decision.

| Package | Pin | License |
| --- | --- | --- |
| `jsonschema` | `==4.26.0` | MIT |
| `attrs` | `==26.1.0` | MIT |
| `jsonschema-specifications` | `==2025.9.1` | MIT |
| `referencing` | `==0.37.0` | MIT |
| `rpds-py` | `==2026.6.3` | MIT, native Windows wheel, no sdist |
| `typing-extensions` | `==4.16.0` | PSF-2.0, conditional on Python 3.11 and 3.12 |
| `rfc3339-validator` | `==0.1.4` | MIT, required for `date-time` |
| `six` | `==1.17.0` | MIT, transitive of `rfc3339-validator` |

Neither `jsonschema[format]` nor `jsonschema[format-nongpl]` may be used. The former introduces the GPLv3+ package `rfc3987`.

### Format enforcement

- `jsonschema.FormatChecker` must be enabled explicitly; `format` is annotation-only by default.
- `rfc3339-validator` must be installed, because `jsonschema` registers the `date-time` checker only when that import succeeds, under `suppress(ImportError)`. Without it the validator reports success while checking nothing.
- Registration of the `date-time` checker must be asserted at runtime; absence must fail closed rather than degrade to annotation-only behaviour.
- An invalid `created_at` must fail closed, proven by a test that recomputes the canonical `content_hash` first.

### Retrieval and network boundary

- Schemas load only from known, fixed, in-repository paths forming a closed set declared in code.
- No caller may supply, override, inject, or select a schema.
- Remote `$ref` resolution, HTTP or HTTPS schema retrieval, dynamic schema URIs, and externally sourced schema documents are prohibited.
- Validation must produce no network I/O, preserving EDS-RUNTIME-001.

### Installation integrity

- Exact pinned versions for the full closure.
- Hash verification via `--require-hashes`.
- Single official PyPI source.
- `--only-binary=:all:`.
- A pre-staged Windows CPython 3.11+ wheelhouse for offline environments.

### Regression and scope evidence

- The existing 116 regression tests must pass; new tests are counted separately.
- No file under `war_pro/data`, `war_pro/evidence`, or `war_pro/presentation` may be touched.
- No file under `schemas/` may be touched.
- Architecture Impact must be recorded as contained, not `None`, citing ADR-0008.

## Impact summary

| Dimension | Assessment |
| --- | --- |
| Architecture | Low and contained; see `RCR-001-architecture-impact-assessment.md` |
| Layer dependencies | Unchanged |
| Contracts | Unchanged; no schema, record shape, or public interface is modified |
| Backward compatibility | Maintained; the only behavioural change in a future implementation is that invalid records that previously passed would be rejected |
| Data migration | None required; no persistent state and no serialization change |
| Release compatibility | Unchanged for v1.0 |

## Approval record

| Field | Value |
| --- | --- |
| Decision | **Approved** |
| Date | 2026-07-22 |
| Approved by | Product Owner and Architecture Review |
| Basis | ADR-0008 Accepted at commit `ae69bfe` |
| Scope of approval | Authoritative requirement and specification documents only |
| Explicitly not approved | Creation of ET-026 or IR-021, and any implementation |

## Next steps

1. ~~Obtain requirement-change authorization.~~ **Done, 2026-07-22: Approved.**
2. Obtain a separate authorization to create ET-026 and IR-021. **Not granted by RCR-001.**
3. Only then may implementation begin, under IR-021 review per GOV-005.

## Open governance item carried forward

DOC-004 registers Foundation requirement ranges up to REQ-05001..05007 and states that Research requirements are `TBD`. The v1.1 blocks REQ-116xx and REQ-117xx were allocated by ET-024 and ET-025 and recorded in GOV-001 without being registered in DOC-004. RCR-001 registers only its own block, REQ-11801 through REQ-11808. **Backfilling REQ-116xx and REQ-117xx into DOC-004 remains open and is not resolved by RCR-001**, because doing so would reach into the baselines of two closed tasks.

## Traceability

| Requirement | RCR-001 response |
| --- | --- |
| REQ-11801..11808 | Created by this change request |
| REQ-11701..11710 | Identity and meaning preserved |
| GOV-003 | Change request, impact assessment, ADR reference, approval, specification and DOC-004 update, GOV-001 update |
| EDS-VAL-001 | Removes the prohibited second interpretation of the same contract |
| ADR-0008 | Implements the requirement baseline the accepted decision requires |

## Revision history

| Version | Date | Change |
| --- | --- | --- |
| 1.0.0 | 2026-07-22 | Approved by Product Owner and Architecture Review. Requirement baseline only; implementation and ET-026 / IR-021 creation remain unauthorized. |
