# ADR-0008 - Adopt JSON Schema Runtime Validation for Contract Structure

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | ADR-0008 |
| Status | Accepted |
| Owner | Chief Architect |
| Proposed date | 2026-07-21 |
| Accepted date | 2026-07-22 |
| Accepted by | Product Owner and Architecture Review |
| Related tasks | ET-024 (closed), ET-025 (closed); proposed ET-026 / IR-021 |
| Related documents | EDS-001, EDS-VAL-001, DR-002-G, RES-V11-VALIDATION-001, AGG-V11-VALIDATION-001 |
| Related requirements | REQ-00036, REQ-00045, REQ-00048, REQ-11606, REQ-11706 |

## Purpose

Decide whether WAR Pro v1.1 adopts `jsonschema` as a **mandatory runtime dependency** so that JSON Schema files become the executable source of truth for contract structure, and define the responsibility boundary between JSON Schema and the existing hand-written Python validators.

## Scope

This ADR proposes an architecture decision only. It does not install a dependency, modify `pyproject.toml`, create a lockfile or CI configuration, change any schema, or authorize implementation. Implementation requires a separately authorized Engineering Task under the requirement-change process.

Accepting this ADR means accepting a mandatory runtime dependency. Because Research Record validation executes the schema at runtime, the package cannot be scoped as a development-only or optional extra.

## Normative Statements

If accepted:

1. JSON Schema SHALL be the single source of truth for contract structure rules.
2. Hand-written Python validators SHALL retain only the cross-field, cross-record, and architectural-boundary rules that JSON Schema cannot express.
3. A structure rule SHALL NOT be expressed in both places; duplication is treated as a contract defect.
4. The first pilot SHALL be limited to `schemas/research/research_record.schema.json`.
5. The v1.0 Data to Evidence to Presentation path SHALL NOT be modified by the pilot.

## Context

ET-018 through ET-025 delivered 22 JSON Schema files carrying approximately 314 structural constraints (`required`, `type`, `pattern`, `const`, `enum`, `format`, `minItems`, `minLength`, `additionalProperties`). None of them is enforced at runtime. No production module reads `schemas/`, and no module imports a schema validation library. Schema files are read only by tests, which assert individual keys rather than validating any record.

The consequence is that every contract currently has two independent interpretations: the declarative schema and the imperative Python validator. EDS-VAL-001 already prohibits this, requiring that validation "SHALL consume existing authoritative rules where they exist" and "MUST NOT create a second interpretation of the same contract".

Two review cycles demonstrated the cost:

- **IR-019** returned ET-024 because `AggregatedKnowledgeValidator` accepted a record declaring `aggregation_mode: "content_merge"` with every non-action flag set to `true`, despite the schema pinning all of them with `const`. Remediation commit `893745a`.
- **IR-020** returned ET-025 because `ResearchValidator` accepted a record whose `validation_evidence.aggregation_validation_status` was `"invalid"`, whose declarations pointed at unknown `knowledge_id` values, and which carried undeclared `ranking_score` and `recommendation` fields, despite the schema declaring `additionalProperties: false`. Remediation commit `2192770`.

Both were fixed by hand. A read-only conformance scan performed after both remediations shows the drift is not closed: for the two hardened contracts, twelve schema constraints remain unenforced at runtime, including the `aggregation_id` and `research_id` identifier patterns, `format: date-time` on `generated_at` and `created_at`, the nested `knowledge_content_hash` and `source_metadata_hash` patterns, the nested `contract_version` constants, `citations` `minItems`, nested `additionalProperties`, and the `metadata` object type. Each tampered record was re-hashed before the check, so none of them was caught by canonical hash verification either.

Closing 314 constraints by hand, one review cycle at a time, is not a converging strategy.

## Decision

**Adopt option A**: declare `jsonschema` as a governed **mandatory runtime dependency** and make JSON Schema the executable source of truth for contract structure, subject to a strictly bounded first pilot.

1. The pilot scope is exactly one contract: `schemas/research/research_record.schema.json` (24 constraints).
2. `war_pro/research/foundation.py` is the only implementation module in pilot scope.
3. Structure checks that the schema covers are removed from `ResearchValidator`; they are not kept in parallel.
4. `ResearchValidator` retains multiset correspondence, canonical hash verification, upstream validation-evidence semantics, and fail-closed behaviour.
5. `schemas/knowledge/aggregated_knowledge_record.schema.json` is the intended second pilot but is explicitly out of scope for the first Engineering Task.
6. Extension beyond the pilot requires a separate authorization referencing this ADR.
7. If this ADR is accepted, ET-026's implementation target for the dependency is `[project.dependencies]`. If Product does not accept a new mandatory runtime dependency, option A must not be implemented and the decision reverts to option B or proceeds to a separate decision on option C.

## Alternatives Considered

| Alternative | Decision |
| --- | --- |
| **A. Adopt `jsonschema` as a governed mandatory runtime dependency** | **Selected**, conditional on Product accepting the dependency: schema becomes executable, drift is structurally eliminated rather than patched, and the library is an established implementation of the same specification the schemas already declare. |
| **B. Keep hand-written Python validation only** | Rejected: two IR cycles and twelve residual unenforced constraints show the pattern does not converge; it also leaves the project in ongoing tension with EDS-VAL-001. |
| C. Write a small in-repo interpreter for the schema subset in use | Rejected for now: avoids the dependency, but creates a third interpretation of the contract — the interpreter's own reading of JSON Schema — which is the failure mode this ADR exists to remove. Reconsider only if dependency governance blocks option A. |
| D. Delete the JSON Schema files and treat Python as the only contract | Rejected: schemas are published governance artifacts referenced by every ET, IR, specification, and the traceability matrix. |
| E. Adopt `jsonschema` across all 22 schemas at once | Rejected: touches the v1.0 frozen path and six Data-layer schemas with known version-label inconsistencies; the blast radius is not reviewable in one task. |

## Responsibility Boundary

| Rule class | Source of truth | Examples |
| --- | --- | --- |
| Field presence, type, enumeration, constant, pattern, format, array bounds, string length, `additionalProperties` | **JSON Schema** | `research_id` pattern, `status` const `validated`, `knowledge_references` `minItems`, rejection of `ranking_score` |
| Cross-field and cross-record relationships | **Python validator** | `citation_references` / `coverage_declarations` / `gap_declarations` multiset correspondence to `knowledge_references` |
| Canonical identity | **Python validator** | Deterministic `content_hash` recomputation over canonical material |
| Upstream validation evidence semantics | **Python validator** | `aggregation_validation_status` must be `valid`; every constituent `overall_status` must be `valid` |
| Architectural boundary and fail-closed semantics | **Python validator** | Rejecting an artifact rather than repairing it; refusing to return a valid artifact for an unproven contract state |

Three mechanisms are required to keep the boundary from decaying:

1. **Single deletion.** When a structure rule moves to the schema, the equivalent Python check is deleted in the same change. Parallel enforcement is prohibited.
2. **Constraint coverage test.** A test enumerates the pilot schema's constraints and asserts that each one can be triggered to produce an invalid result, so a future schema constraint cannot be added without becoming effective.
3. **Finding provenance.** Schema-sourced findings carry a stable prefix so any validation report shows which side produced each finding.

## Dependency Governance

Required by DR-002-G normative statement 1: every runtime dependency shall have a declared purpose, owner, version policy, and license and security review status.

| Field | Value |
| --- | --- |
| Package | `jsonschema` |
| Purpose | Execute the JSON Schema 2020-12 documents the project already publishes as contracts |
| Owner | Chief Architect |
| Classification | **Mandatory runtime dependency.** Research Record validation executes the schema at runtime, so the package is required wherever `war_pro.research` runs. It is not a development-only or optional dependency, and it must not be declared as one. |
| Declaration site | If this ADR is accepted, ET-026's implementation target is `[project.dependencies]` in `pyproject.toml`. No manifest change is authorized at ADR stage. |
| Product decision | **Product has accepted the mandatory runtime dependency and the minimal `date-time` format dependency set.** Full architecture approval is still pending review of this revision. |
| Version baseline | `jsonschema>=4.26,<5`. The lower bound fixes the reviewed feature and security baseline; the upper bound excludes the next major line, which may change validation behaviour. Any change to this range requires a recorded review. ET-026 pins the exact version, not the range. |
| Python compatibility | The declared range supports Python 3.9+; the binding constraint is `rpds-py`, which requires Python 3.11+. This matches the project's `requires-python >= 3.11`. The working environment runs 3.14.2. |
| Direct transitive dependencies | `attrs`, `jsonschema-specifications`, `referencing`, `rpds-py`, and `typing-extensions` (pulled in by `referencing` only when `python_version < "3.13"`, so it is present on the 3.11 and 3.12 ends of the supported range). `rpds-py` is a compiled native package and is the source of the offline-installation constraint below. |
| License and security review | **Completed against the exact closure recorded below.** Every package in the reviewed ET-026 runtime closure has a verified license and an advisory-database check. The absence of a known OSV or GitHub Advisory entry is **not** a statement of zero risk; see the qualification under the closure table. |

### Reviewed ET-026 runtime closure

This is the Architecture Review baseline. It is the complete set of packages ET-026 may install, and the versions against which the license and advisory review was performed.

| Package | Pin | License | Role and notes |
| --- | --- | --- | --- |
| `jsonschema` | `==4.26.0` | MIT | Schema execution. Pure-Python wheel (`py3-none-any`). |
| `attrs` | `==26.1.0` | MIT | Required by `jsonschema` and `referencing`. Pure Python, no dependencies of its own. |
| `jsonschema-specifications` | `==2025.9.1` | MIT | Bundled metaschema resources for `jsonschema`. Pure Python. |
| `referencing` | `==0.37.0` | MIT | Reference resolution support used internally by `jsonschema`. Pure Python. Still on a `0.x` line, so it carries no semantic-versioning stability guarantee and must stay exactly pinned. |
| `rpds-py` | `==2026.6.3` | MIT | Persistent data structures used by `referencing`. **The only native package in the closure**, built from Rust. Windows wheels are published for CPython 3.11 through 3.15 on `win32`, `win_amd64`, and `win_arm64`. **This release also publishes an sdist**, so installing from source is possible and would require a local Rust and MSVC build toolchain. `--only-binary=:all:` is therefore a **necessary fail-closed control**, not a convenience: it prevents the sdist from being selected and prevents build-time code execution. On a platform with no compatible wheel, that control must make installation **fail**, never fall back to a source build. See the erratum in the revision history. |
| `typing-extensions` | `==4.16.0` | PSF-2.0 | **Conditional dependency.** Pulled in by `referencing` only when `python_version < "3.13"`, so it is installed on Python 3.11 and 3.12 and absent on 3.13 and later. Pure Python. |
| `rfc3339-validator` | `==0.1.4` | MIT | **Required for `date-time` enforcement.** Without it `jsonschema` silently registers no `date-time` checker. Pure Python. |
| `six` | `==1.17.0` | MIT | Transitive runtime dependency of `rfc3339-validator`. Pure Python. |

**License position.** Seven packages are MIT and one is PSF-2.0. No copyleft license is present anywhere in the closure. No package in this set carries a license that conflicts with the project's existing terms.

**Advisory position and its limits.** Each package above was checked against OSV (`ecosystem=PyPI`) and the GitHub Advisory Database (`ecosystem=pip`) for the exact pinned version. No advisory was returned for any of them. Both query paths were validated against control packages known to carry advisories, so this reflects a real query result rather than a failed lookup. **This is not a statement of zero risk.** It means no advisory is recorded in those two databases, for those versions, as of the review date. It does not cover advisories published afterwards, unreported or embargoed issues, or Linux distribution package advisories, which track separately packaged versions and were deliberately not queried because WAR Pro installs from PyPI on Windows.

**Authenticity.** PEP 740 Trusted Publishing attestations were retrieved for `jsonschema`, `attrs`, `jsonschema-specifications`, `referencing`, and `rpds-py`, and the attested publisher repositories match the recognised upstream projects. `rfc3339-validator` and `six` predate the attestation mechanism and have no retrievable provenance; that gap is the subject of R12 and is accepted by Product under the installation integrity conditions.

**Still to be captured at install time.** The review baseline fixes versions and licenses. The per-artifact SHA-256 hashes required by Security and Execution Design rule 12 can only be captured when the closure is downloaded on the target platform, and the advisory check must be re-run at that point.

### `date-time` runtime enforcement closure

`jsonschema` registers its `date-time` format checker only when `rfc3339-validator` can be imported. The import is wrapped in `suppress(ImportError)`, so a missing package does not raise: the checker is silently never registered and every `date-time` constraint passes unchecked. The core `jsonschema` distribution does not depend on `rfc3339-validator`; it is reachable only through an extra. Enforcing rule 2 of the Security and Execution Design therefore requires declaring the closure explicitly.

| Package | Pin | Role | License |
| --- | --- | --- | --- |
| `jsonschema` | `==4.26.0` | Schema execution | MIT |
| `rfc3339-validator` | `==0.1.4` | **Required runtime dependency that makes the `date-time` checker actually available.** Without it, `FormatChecker` is constructed successfully but contains no `date-time` checker. | MIT |
| `six` | `==1.17.0` | Transitive runtime dependency of `rfc3339-validator` | MIT |

All three are mandatory runtime dependencies, declared in `[project.dependencies]` by ET-026. None of them is optional or development-only.

#### Extras deliberately not used

| Extra | Decision |
| --- | --- |
| `jsonschema[format]` | **Rejected.** It pulls in `rfc3987`, licensed `GNU GPLv3+`. Introducing a copyleft package into an otherwise MIT-and-PSF runtime is not acceptable, and the extra must not be used as a shortcut to enable `format`. |
| `jsonschema[format-nongpl]` | **Rejected for this pilot.** It is license-safe but adds roughly nine packages covering `email`, `uri`, `duration`, `hostname`, `colour` and pointer formats. The Research Record contract declares exactly one `format` constraint — `date-time` on `created_at` — so the extra's scope is disproportionate to the need. Reconsider only if a future contract requires additional formats. |

#### Supply-chain risk accepted for this closure

- `rfc3339-validator` 0.1.4 was released in 2021 and `six` is a Python 2 compatibility shim. Both predate PyPI Trusted Publishing, and **neither has verifiable modern PEP 740 provenance attestations**, unlike `jsonschema`, `attrs`, `jsonschema-specifications`, `referencing`, and `rpds-py`, for which attestations were retrieved and matched to their upstream repositories.
- OSV and the GitHub Advisory Database returned **no advisories for the corresponding PyPI versions** at review time. Both queries were validated against control packages known to carry advisories, so the result reflects a real query rather than a failed one. **This is not a statement that the packages are risk-free.** It means no advisory is currently recorded in those two databases, for those versions, on the date of review. Advisories published later, unreported issues, and Linux distribution package advisories — which track separately packaged versions and were not queried — are all outside that statement.
- Product accepts this minimal dependency set on the condition that ET-026 installs it with exact pinned versions, hash verification, a single official PyPI source, `--only-binary=:all:`, and a pre-staged Windows CPython 3.11+ wheelhouse.

### Constraints this decision runs into

- The project currently has **zero third-party runtime dependencies**. Only pytest and its transitive packages are installed. Adopting `jsonschema` permanently ends the pure-standard-library property and should be recorded as a deliberate trade.
- **DR-002-G normative statement 4** declares toolchain, package manager, lockfile policy, CI provider, and artifact registry to be `TBD` pending Gate 3 selection. The repository has no lockfile, no requirements file, and no CI configuration. Adopting the first substantive dependency forces a Gate 3 decision that has not been made. This ADR must not be read as making that decision by implication.
- **Offline and reproducible installation.** The test suite currently runs on a fully offline machine. A compiled transitive dependency means new environments need either network access or pre-staged wheels for the target platform. This is a real developer-experience cost and must be accepted explicitly, with the installation procedure recorded.

## Security and Execution Design

Product has accepted the mandatory runtime dependency in principle. The following rules are normative for ET-026 and for any later extension of this decision. They exist because a schema validator is a code path that can otherwise be induced to perform network I/O or to execute caller-supplied rules.

### Format checking

1. `format` assertions SHALL be enabled explicitly through `jsonschema.FormatChecker`. JSON Schema treats `format` as annotation-only by default, so an unconfigured validator would silently ignore every `format` constraint the contracts declare.
2. The `date-time` closure declared under Dependency Governance SHALL be installed. `rfc3339-validator` is what makes the `date-time` checker exist at all, and `six` is its transitive runtime dependency. Enabling `FormatChecker` without them produces a validator that reports success while checking nothing.
3. ET-026 acceptance tests SHALL prove that an invalid `date-time` value fails closed. Concretely, a Research Record whose `created_at` is not a valid RFC 3339 date-time SHALL produce an invalid result, and the test SHALL recompute the canonical `content_hash` first so the failure cannot come from hash mismatch.
4. ET-026 SHALL assert at runtime that the `date-time` checker is registered on the `FormatChecker` in use. If it is absent, validation SHALL fail closed rather than degrade to annotation-only behaviour.
5. `jsonschema[format]` SHALL NOT be used, because it introduces the GPLv3+ package `rfc3987`. `jsonschema[format-nongpl]` SHALL NOT be used for this pilot, because the Research Record contract needs only `date-time` and the extra's dependency surface is disproportionate.

### Schema loading

6. Runtime SHALL load schemas only from known, fixed, in-repository paths resolved relative to the package. The set of loadable schemas is closed and declared in code.
7. Schemas SHALL be read once and reused. Validation SHALL NOT re-read schema files per record and SHALL NOT cache anything outside process memory.
8. A caller SHALL NOT be able to supply, override, inject, or select a schema. There is no schema parameter on any public validation interface.

### Prohibited retrieval behaviour

9. Remote `$ref` resolution is prohibited. HTTP or HTTPS schema retrieval is prohibited. Dynamic or caller-derived schema URIs are prohibited. User-supplied or externally sourced schema documents are prohibited.
10. Validation SHALL produce no network I/O of any kind. This preserves the EDS-RUNTIME-001 prohibition on network calls, which the introduction of a schema library must not erode.
11. ET-026 SHALL demonstrate the absence of network behaviour by the same inspection method its Completion Report already uses for the runtime boundary check.

### Installation integrity

12. ET-026 SHALL install the dependency closure with exact pinned versions, hash verification, a single official PyPI source, and `--only-binary=:all:`, and SHALL record a pre-staged Windows CPython 3.11+ wheelhouse procedure for offline environments. This is the condition under which Product accepted the dependency set.

### First pilot restrictions

13. The first pilot SHALL use the existing `schemas/research/research_record.schema.json` exactly as published. Its content is not modified by ET-026.
14. The first pilot SHALL NOT introduce `$ref`, `$defs` indirection across files, a schema registry, a schema resolver, or schema version negotiation. The Research Record schema is self-contained today and SHALL remain so for the pilot.
15. Any future need for cross-file references, a registry, or version negotiation requires a new architecture decision. It is not authorized by this ADR.

## Pilot Success Criteria

- All 24 constraints in the Research Record schema are enforced at runtime and each is covered by a test.
- No structure rule exists in both the schema and `ResearchValidator`; the change diff demonstrates the removals.
- `FormatChecker` is enabled, the `date-time` closure is installed, and a test proves that an invalid `created_at` date-time fails closed after the canonical hash is recomputed.
- A test asserts that the `date-time` checker is actually registered, so a missing `rfc3339-validator` fails closed instead of silently disabling the check.
- The installed set matches the pinned closure exactly, and neither `jsonschema[format]` nor `jsonschema[format-nongpl]` is used.
- Tests prove that schemas load only from the declared in-repository paths and that no public interface accepts a caller-supplied schema.
- The runtime boundary inspection shows no network capability introduced by validation.
- Every existing test passes, and no test outside the pilot scope is modified.
- No file under `war_pro/data`, `war_pro/evidence`, or `war_pro/presentation` is touched.
- The installed set matches the reviewed ET-026 runtime closure exactly, with per-artifact hashes captured at install time and the advisory check re-run against those versions.
- The pilot's Architecture Impact is recorded honestly as contained rather than `None`, because the decision reassigns where validation rules live.

## Rollback Strategy

The pilot is scoped so that rollback is a single `git revert` plus removal of the dependency declaration. Schema files are unchanged, record formats are unchanged, and no persistent state is produced, so rollback carries no data migration. Schema enforcement must be introduced at a single call site so that disabling it is a one-line change rather than a refactor.

## Risks

| ID | Risk | Severity | Mitigation |
| --- | --- | --- | --- |
| R1 | Schema is stricter than the current implementation, so records that are valid today become invalid | High | Before tightening, prove that every existing fixture already satisfies the schema |
| R2 | The pilot must change assertion strings in a closed ET's tests | High | Requires requirement-change authorization before work starts |
| R3 | A Gate 3 toolchain decision becomes a fait accompli through implementation | High | This ADR is the decision point; implementation may not proceed without acceptance |
| R4 | Compiled transitive dependency complicates offline setup | Medium | Record the installation procedure; option C remains available if this blocks adoption |
| R5 | Schemas themselves contain defects, such as Data-layer files whose `$id` says `0.1` while `schema_version` says `0.2.0` | Medium | The pilot deliberately avoids the Data layer; schema corrections are a separate task |
| R6 | Finding volume grows and makes strict-equality assertions brittle | Low | Finding provenance prefix and coverage test |
| R7 | `format` is annotation-only by default, so an unconfigured validator silently ignores every `format` constraint and creates a false sense of enforcement | High | Mandatory `FormatChecker`; explicit invalid `date-time` acceptance test; fail closed when a checker is unavailable |
| R10 | `jsonschema` imports `rfc3339-validator` under `suppress(ImportError)`, so omitting it disables `date-time` checking silently and the contract appears enforced when it is not | High | `rfc3339-validator` and `six` declared as mandatory runtime dependencies; runtime assertion that the `date-time` checker is registered; acceptance test on an invalid value |
| R11 | Someone enables `format` later by switching to the `jsonschema[format]` extra and pulls GPLv3+ `rfc3987` into an otherwise MIT and PSF runtime | Medium | Extra prohibited by Security and Execution Design rule 5 and by Constraints; closure is pinned explicitly instead |
| R12 | `rfc3339-validator` and `six` are older packages without PEP 740 provenance, so package authenticity cannot be verified the way it can for the other five | Medium | **Accepted by Product** on condition of exact pins, hash verification, single official PyPI source, `--only-binary=:all:`, and a pre-staged wheelhouse |
| R8 | A schema library becomes an unintended network egress path through remote `$ref` or dynamic URIs | High | Closed set of fixed in-repository schema paths; remote retrieval prohibited; no caller-supplied schema; runtime boundary inspection in the Completion Report |
| R9 | An unreviewed package reaches the runtime because the installed set drifts from the reviewed closure | Medium | Closure reviewed and pinned in this ADR; ET-026 installs exactly that set with hashes and `--only-binary=:all:`, so any addition is a visible contract change |

## Constraints and Non-goals

- This ADR does not install, vendor, or configure any package, and `pyproject.toml` must not be modified at ADR stage.
- `jsonschema` must not be introduced as a development-only or optional dependency. Runtime schema execution makes it mandatory wherever `war_pro.research` runs, and declaring it as an extra would misstate the contract.
- ET-024 and ET-025 remain closed. Their contracts, schemas, and public interfaces are unchanged by this ADR.
- The second pilot on the Aggregation contract is intended but not authorized here.
- The five legacy schemas at `schemas/*.json` are read by no module and no test; their continued validity is a separate question and is out of scope.
- The Data, Evidence, and Presentation schemas are out of scope.
- D5, the proposal to carry Aggregation non-action provenance flags into the Research Record, is unrelated and remains unauthorized.
- No AI, LLM, analysis, inference, summary, recommendation, decision, scoring, ranking, fusion, conflict resolution, trust decision, search, repository, scheduler, database, cache, network, or I/O capability is created or authorized.
- No general-purpose validation framework, schema registry, schema resolver, or schema version negotiation is authorized.
- No remote `$ref` resolution, HTTP schema retrieval, dynamic schema URI, or caller-supplied schema is authorized, now or by later extension of this pilot.
- Neither `jsonschema[format]` nor `jsonschema[format-nongpl]` is authorized. Only the pinned `date-time` closure is.
- The Research Record schema content is not modified by ET-026; the pilot consumes it exactly as published.

## Acceptance Criteria

- Product and Architecture Review record an explicit decision on option A versus option B.
- ~~Product explicitly accepts or rejects a new mandatory runtime dependency.~~ **Met.** Product has accepted the mandatory runtime dependency and the minimal `date-time` format dependency set, subject to the installation integrity conditions recorded above.
- The `[project.dependencies]` declaration target for ET-026 is recorded, with `pyproject.toml` still unmodified at ADR stage.
- ~~The transitive license and security review is completed against pinned versions and recorded.~~ **Met.** The reviewed ET-026 runtime closure records all eight packages with exact pins, licenses, and advisory status.
- The relationship to the deferred Gate 3 toolchain decision is explicitly resolved rather than assumed.
- The responsibility boundary in this ADR is accepted as normative for future contract work.
- The Security and Execution Design rules are accepted as normative for ET-026 and for any later extension.

## Decision Record

| Field | Value |
| --- | --- |
| Status | **Accepted** |
| Date | 2026-07-22 |
| Decided by | Product Owner and Architecture Review |

### What was decided

1. **Product accepted the mandatory runtime dependency.** `jsonschema` is adopted as a mandatory runtime dependency declared in `[project.dependencies]`, not as a development-only or optional extra, together with the minimal `date-time` format dependency set.
2. **Architecture Review approved the exact eight-package ET-026 runtime closure** recorded under Reviewed ET-026 runtime closure: `jsonschema==4.26.0`, `attrs==26.1.0`, `jsonschema-specifications==2025.9.1`, `referencing==0.37.0`, `rpds-py==2026.6.3`, `typing-extensions==4.16.0`, `rfc3339-validator==0.1.4`, and `six==1.17.0`. That set is the approved baseline. Any package added to, removed from, or re-pinned within it is a change to this ADR and requires a new decision.
3. **The responsibility boundary, the Security and Execution Design rules, and the installation integrity conditions are accepted as normative** for ET-026 and for any later extension of this decision.

### What was not decided

1. **Acceptance is not implementation authorization.** No code, test, schema, or manifest may be changed on the strength of this ADR alone. `pyproject.toml` remains unmodified and no package may be installed until an authorized Engineering Task exists.
2. **ET-026 still requires requirement-change authorization before it may be created.** The pilot modifies artifacts of the closed ET-025, so the process in `spec/governance/requirement-change-process.md` applies and must complete first.
3. The second pilot on the Aggregation contract remains unauthorized, as do all non-goals listed under Constraints and Non-goals.

## Next Steps

1. ~~Product and Architecture Review decide on this ADR.~~ **Done, 2026-07-22: Accepted.**
2. Obtain requirement-change authorization to modify artifacts of the closed ET-025, per `spec/governance/requirement-change-process.md`. No implementation may begin before this is granted.
3. Only then create ET-026 and IR-021 with their specifications and architecture impact assessment.
4. Evaluate a second pilot on the Aggregation contract after ET-026 closes.

## Traceability

| Requirement | ADR response |
| --- | --- |
| REQ-00036 | Declared, reviewable dependency governance record |
| REQ-00045 | Alternatives considered and impact analysis |
| REQ-00048 | Acceptance criteria |
| REQ-11606 | Aggregation contract validation boundary, second pilot only |
| REQ-11706 | Research contract validation boundary, first pilot |
| EDS-VAL-001 | Removes the prohibited second interpretation of the same contract |
| EDS-RUNTIME-001 | Security and Execution Design keeps the network-call prohibition intact after a schema library is introduced |
| DR-002-G | Records the unresolved Gate 3 toolchain constraint rather than silently resolving it |

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 0.1-proposed | 2026-07-21 | Initial proposal following the IR-019 and IR-020 drift findings. |
| 0.2-proposed | 2026-07-21 | Corrected the dependency classification to mandatory runtime with a `[project.dependencies]` target. |
| 0.3-proposed | 2026-07-21 | Added Security and Execution Design, the `jsonschema>=4.26,<5` baseline and direct transitive dependencies, and the partial license and security review status. Status remains `Proposed`. |
| 0.4-proposed | 2026-07-21 | Recorded the Product acceptance, the `date-time` enforcement closure (`jsonschema==4.26.0`, `rfc3339-validator==0.1.4`, `six==1.17.0`), the rejection of both `format` extras, the accepted supply-chain risk, the installation integrity rule, `typing-extensions` in the transitive set, and risks R10 to R12. Architecture approval still outstanding, so status remains `Proposed`. |
| 0.5-proposed | 2026-07-21 | Recorded the reviewed ET-026 runtime closure of eight packages as the Architecture Review baseline, closed the license and advisory review against it, and reduced the outstanding item to Architecture Review of this revision. Status remains `Proposed`. |
| 1.0-accepted | 2026-07-22 | Accepted by Product Owner and Architecture Review. Added the Decision Record: mandatory runtime dependency accepted, the eight-package ET-026 runtime closure approved as the baseline, and acceptance explicitly separated from ET-026 implementation authorization, which still requires requirement-change approval. |
| 1.0.1-accepted | 2026-07-22 | **Erratum, factual correction only.** The reviewed closure row for `rpds-py==2026.6.3` incorrectly stated that the release publishes no sdist. It does: `rpds_py-2026.6.3.tar.gz`, verified against official PyPI during ET-026 S1 on 2026-07-22 and recorded in `docs/et-026-s1-supply-chain-and-wheelhouse-record.md`. The row now states that an sdist exists, that installing from source would require a Rust and MSVC toolchain, that `--only-binary=:all:` is a necessary fail-closed control against selecting it, and that a platform without a compatible wheel must fail rather than fall back to a source build. **Nothing else changed.** The `Accepted` status, the deciders, the eight-package closure, every pin, every license, the Product risk acceptance, the `[project.dependencies]` target, and every Security and Execution Design rule are unchanged. The Windows CPython 3.11+ wheel conclusion is unchanged. |
