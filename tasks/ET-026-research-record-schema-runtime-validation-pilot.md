# ET-026 — Research Record JSON Schema Runtime Validation Pilot

| Metadata | Value |
|---|---|
| Task | ET-026 |
| Status | **Closed — IR-021 approved** |
| Governing standard | EDS-001 |
| Governing decision | ADR-0008, Accepted 2026-07-22, commit `ae69bfe` |
| Requirement authorization | RCR-001, Approved 2026-07-22, commit `4fb204d` |
| Related requirements | REQ-11801 through REQ-11808 |
| Review | IR-021 |
| Architecture impact | Low and contained — see `ET-026-architecture-impact-assessment.md` |
| Backward compatibility | Maintained |

**S1 through S8 are complete. Architecture / Implementation Review approved IR-021 unconditionally on 2026-07-22, and ET-026 is closed.** The approved closure is declared in `pyproject.toml` and installed in `.venv`; the Research Record schema is loaded once from a fixed in-repository path; a single pre-configured validator has `FormatChecker` attached with `date-time` proven registered and fails closed at import if it is not; `ResearchValidator.validate()` executes that validator and routes violations into `findings` as sorted `schema:` entries; and every Python structure check the schema already enforces has been removed, along with the field whitelists behind them. **Python now holds only rules the schema cannot express**: both REQ-11803 checks, canonical hash recomputation, validation-evidence semantics, and retention multisets. Files under `schemas/` are unchanged. All 24 schema constraints are covered by tests. See `tasks/ET-026-completion-report.md` for the consolidated evidence record and `tasks/IR-021-et-026-research-record-schema-runtime-validation-pilot.md` for the reviewer's Decision Record. The closure decision was issued by Architecture / Implementation Review, not self-declared by the ET-026 implementer.

## Background

The Research Record contract currently has two independent interpretations: the published JSON Schema and the hand-written Python validator. EDS-VAL-001 prohibits exactly that, requiring validation to consume existing authoritative rules and not to create a second interpretation of the same contract.

Two review cycles established the cost. IR-019 returned ET-024 and IR-020 returned ET-025, both because the hand-written validator accepted records the schema already prohibited. Both were repaired by hand, and residual unenforced constraints remained in both contracts afterwards.

ADR-0008 decided that JSON Schema becomes the executable source of truth for contract structure, approved the eight-package runtime closure, and required a requirement-change step before implementation. RCR-001 supplied that step and created REQ-11801 through REQ-11808.

## Objective

Make the published Research Record JSON Schema executable at runtime for the Research Record contract only, and reduce `ResearchValidator` to the semantic rules that JSON Schema cannot express, without changing any contract, schema content, record shape, or public interface.

## Architecture Boundary

**Allowed:** `war_pro/research/foundation.py`; `tests/test_research_foundation.py`; `pyproject.toml` dependency declaration; ET-026 and IR-021 governance documents; the installation and wheelhouse procedure record; traceability updates for REQ-11801 through REQ-11808.

**Forbidden:** ET-024 and the Aggregation contract; the second pilot; any file under `schemas/`; the v1.0 frozen path `war_pro/data`, `war_pro/evidence`, `war_pro/presentation` and their schemas and tests; D5; CI configuration; lockfile policy; DOC-004 backfill of REQ-116xx and REQ-117xx; ET-025 legacy metadata text; any AI, analysis, inference, summary, recommendation, decision, scoring, ranking, fusion, conflict resolution, trust decision, search, repository, scheduler, database, cache, or network capability; any general-purpose validation framework, schema registry, schema resolver, or schema version negotiation.

## Required Work

All stages are **NOT STARTED**. Stages are ordered; a later stage must not begin before its predecessor is complete and reviewable.

### S1 — Dependency and supply-chain verification, Windows wheelhouse design — **COMPLETED 2026-07-22**

| Field | Value |
|---|---|
| Scope | Re-verify the eight-package closure at its approved pins; capture per-artifact SHA-256; design and document the offline wheelhouse procedure. |
| Deliverable | A pinned install record with hashes, and a written wheelhouse procedure for Windows CPython 3.11+. |
| Acceptance | Closure matches ADR-0008 exactly; hashes captured on the target platform; OSV and GitHub Advisory re-checked at the pinned versions and the result recorded, without describing an empty result as zero risk; the `rpds-py` Windows wheel for the target interpreter is confirmed to exist. |
| Prohibited | Adding, removing, or re-pinning any package; using the `format` or `format-nongpl` extra; deciding lockfile policy; creating CI. |
| **Evidence** | `docs/et-026-s1-supply-chain-and-wheelhouse-record.md`, verified 2026-07-22 from official PyPI, the PyPI Integrity API, OSV, and the GitHub Advisory Database. |
| **Outcome** | **PASS with recorded limitations.** The eight-package closure matches ADR-0008 exactly; nothing was added, removed, or re-pinned. Licenses are seven MIT and one PSF-2.0, with no copyleft. The closure is self-consistent: every declared runtime dependency resolves inside it. Windows wheels exist for CPython 3.11 through 3.15 on `win_amd64`, `win32`, and `win_arm64`; the current target CPython 3.14.2 AMD64 is served by `rpds_py-2026.6.3-cp314-cp314-win_amd64.whl`, so no local Rust or MSVC toolchain is required. OSV and the GitHub Advisory Database returned no advisory for any pinned version, validated against control packages; that result is explicitly **not** recorded as zero risk. Six of eight artifacts carry PEP 740 provenance matching their upstream repositories; `rfc3339-validator` and `six` have none, which remains an accepted risk under ADR-0008 R12. Both `format` extras are confirmed prohibited. The wheelhouse procedure is **designed and unexecuted**. |
| **Limitations** | Hashes were read from PyPI metadata rather than computed from downloaded bytes, because S1 prohibits downloading; byte-level confirmation is an S2 step. The advisory result is a 2026-07-22 snapshot and must be re-run before installation. Package source code was not audited. Full detail in section 7 of the evidence record. |
| **Finding, resolved** | ADR-0008 stated that the `rpds-py` release publishes no sdist. That was incorrect: `rpds_py-2026.6.3.tar.gz` exists on PyPI. A **separately authorized narrow factual erratum** was applied to ADR-0008 on 2026-07-22, revision `1.0.1-accepted`: the closure row now records that an sdist exists, that installing from source would require a Rust and MSVC toolchain, that `--only-binary=:all:` is a necessary fail-closed control against selecting it, and that a platform without a compatible wheel must fail rather than fall back to a source build. The erratum changed no closure member, pin, license, risk acceptance, or Security and Execution Design rule, and the Windows CPython 3.11+ wheel conclusion is unchanged. **It grants no authorization for S2 or any later stage.** |
| **Executed** | Nothing. No package was downloaded, installed, vendored, or built; no wheelhouse was created; `.venv`, `pyproject.toml`, code, tests, and schemas are unchanged. |

### S2 — Manifest change and installation — **COMPLETED 2026-07-22**

| Field | Value |
|---|---|
| Scope | Declare `[project.dependencies]` in `pyproject.toml` with the exact eight-package closure, and install it. |
| Deliverable | Updated manifest; a reproducible install performed from a single official PyPI source. |
| Acceptance | Installation uses exact pins, `--require-hashes`, one official index, and `--only-binary=:all:`; the resulting environment contains exactly the closure plus the pre-existing test tooling; `requires-python` remains `>=3.11`. |
| Prohibited | Extras; extra index URLs; source builds; vendoring; lockfile creation as policy. |
| **Evidence** | `docs/et-026-s2-manifest-and-wheelhouse-install-record.md` |
| **Pre-change gate** | Advisory re-check on 2026-07-22 returned zero for all eight pins on both OSV and the GitHub Advisory Database, validated against control packages. All twelve required artifacts re-read from official PyPI matched the S1 hashes exactly, none yanked, and the declared dependency graph was unchanged. No drift, so S2 proceeded. |
| **Outcome** | **PASS.** `pyproject.toml` declares `[project.dependencies]` as exactly the eight approved packages at their approved pins, with the `typing-extensions` marker preserved; `requires-python` unchanged at `>=3.11`. A hash-pinned `requirements-et026.txt` was created at the repository root, the project having no prior requirements convention. A `wheelhouse/` of **12 wheels, 1,367,369 bytes, zero source distributions** was built for `win_amd64` across CPython 3.11 to 3.15, every file byte-level SHA-256 verified against the S1 record with zero mismatches. Offline install via `--no-index --find-links wheelhouse --require-hashes` returned exit 0 and selected `rpds_py-2026.6.3-cp314-cp314-win_amd64.whl`, matching interpreter 3.14.2 AMD64. `pip check` reports no broken requirements. The environment holds 14 packages: 7 applicable closure members plus the 7 pre-existing test tooling packages, with **zero extras and zero missing**. `typing-extensions` is correctly absent on 3.14 by its marker. Neither `format` extra was used. `pytest -q` passes at **116**. |
| **Finding** | pip evaluates environment markers against the **running** interpreter, not `--python-version`, so `typing-extensions` was skipped in all five download runs and the wheelhouse would have been incomplete for the 3.11 and 3.12 targets. Resolved by a separate download using the **same** controls — exact pin, `--require-hashes`, `--only-binary=:all:`, single official index — with a marker-free temporary requirements file held outside the repository and deleted afterwards. **No control was relaxed.** Rebuilding on a 3.13+ host requires repeating that invocation. |
| **Git artifacts** | `requirements-et026.txt` is **version controlled** as the S2 reproducible install artifact; it is hash-pinned and auditable, and it is **not** a lockfile policy, which remains `TBD` under DR-002-G. `wheelhouse/` is an **untracked local binary artifact**, never staged and never committed, since it is fully reconstructible from `requirements-et026.txt` and official PyPI. `.gitignore` was **not** modified, so `wheelhouse/` stays visible in `git status` rather than being silently hidden. |
| **Not done** | No module, test, or schema was modified. No `FormatChecker` was wired into any validator. S3 through S8 remain unauthorized. |

### S3 — Fixed local schema loading — **COMPLETED 2026-07-22**

| Field | Value |
|---|---|
| Scope | Load `schemas/research/research_record.schema.json` from a closed set of fixed in-repository paths resolved relative to the package. |
| Deliverable | A single, centralized schema-loading and validation call site. |
| Acceptance | The loadable set is closed and declared in code; the schema is read once and reused; no public interface accepts a schema parameter; no caller can supply, override, inject, or select a schema; disabling schema execution is a one-line change. |
| Prohibited | Remote `$ref` resolution; HTTP or HTTPS retrieval; dynamic or caller-derived URIs; externally sourced schema documents; re-reading the schema per record; caching outside process memory. |
| **Files changed** | `war_pro/research/foundation.py`, `tests/test_research_foundation.py` |
| **Design** | `_SCHEMA_DIRECTORY = Path(__file__).resolve().parents[2] / "schemas" / "research"` derives the location from this module's own file, so it does not depend on the working directory, an environment variable, a configuration file, or any caller input. `_SCHEMA_PATHS` is a `MappingProxyType` holding exactly one entry, `research_record`, making the loadable set closed, readable in code, and immutable at runtime. `_RESEARCH_RECORD_SCHEMA` is parsed **once at module import** and returned by the private accessor `_research_record_schema()`, which is the single attachment point where S4 will enable `FormatChecker` and S5 will let structural results reach `findings`. |
| **Outcome** | **PASS.** The schema resolves to the one in-repository file and is loaded once; repeated access returns the identical object. `validate()` **does not call the accessor**, proven by a test that replaces it with a function that raises and still observes a `valid` result. `jsonschema` is **not imported** by the module and appears in no attribute, so no schema execution is reachable. Validation outcomes are byte-for-byte unchanged. |
| **Boundary** | No registry, resolver, version negotiation, dynamic URI, remote `$ref`, HTTP or HTTPS retrieval, or network I/O. No per-record re-read and no cache outside process memory. Schema content, data contract, Builder, public interfaces, and the `status` / `validation_version` / `findings` report shape are all unchanged. |
| **Tests** | 6 added: closed path set derived from the package and immutable; single load with identical reuse; zero schema file reads during validation and building; no public interface exposes a schema parameter and `war_pro.research.__all__` is unchanged; the accessor is never called during validation; validation outcomes unchanged. Focused file **17 passed**, full regression **122 passed** (116 pre-existing plus 6 new). |
| **Not done** | `FormatChecker` not enabled, `date-time` not checked, `jsonschema.validate` and `iter_errors` never called, no structural result reaches `findings`. S4 through S8 remain unauthorized. |

### S4 — FormatChecker and `date-time` fail-closed — **COMPLETED 2026-07-22**

| Field | Value |
|---|---|
| Scope | Enable `jsonschema.FormatChecker` explicitly and guarantee the `date-time` checker is genuinely active. |
| Deliverable | Format enforcement wired into the S3 call site, with a runtime assertion that the `date-time` checker is registered. |
| Acceptance | An invalid `created_at` fails closed; if the `date-time` checker is not registered, validation fails closed rather than degrading to annotation-only behaviour. |
| Prohibited | Relying on default `format` behaviour, which is annotation-only; substituting an extra for the pinned `rfc3339-validator`. |
| **Files changed** | `war_pro/research/foundation.py`, `tests/test_research_foundation.py` |
| **Design** | `_REQUIRED_FORMAT_CHECKERS = ("date-time",)` names the checkers the contract depends on. `_build_schema_validator()` instantiates `jsonschema.FormatChecker()`, asserts every required checker is present in `format_checker.checkers`, and **raises `ContractError` naming the missing checkers and `rfc3339-validator` if any is absent** — the assertion happens before the validator is constructed, so a degraded validator can never exist. It then builds `validator_for(schema)(schema, format_checker=format_checker)` from the already-loaded S3 schema object, reading no file and selecting no schema. `_RESEARCH_RECORD_SCHEMA_VALIDATOR` holds the single instance, built once at import. |
| **Outcome** | **PASS.** The validator is `Draft202012Validator` with a `FormatChecker` attached carrying **9 registered formats including `date-time`**, bound to the identical schema object returned by `_research_record_schema()`. A valid record produces zero `iter_errors`; a record whose `created_at` is `not-a-timestamp` produces a `format` error at path `created_at`, proven after recomputing the canonical hash. Simulating a checker registry without `date-time` makes `_build_schema_validator()` raise `ContractError`. The schema contains no `$ref` or `$defs`, so no resolver, registry, dynamic URI, or network path is reachable. |
| **Boundary** | `_RESEARCH_RECORD_SCHEMA_VALIDATOR` is referenced at exactly **one line in the module — its own assignment**. An AST scan of `ResearchValidator.validate()` lists 18 calls, **none** touching the schema validator, `_research_record_schema`, `iter_errors`, `is_valid`, `FormatChecker`, or `validator_for`, and **no schema-related name** appears anywhere in that method. `iter_errors` is used only in tests. No schema result reaches `findings`. Schema content, Builder, public interfaces, and the `status` / `validation_version` / `findings` report shape are unchanged. |
| **Tests** | 6 added: `FormatChecker` attached with `date-time` registered and bound to the fixed schema; valid `created_at` accepted; invalid `created_at` rejected with a `format` error at the right path; fail-closed `ContractError` when the `date-time` checker is missing; the validator is never rebuilt during validation or building; `validate()` still returns the same `valid` result and empty `findings` even when the schema validator is replaced by an object that raises on any attribute access, **including for a record whose `created_at` is invalid**. Focused file **23 passed**, full regression **128 passed** (122 plus 6). |
| **Not done** | `ResearchValidator.validate()` does not execute the schema, and no structural or format error reaches `findings`. Removing superseded Python structure checks is S6. S5 through S8 remain unauthorized. |

### S5 — Structure to schema, semantics retained in Python — **COMPLETED 2026-07-22**

| Field | Value |
|---|---|
| Scope | Establish the split defined by REQ-11801 through REQ-11803. |
| Deliverable | `ResearchValidator` executing the schema for structure and retaining semantic rules. |
| Acceptance | Python retains: multiset correspondence of `citation_references`, `coverage_declarations`, `gap_declarations`, and `source_registry_references` to `knowledge_references`; canonical `content_hash` recomputation; `aggregation_validation_status` exactly `valid`; constituent multiset and each `overall_status` exactly `valid`; **the semantic-version form of `aggregation_reference.version` and the non-empty form of `aggregation_reference.aggregation_id`, which REQ-11803 requires because the published schema does not constrain them**; fail-closed behaviour. |
| Prohibited | Modifying the schema to absorb the two REQ-11803 checks; changing the `status`, `validation_version`, and `findings` shape of the validation report. |
| **Files changed** | `war_pro/research/foundation.py`, `tests/test_research_foundation.py` |
| **Design** | `ResearchValidator.validate()` now calls `_schema_findings(research_record)`, which runs `_RESEARCH_RECORD_SCHEMA_VALIDATOR.iter_errors()` — the single module-level validator built in S4 from the fixed S3 schema. Each error becomes `schema:{path}: {keyword}`, where `path` renders the instance location (`created_at`, `provenance.analysis_performed`, `knowledge_references[0].knowledge_id`, or `<root>` when empty) and `keyword` is the JSON Schema keyword that rejected it. The text is built from structural facts only, never from library message wording, so it stays stable across `jsonschema` versions. |
| **Ordering** | `_schema_findings` returns `sorted(set(...))`, so duplicates collapse and the order never depends on the validator's iteration order; `validate()` then applies its existing `tuple(sorted(findings))`. Determinism is asserted by running the same record five times and comparing. |
| **Outcome** | **PASS.** A valid record stays `valid` with empty `findings`. `created_at = "not-a-timestamp"` yields `schema:created_at: format` and `invalid`. Non-format violations yield `schema:research_id: pattern`, `schema:metadata: type`, and `schema:<root>: additionalProperties`. Every tampering test recomputes the canonical hash first and asserts no `content_hash` finding, so interception is proven to come from the schema rather than hash mismatch. The `status` / `validation_version` / `findings` shape is unchanged. |
| **Net new enforcement** | `research_id` pattern and `metadata` type had **no Python equivalent** before S5 and are now enforced, which is the drift the pilot exists to close. |
| **REQ-11803 preserved** | Setting `aggregation_reference.version = "v1"` and `aggregation_reference.aggregation_id = "   "` produces both Python findings while the schema reports **zero** findings, because the published schema constrains neither. This is direct evidence that the two checks must stay in Python and that S6 must not remove them. |
| **Tests** | 6 added and 1 replaced. Added: valid record unchanged; invalid `date-time` produces a schema format finding; three non-format schema violations produce schema findings; REQ-11803 checks remain Python-only and effective; the validator is executed exactly three times for three `validate()` calls with **zero** file reads and **zero** rebuilds; findings are sorted and reproducible across five runs. **Replaced:** `test_s4_validation_still_does_not_execute_the_schema` asserted the S4 boundary that S5 is authorized to cross, so it was superseded by `test_s5_valid_record_stays_valid_and_raises_no_schema_finding` and the execution-proof test. Focused file **28 passed**, full regression **133 passed** (128 plus 6 added minus 1 replaced). |
| **Not done** | No Python check was removed, relaxed, rewritten, or replaced by the schema. Duplicate coverage between the schema and Python is expected at this point and its removal is S6. S6 through S8 remain unauthorized. |

### S6 — Remove superseded Python structure checks — **COMPLETED 2026-07-22**

| Field | Value |
|---|---|
| Scope | Delete the Python checks that the schema now performs, so no structure rule has two interpretations. |
| Deliverable | A diff demonstrating each removal. |
| Acceptance | No structure rule is enforced in both places; every removal is matched to the schema constraint that replaces it; the two REQ-11803 checks are demonstrably **not** removed. |
| Prohibited | Leaving a duplicated check in place "for safety"; removing a check with no schema equivalent. |
| **Files changed** | `war_pro/research/foundation.py`, `tests/test_research_foundation.py` |

#### Equivalence evidence gathered before any removal

| Fact | Result |
|---|---|
| Schema root `required` set vs the former `_CONTRACT_FIELDS` | Identical, 15 entries each |
| Schema `version` pattern vs Python `_SEMVER` | Byte-identical pattern strings |
| Schema `content_hash` pattern vs the former `_HASH` | Byte-identical, at both root and `aggregation_reference` |
| Schema `const` values vs Python constants | `contract_version`, `status`, `aggregation_reference.contract_version` all match exactly |
| Schema `const: false` vs Python `is not False` | **Agreed on all nine probed values**: `True`, `0`, `1`, `"false"`, `"False"`, `None`, `[]`, `{}`, and a missing key |
| Schema constraints on `aggregation_reference.version` | **`type: string` only, no `pattern`** |
| Schema constraints on `aggregation_reference.aggregation_id` | **`type: string` only, no length or emptiness rule** |
| Schema constraints inside `validation_evidence` | **`type: object` plus three `required` members only; no member types or values** |

#### Removal matrix

Structure is the schema's responsibility. A rule is retained in Python only when the published schema cannot express it. Coarser schema wording is **not** a reason to keep a Python structure rule.

| # | Python check | Schema pointer and keyword | Decision | Reason | Test |
|---|---|---|---|---|---|
| 1 | `contract_version: incompatible` | `/properties/contract_version` `const` | **Removed** | Same constant | `test_s6_removed_root_checks_are_still_rejected_by_the_schema[contract_version]` |
| 2 | `status: must be validated` | `/properties/status` `const` | **Removed** | Same constant | `...[status]` |
| 3 | `version: must be semantic version` | `/properties/version` `type` + `pattern` | **Removed** | Pattern strings byte-identical | `...[version]` |
| 4 | `content_hash: must be a SHA-256 hexadecimal hash` | `/properties/content_hash` `type` + `pattern` | **Removed** | Pattern byte-identical. Also never independently observable: a malformed hash cannot be canonically correct | `test_s6_removed_content_hash_format_check_is_still_rejected_by_the_schema` |
| 5 | `knowledge_references: requires at least two records` | `/properties/knowledge_references` `type` + `minItems` | **Removed** | Same rule | `test_s6_removed_knowledge_references_check_is_still_rejected_by_the_schema` |
| 6 | `provenance: must declare reference_provenance_only` | `/properties/provenance` `type`, `.../research_mode` `const` | **Removed** | Same constant | `test_s6_removed_provenance_checks_are_still_rejected_by_the_schema` |
| 7 | `provenance: forbidden research intelligence action declared` | Five `const: false` | **Removed** | Identical on nine values. The Python check was an `elif`, so it was in fact **looser** | same, plus `test_s6_schema_const_rejects_falsey_lookalikes_the_removed_python_check_caught` |
| 8 | `aggregation_reference.contract_version: incompatible` | `.../contract_version` `const` | **Removed** | Same constant | `test_s6_removed_aggregation_reference_checks_are_still_rejected_by_the_schema` |
| 9 | `aggregation_reference.content_hash: invalid` | `.../content_hash` `type` + `pattern` | **Removed** | Pattern byte-identical | same as 8 |
| 10 | Per-field `"{field}: required"` loop, and the `_CONTRACT_FIELDS` whitelist behind it | `/required` | **Removed** | The schema enforces presence. `schema:<root>: required` is a coarser message for the same rule, which is not grounds for a second implementation | `test_s6_missing_required_fields_are_enforced_only_by_the_schema` |
| 11 | Per-field `"{field}: is not a Research Record field"` | `additionalProperties: false` | **Removed** | Same rule; the whitelist it depended on is gone | `test_s6_no_python_required_or_unknown_field_structure_findings_remain` |
| 12 | `validation_evidence.<field>: required` for three fields, and `_VALIDATION_EVIDENCE_FIELDS` | `/properties/validation_evidence/required` | **Removed** | Same rule | `test_validator_rejects_missing_or_mismatched_constituent_validation_evidence` |
| 13 | `aggregation_reference: must be an object`, `validation_evidence: must be an object` | corresponding `type: object` | **Removed** | The guards now return no findings and simply skip the semantic checks, leaving the shape report to the schema | `test_s6_mapping_guards_do_not_emit_duplicate_structure_findings` |
| 14 | `aggregation_reference.version: must be semantic version` | none | **Retained — REQ-11803** | Schema declares `type: string` with **no pattern** | `test_s6_req_11803_checks_are_retained_and_not_replaced_by_the_schema` |
| 15 | `aggregation_reference.aggregation_id: required` when blank | none | **Retained — REQ-11803** | Schema declares `type: string` only, so `""` and `"   "` satisfy it | same as 14 |
| 16 | Canonical `content_hash` recomputation | none | **Retained** | Not expressible in JSON Schema | `test_s6_canonical_hash_remains_an_independent_python_protection` |
| 17 | `validation_evidence.aggregation_validation_status: must be valid` | none | **Retained** | Schema constrains no member values | `test_s6_retained_semantic_checks_still_fire_without_schema_help` |
| 18 | `constituent_validation` array shape, multiset match, per-constituent `overall_status` | none | **Retained** | Schema constrains no member types or values inside `validation_evidence` | existing evidence tests |
| 19 | `_retention_findings` multiset correspondence for four collections | only `minItems: 2` exists | **Retained** | Schema cannot express correspondence between collections | `test_s6_retained_semantic_checks_still_fire_without_schema_help` |

| Field | Value |
|---|---|
| **Removed** | 13 checks, plus the `_CONTRACT_FIELDS` and `_VALIDATION_EVIDENCE_FIELDS` whitelists, the dead `_HASH` constant, and the now-unused `AGGREGATION_CONTRACT_VERSION` import. No field whitelist and no second `required` or `additionalProperties` implementation remains in the module. |
| **Retained** | 6 groups, every one of them a rule the published schema does not express: both REQ-11803 checks, canonical hash recomputation, upstream validation-evidence status and constituent semantics, and retention multisets. |
| **Outcome** | **PASS.** Every removed check is proven still rejected by the schema and its old Python finding proven absent. Valid fixtures still validate from both `ResearchValidator` and `ResearchBuilder`. REQ-11803 and every retained semantic check fire with **zero** schema findings, proving the schema does not cover them. Canonical hash remains an independent Python protection. |
| **Tests** | 16 added and 4 updated. Focused file **44 passed**, full regression **149 passed**. |
| **Not done** | No schema, record shape, Builder, public interface, report shape, schema finding format, or ordering rule was changed. S7 and S8 remain unauthorized. |

### S7 — Tests — **COMPLETED 2026-07-22**

| Field | Value |
|---|---|
| Scope | Positive, negative, format, retrieval-prohibition, and regression coverage. |
| Deliverable | Extended `tests/test_research_foundation.py`. |
| Acceptance | A valid record still validates; every one of the schema's 24 constraints can be triggered to produce an invalid result; tampered records recompute the canonical `content_hash` first and assert no `content_hash` finding; an invalid `date-time` fails closed and the `date-time` checker registration is asserted; tests prove schemas load only from the declared paths and that no interface accepts a caller-supplied schema; the absence of network behaviour is demonstrated by the same inspection method the Completion Report uses for the runtime boundary check; the existing **116** regression tests pass, with new tests counted separately. |
| Prohibited | Asserting only that valid input passes; relying on hash mismatch to prove a contract violation. |
| **Files changed** | `tests/test_research_foundation.py` only. No production code was changed: `war_pro/research/foundation.py` is untouched. |

#### Deriving "24"

The schema declares 41 individual keyword occurrences capable of independently raising a `jsonschema` `ValidationError` (`type`, `additionalProperties`, `required`, `const`, `pattern`, `minItems`, `format`, enumerated programmatically by walking `schemas/research/research_record.schema.json`). Of those, 17 are bare `type` declarations that gate a more specific keyword already present on the same schema node (e.g. `content_hash` carries both `type` and `pattern`; a non-string value is rejected by `type` without ever reaching `pattern`, and the reverse never happens for a correctly-typed value). Excluding those 17 leaves exactly **24** structural and format constraints, each independently triggerable without a `type` violation masking it. This matches the Acceptance criterion above.

#### S7 coverage matrix (24/24)

| # | Schema JSON Pointer | Keyword | Trigger | Expected finding | Test |
|---|---|---|---|---|---|
| 1 | `/` | `additionalProperties` | Add an undeclared top-level field | `schema:<root>: additionalProperties` | `test_validator_rejects_undeclared_top_level_runtime_fields`, `test_s5_non_format_schema_violations_produce_schema_findings`, `test_s5_schema_findings_are_sorted_and_reproducible` |
| 2 | `/` | `required` | Delete a required root field (`metadata`, `validation_evidence`, `provenance`, `research_id`) | `schema:<root>: required` | `test_s6_missing_required_fields_are_enforced_only_by_the_schema` |
| 3 | `/properties/research_id` | `pattern` | Set `research_id` to a non-matching string | `schema:research_id: pattern` | `test_s5_non_format_schema_violations_produce_schema_findings` |
| 4 | `/properties/version` | `pattern` | Set `version` to `"v1"` | `schema:version: pattern` | `test_s6_removed_root_checks_are_still_rejected_by_the_schema[version]` |
| 5 | `/properties/status` | `const` | Set `status` to `"draft"` | `schema:status: const` | `test_s6_removed_root_checks_are_still_rejected_by_the_schema[status]` |
| 6 | `/properties/created_at` | `format` | Set `created_at` to `"not-a-timestamp"` | `schema:created_at: format` | `test_s5_invalid_date_time_produces_a_schema_format_finding`, `test_s4_schema_validator_rejects_an_invalid_created_at`, positive path via `test_s4_schema_validator_accepts_a_valid_created_at` |
| 7 | `/properties/contract_version` | `const` | Set `contract_version` to `"war-pro/other/1.0"` | `schema:contract_version: const` | `test_s6_removed_root_checks_are_still_rejected_by_the_schema[contract_version]` |
| 8 | `/properties/content_hash` | `pattern` | Set `content_hash` to `"not-a-hash"` | `schema:content_hash: pattern` | `test_s6_removed_content_hash_format_check_is_still_rejected_by_the_schema` (formal path, co-occurs with the canonical-hash finding); `test_s7_content_hash_pattern_is_independently_provable_at_the_schema_validator_level` (isolated proof — see exception note below) |
| 9 | `/properties/aggregation_reference` | `required` | Delete `aggregation_reference.aggregation_id` | `schema:aggregation_reference: required` | `test_validator_rejects_an_incomplete_aggregation_reference` (assertion added in S7) |
| 10 | `/properties/aggregation_reference/properties/contract_version` | `const` | Set `aggregation_reference.contract_version` to `"war-pro/other/1.0"` | `schema:aggregation_reference.contract_version: const` | `test_s6_removed_aggregation_reference_checks_are_still_rejected_by_the_schema` |
| 11 | `/properties/aggregation_reference/properties/content_hash` | `pattern` | Set `aggregation_reference.content_hash` to `"not-a-hash"` | `schema:aggregation_reference.content_hash: pattern` | `test_s6_removed_aggregation_reference_checks_are_still_rejected_by_the_schema` |
| 12 | `/properties/knowledge_references` | `minItems` | Shrink `knowledge_references` to 1 item | `schema:knowledge_references: minItems` | `test_s6_removed_knowledge_references_check_is_still_rejected_by_the_schema` |
| 13 | `/properties/citation_references` | `minItems` | Shrink `citation_references` to 1 item | `schema:citation_references: minItems` | `test_s7_record_scoped_collections_enforce_minimum_two_items[citation_references]` |
| 14 | `/properties/source_registry_references` | `minItems` | Shrink `source_registry_references` to 1 item | `schema:source_registry_references: minItems` | `test_s7_record_scoped_collections_enforce_minimum_two_items[source_registry_references]` |
| 15 | `/properties/coverage_declarations` | `minItems` | Shrink `coverage_declarations` to 1 item | `schema:coverage_declarations: minItems` | `test_s7_record_scoped_collections_enforce_minimum_two_items[coverage_declarations]` |
| 16 | `/properties/gap_declarations` | `minItems` | Pop one item from `gap_declarations`, leaving 1 | `schema:gap_declarations: minItems` | `test_validator_rejects_declarations_that_do_not_match_the_knowledge_references` (assertion added in S7) |
| 17 | `/properties/validation_evidence` | `required` | Set `validation_evidence` to `{}` | `schema:validation_evidence: required` | `test_validator_rejects_missing_or_mismatched_constituent_validation_evidence` |
| 18 | `/properties/provenance` | `required` | Delete `provenance.source_content_modified` | `schema:provenance: required` | `test_s7_provenance_missing_member_is_rejected_by_the_schema` |
| 19 | `/properties/provenance/properties/research_mode` | `const` | Set `provenance.research_mode` to `"analysis"` | `schema:provenance.research_mode: const` | `test_s6_removed_provenance_checks_are_still_rejected_by_the_schema` |
| 20 | `/properties/provenance/properties/source_content_modified` | `const` | Set to `True` | `schema:provenance.source_content_modified: const` | `test_s6_removed_provenance_checks_are_still_rejected_by_the_schema` |
| 21 | `/properties/provenance/properties/analysis_performed` | `const` | Set to `True` (plus falsy lookalikes `0`, `"false"`, `None`, `[]`) | `schema:provenance.analysis_performed: const` | `test_s6_removed_provenance_checks_are_still_rejected_by_the_schema`, `test_s6_schema_const_rejects_falsey_lookalikes_the_removed_python_check_caught` |
| 22 | `/properties/provenance/properties/inference_performed` | `const` | Set to `True` | `schema:provenance.inference_performed: const` | `test_s6_removed_provenance_checks_are_still_rejected_by_the_schema` |
| 23 | `/properties/provenance/properties/conflicts_resolved` | `const` | Set to `True` | `schema:provenance.conflicts_resolved: const` | `test_s6_removed_provenance_checks_are_still_rejected_by_the_schema` |
| 24 | `/properties/provenance/properties/trust_decision_made` | `const` | Set to `True` | `schema:provenance.trust_decision_made: const` | `test_s6_removed_provenance_checks_are_still_rejected_by_the_schema` |

The shared positive case for all 24 rows — a valid record produces zero findings — is asserted by `test_validator_accepts_an_untampered_research_record`, `test_s5_valid_record_stays_valid_and_raises_no_schema_finding`, and `test_s6_valid_fixtures_still_pass_after_removals`.

#### Exception note: `content_hash` pattern vs. canonical hash (row 8)

A malformed `content_hash` can never simultaneously equal the canonical SHA-256 digest, because the canonical digest is always exactly 64 lowercase hex characters. Through the formal `ResearchValidator.validate()` path, the two findings (`schema:content_hash: pattern` and `content_hash: does not match canonical Research Record material`) therefore always fire together — there is no input that isolates one from the other at that layer, and this is a logical limitation, not a test gap. `test_s6_removed_content_hash_format_check_is_still_rejected_by_the_schema` proves both fire together and fail closed. `test_s7_content_hash_pattern_is_independently_provable_at_the_schema_validator_level` proves the `pattern` keyword is independently effective by calling the module-level schema validator directly, bypassing canonical recomputation. No test claims a malformed hash can pass canonical matching.

#### Format, retrieval, and network coverage

| Requirement | Test |
|---|---|
| Legal RFC 3339 `date-time` passes | `test_s4_schema_validator_accepts_a_valid_created_at`; implicitly, every valid-fixture test |
| Illegal format produces `schema:created_at: format` via the formal validator | `test_s5_invalid_date_time_produces_a_schema_format_finding` |
| `FormatChecker` / `date-time` registration fail-closed | `test_s4_format_checker_is_attached_to_the_fixed_schema_validator`, `test_s4_builder_fails_closed_when_the_date_time_checker_is_missing` |
| Schema loads only from the declared fixed local path | `test_s3_schema_path_is_closed_and_derived_from_the_package`, `test_s3_validation_never_re_reads_the_schema_file` |
| No interface accepts a caller-supplied schema | `test_s3_no_public_interface_can_supply_or_select_a_schema` |
| No registry, resolver, dynamic URI, or remote `$ref` | `test_s7_schema_declares_no_ref_or_dynamic_resolution_keywords` (recursive scan of the raw schema document for `$ref`/`$dynamicRef`/`$recursiveRef`/`$dynamicAnchor`/`$recursiveAnchor`) |
| No network I/O on the validation or build path | `test_s7_validation_and_build_perform_no_network_io` (patches `socket.socket` to raise if constructed; runs a valid `validate()`, an invalid `validate()`, and a full `ResearchBuilder().build()` through it) |

#### Retained semantics re-verified (no new tests required — proven by continued regression)

REQ-11803 (`test_s6_req_11803_checks_are_retained_and_not_replaced_by_the_schema`, `test_s5_req_11803_checks_remain_python_only_and_effective`), canonical hash recomputation (`test_s6_canonical_hash_remains_an_independent_python_protection`), retention multisets (`test_s6_retained_semantic_checks_still_fire_without_schema_help`, `test_validator_rejects_declarations_that_do_not_match_the_knowledge_references`), validation-evidence semantics (`test_validator_rejects_upstream_aggregation_validation_that_is_not_valid`, `test_validator_rejects_missing_or_mismatched_constituent_validation_evidence`), and the `ResearchBuilder` happy path (`test_s6_valid_fixtures_still_pass_after_removals`, `test_research_builder_preserves_aggregation_provenance`) all continue to pass unchanged.

| Field | Value |
|---|---|
| **Added** | 7 new tests (1 provenance-required, 3 parametrized minItems cases, 1 content-hash-pattern isolation, 1 no-ref/dynamic-resolution scan, 1 no-network-I/O proof) and 2 existing tests strengthened with an added assertion (`test_validator_rejects_an_incomplete_aggregation_reference`, `test_validator_rejects_declarations_that_do_not_match_the_knowledge_references`). |
| **Outcome** | **PASS.** All 24 schema constraints are independently triggerable through the formal `ResearchValidator.validate()` path except row 8, whose formal-path limitation is a logical impossibility documented above and covered by an isolated schema-validator-level proof instead. Format, path-closure, no-caller-supplied-schema, no-$ref/dynamic-resolution, and no-network-I/O coverage are all in place. REQ-11803, canonical hash, retention multisets, validation-evidence semantics, and the `ResearchBuilder` happy path remain proven intact. |
| **Tests** | 7 added, 2 updated. Focused file **51 passed**, full regression **156 passed**. |
| **Not done** | No schema, record shape, Builder, public interface, report shape, schema finding format, ordering rule, or production code (`war_pro/research/foundation.py`) was changed. No Completion Report or IR-021 evidence package was written. S8 was not started. |

### S8 — Completion Report, IR-021 submission, closure — **COMPLETED 2026-07-22**

| Field | Value |
|---|---|
| Scope | Evidence assembly and review submission. |
| Deliverable | ET-026 Completion Report and the IR-021 evidence package. |
| Acceptance | Traceability updated before IR submission per EDS-TRACE-001; IR-021 decision recorded by the reviewer. |
| Prohibited | Self-approval; self-closure; writing the Completion Report before S1 through S7 are complete. |
| **Files changed** | `tasks/ET-026-completion-report.md` (new); `tasks/ET-026-research-record-schema-runtime-validation-pilot.md`; `tasks/IR-021-et-026-research-record-schema-runtime-validation-pilot.md`; `spec/governance/traceability-matrix.md`; `tasks/ET-026-architecture-impact-assessment.md` (reconfirmed against delivered implementation). |
| **Evidence submission (2026-07-22, commit `35a98c25`)** | S1 through S7 were complete before this stage began. The Completion Report consolidates the S1–S7 evidence with commit references; the IR-021 evidence package was populated with implementation, test, and traceability evidence, with commit SHAs and Architecture Impact citation, while its Decision and Recommendation fields were left unfilled and marked as reserved for the reviewer; the traceability matrix recorded REQ-11801 through REQ-11808 as Implemented — pending IR-021 review, not Closed or Approved. This part of the stage did not record an IR-021 decision, did not close ET-026, and did not modify any production code, test, schema, manifest, or `wheelhouse/` file. |
| **Closure (2026-07-22)** | Architecture / Implementation Review reviewed the submitted evidence and recorded IR-021's Decision: **Approve, unconditional**, with all 19 blocking and non-blocking checks Pass. See `tasks/IR-021-et-026-research-record-schema-runtime-validation-pilot.md` Decision Record. Per EDS-LC-001, ET-026 is closed by that approved IR together with the traceability update. **The decision was issued by Architecture / Implementation Review, not self-declared by the ET-026 implementer.** |
| **Outcome** | **PASS.** S8 delivered the Completion Report, the IR-021 evidence package, and the traceability update, and the submitted evidence was subsequently approved by the reviewer. ET-026 is closed. |
| **Not done** | No new production code, test, schema, or manifest change. No package installation. No commit or push was made by the implementer as part of the closure recording itself. |

## Deliverables

| # | Deliverable | State |
|---|---|---|
| 1 | Pinned install record with per-artifact hashes | **Delivered 2026-07-22** — `docs/et-026-s1-supply-chain-and-wheelhouse-record.md` sections 1 to 4; hashes from PyPI metadata, byte-level confirmation deferred to S2 |
| 2 | Windows CPython 3.11+ wheelhouse procedure | **Delivered 2026-07-22 as design only** — same record, section 6; not executed |
| 3 | `pyproject.toml` `[project.dependencies]` declaration | **Delivered 2026-07-22** — eight approved packages at approved pins; supported by the version-controlled `requirements-et026.txt` and by a hash-verified `wheelhouse/` that stays local and untracked |
| 4 | Schema-executing `ResearchValidator` in `war_pro/research/foundation.py` | **Delivered 2026-07-22 through S6** — closed fixed-path loading with in-process reuse, a single pre-configured `Draft202012Validator` with `FormatChecker` that fails closed if `date-time` is unregistered, and `validate()` executing it with violations routed into `findings` as sorted `schema:` entries. Every Python structure check the schema already covers has been removed. The only Python rules retained are the two REQ-11803 checks, canonical `content_hash` recomputation, validation-evidence semantics, and retention multisets. This code deliverable itself was complete at S6; S7 delivered its test coverage (see deliverable #5); S8 evidence — the Completion Report and IR-021 evidence package — was submitted 2026-07-22 and remains pending the IR-021 reviewer's decision. |
| 5 | Extended `tests/test_research_foundation.py` | **Delivered 2026-07-22** — all 24 schema structural/format constraints independently triggerable through the formal validator (one documented logical exception for `content_hash` pattern, covered by an isolated proof); format, path-closure, no-caller-supplied-schema, no-$ref/dynamic-resolution, and no-network-I/O coverage added; REQ-11803, canonical hash, retention multiset, and validation-evidence semantics re-verified. 7 tests added, 2 updated; focused 51 passed, full regression 156 passed. No production code changed. |
| 6 | ET-026 Completion Report | **Closed — IR-021 approved** — `tasks/ET-026-completion-report.md`; submitted 2026-07-22 consolidating S1–S7 evidence with commit references; closure recorded 2026-07-22 following Architecture / Implementation Review's unconditional approval |
| 7 | IR-021 evidence package | **Closed — IR-021 approved** — `tasks/IR-021-et-026-research-record-schema-runtime-validation-pilot.md`; evidence submitted 2026-07-22; Decision Record recorded 2026-07-22 — Approve, unconditional, all 19 checks Pass, decided by Architecture / Implementation Review |
| 8 | Traceability update for REQ-11801 through REQ-11808 | **Closed — IR-021 approved** — `spec/governance/traceability-matrix.md`; all eight requirements updated 2026-07-22 to Closed — IR-021 approved |

## Definition of Done

- [x] S1 dependency verification and wheelhouse procedure complete. — 2026-07-22, evidence `docs/et-026-s1-supply-chain-and-wheelhouse-record.md`
- [x] S2 manifest declares exactly the approved closure and installs reproducibly. — 2026-07-22, evidence `docs/et-026-s2-manifest-and-wheelhouse-install-record.md`
- [x] S3 schema loads only from the closed set of fixed in-repository paths. — 2026-07-22, 6 tests, full regression 122 passed
- [x] S4 `FormatChecker` enabled, `date-time` registration asserted, fail-closed proven. — 2026-07-22, 6 tests, full regression 128 passed
- [x] S5 structure and semantic split established, including the two REQ-11803 retentions. — 2026-07-22, 6 tests added and 1 replaced, full regression 133 passed
- [x] S6 superseded Python structure checks removed with no duplication remaining. — 2026-07-22, 16 tests added and 4 updated, full regression 149 passed
- [x] S7 positive, negative, format, retrieval-prohibition, and regression tests pass; existing 116 regression tests pass. — 2026-07-22, 7 tests added and 2 updated, full regression 156 passed
- [x] S8 Completion Report and IR-021 package submitted. — 2026-07-22, `tasks/ET-026-completion-report.md` and `tasks/IR-021-et-026-research-record-schema-runtime-validation-pilot.md` evidence populated; no decision recorded
- [x] IR-021 approval recorded by the reviewer. — 2026-07-22, Decision: Approve (unconditional), decided by Architecture / Implementation Review, all 19 checks Pass; see `tasks/IR-021-et-026-research-record-schema-runtime-validation-pilot.md` Decision Record

## Runtime Boundary

ET-026 introduces **one** new runtime capability class: executing an already-published JSON Schema against an in-process record. It introduces no AI, LLM, analysis, inference, summary, recommendation, decision, scoring, ranking, fusion, conflict resolution, trust decision, search, repository, scheduler, database, cache, or network capability. Validation must produce no network I/O; this preserves the EDS-RUNTIME-001 prohibition, which the introduction of a schema library must not erode.

## Backward Compatibility

**Maintained.** No schema content, `$id`, `schema_version`, record shape, or public interface changes. `ResearchBuilder` and the `status` / `validation_version` / `findings` report shape are unchanged. The only behavioural change is that records which are invalid under the published schema, and which currently pass, will be rejected. This is a tightening of an already-published contract, not a breaking change. No persistent state or serialization format is affected, so no migration plan is required under GOV-003 normative statement 7.

## Architecture Impact

**Low and contained. Not `None`.** ET-024 and ET-025 both recorded `None`; ET-026 must not copy that wording. The source of truth for structural validation moves, the project acquires its first third-party runtime dependency, and a natively compiled package enters the runtime. The architectural judgement was made in ADR-0008 and is cited rather than re-argued. See `ET-026-architecture-impact-assessment.md`.

## Validation plan

| Check | Method |
|---|---|
| Schema constraint coverage | Enumerate the 24 constraints and assert each can be triggered to produce an invalid result |
| Format enforcement | Invalid `created_at` fails closed; `date-time` checker registration asserted |
| Contract-grounded failure | Every tampered case recomputes the canonical hash and asserts no `content_hash` finding |
| No duplicated interpretation | Diff review of removals against the schema constraints that replace them |
| REQ-11803 retention | Explicit tests for `aggregation_reference.version` and `aggregation_reference.aggregation_id` |
| Retrieval boundary | Tests prove the closed path set and the absence of a caller-supplied schema parameter |
| Runtime boundary | Import and dependency inspection recorded in the Completion Report |
| Installation integrity | Exact pins, hashes, single official PyPI source, `--only-binary=:all:`, wheelhouse |

## Regression plan

Full `pytest -q` must pass. The existing **116** tests are the regression baseline; new ET-026 tests are counted separately. No test outside `tests/test_research_foundation.py` may be modified. Files under `war_pro/data`, `war_pro/evidence`, `war_pro/presentation`, and `schemas/` must show no change, evidenced by `git show --name-only`.

## Risks

| ID | Risk | Severity | Mitigation |
|---|---|---|---|
| E1 | Schema proves stricter than the current implementation, so records valid today become invalid | High | Before S6, prove every existing fixture satisfies the schema |
| E2 | S6 removes the two REQ-11803 checks that have no schema equivalent, causing a net loss of enforcement | High | Named explicitly in S5, S6, and the validation plan; IR-021 checks them item by item |
| E3 | `date-time` silently unenforced because `rfc3339-validator` is missing or `FormatChecker` is not enabled | High | S4 runtime registration assertion plus an invalid-value test |
| E4 | The schema library becomes an unintended network egress path | High | Closed path set; retrieval prohibitions; runtime boundary inspection |
| E5 | Someone substitutes `jsonschema[format]` and pulls GPLv3+ `rfc3987` into an MIT and PSF runtime | Medium | Extras prohibited in S1 and S2; IR-021 inspects the installed set |
| E6 | Offline environments cannot build because no wheelhouse exists | Medium | S1 delivers the wheelhouse procedure before S2 installs anything |
| E7 | The pinned install record is read as deciding lockfile policy | Medium | Lockfile policy remains `TBD` under DR-002-G; stated as prohibited in S1 |
| E8 | Findings text changes break existing strict-equality assertions | Low | S7 updates assertions within `tests/test_research_foundation.py` only |

## Explicit prohibitions

ET-026 shall not: install anything before S1 is complete; touch ET-024 or the Aggregation contract; begin the second pilot; modify any file under `schemas/`; touch the v1.0 frozen path; implement D5; backfill DOC-004 with REQ-116xx or REQ-117xx; correct ET-025 legacy metadata; create CI; decide lockfile policy; use `jsonschema[format]` or `jsonschema[format-nongpl]`; build a general-purpose validation framework, schema registry, resolver, or version negotiation; self-approve or self-close.

## Traceability

REQ-11801 through REQ-11808; RCR-001 (`4fb204d`); ADR-0008 (`ae69bfe`); EDS-001, EDS-ET-001, EDS-VAL-001, EDS-RUNTIME-001, EDS-TRACE-001, EDS-LC-001; reviewed under IR-021.

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-22 | Initial ET-026 planning baseline. All stages recorded as not started. No implementation performed. |
| 1.1.0 | 2026-07-22 | S1 executed and recorded as completed; evidence in `docs/et-026-s1-supply-chain-and-wheelhouse-record.md`. Verification only — nothing downloaded, installed, or built. Recorded the ADR-0008 `rpds-py` sdist correction as needing a separate decision. S2 through S8 remain not started and await authorization. |
| 1.1.1 | 2026-07-22 | Recorded that the ADR-0008 `rpds-py` sdist finding was resolved by a separately authorized narrow factual erratum, ADR-0008 revision `1.0.1-accepted`. No S1 verification result changed. S2 through S8 remain not started and still require separate authorization. |
| 1.2.0 | 2026-07-22 | S2 executed and recorded as completed; evidence in `docs/et-026-s2-manifest-and-wheelhouse-install-record.md`. Manifest declared, wheelhouse built and hash-verified, offline install completed, `pip check` clean, 116 regression tests passing. Recorded the pip environment-marker finding and its no-relaxation resolution. No module, test, or schema was modified. S3 through S8 remain not started and still require separate authorization. |
| 1.2.1 | 2026-07-22 | Recorded the version-control decision for the S2 artifacts: `requirements-et026.txt` is committed as the reproducible install artifact and is not a lockfile policy; `wheelhouse/` stays an untracked local binary artifact with `.gitignore` unchanged. No technical evidence, test figure, closure member, or stage status changed. |
| 1.3.0 | 2026-07-22 | S3 executed and recorded as completed. Fixed in-repository schema path derived from the module location, closed and immutable path set, single load at import with in-process reuse, and a centralized accessor left deliberately unwired. 6 tests added; focused 17 passed, full regression 122 passed. Schema is not executed during validation, `FormatChecker` is not enabled, and `jsonschema` is not imported. S4 through S8 remain not started and still require separate authorization. |
| 1.4.0 | 2026-07-22 | S4 executed and recorded as completed. Single module-level `Draft202012Validator` built from the S3-loaded schema with an explicit `FormatChecker`; `date-time` registration asserted before construction and `ContractError` raised if absent. 6 tests added; focused 23 passed, full regression 128 passed. `validate()` still does not execute the schema and no schema result reaches `findings`. S5 through S8 remain not started and still require separate authorization. |
| 1.5.0 | 2026-07-22 | S5 executed and recorded as completed. `validate()` now runs the single module-level schema validator and converts structure and format violations into sorted, de-duplicated `schema:{path}: {keyword}` findings; report shape unchanged. `research_id` pattern and `metadata` type become newly enforced. The two REQ-11803 Python-only checks are proven retained and effective, with the schema reporting nothing for those cases. 6 tests added and 1 superseded S4 boundary test replaced; focused 28 passed, full regression 133 passed. No Python check was removed, relaxed, or replaced. S6 through S8 remain not started and still require separate authorization. |
| 1.6.0 | 2026-07-22 | S6 executed and recorded as completed. A 19-entry removal matrix was produced from measured equivalence evidence. 13 Python structure checks were removed, along with the `_CONTRACT_FIELDS` and `_VALIDATION_EVIDENCE_FIELDS` whitelists, the dead `_HASH` constant, and the unused `AGGREGATION_CONTRACT_VERSION` import, so no second `required` or `additionalProperties` implementation remains. 6 groups were retained, every one a rule the schema cannot express. Coarser schema wording was explicitly rejected as grounds for retention. 16 tests added and 4 updated; focused 44 passed, full regression 149 passed. S7 and S8 remain not started and still require separate authorization. |
| 1.7.0 | 2026-07-22 | S7 executed and recorded as completed. A 24-row coverage matrix was derived from the schema's 41 keyword occurrences by excluding 17 bare `type` declarations, and every row is independently triggerable through the formal validator except `content_hash` pattern, whose formal-path co-occurrence with the canonical-hash finding is a documented logical impossibility, covered instead by an isolated direct-validator proof. Added coverage for schema loading only from `schemas/`, the raw schema document declaring no `$ref`/`$dynamicRef`/`$recursiveRef`/`$dynamicAnchor`/`$recursiveAnchor`, and no network socket construction across valid, invalid, and `ResearchBuilder` paths. REQ-11803, canonical hash, retention multisets, and validation-evidence semantics re-verified unchanged. 7 tests added and 2 updated; focused 51 passed, full regression 156 passed. No production code was changed. S8 remains not started and still requires separate authorization. |
| 1.8.0 | 2026-07-22 | S8 documentation deliverables assembled: `tasks/ET-026-completion-report.md` created consolidating S1–S7 evidence with commit references; `tasks/IR-021-et-026-research-record-schema-runtime-validation-pilot.md` populated with implementation, test, commit SHA, Architecture Impact, and runtime-boundary evidence, Decision and Recommendation left unfilled; `spec/governance/traceability-matrix.md` REQ-11801 through REQ-11808 recorded as Implemented — pending IR-021 review; `tasks/ET-026-architecture-impact-assessment.md` reconfirmed against the delivered implementation as Low and contained. Overall status recorded as Completed — pending IR-021 review, not Closed. No production code, test, schema, manifest, or `wheelhouse/` file was changed. No IR-021 decision was recorded, and ET-026 is not closed. |
| 1.9.0 | 2026-07-22 | Architecture / Implementation Review approved IR-021 unconditionally, evidence baseline commit `35a98c25`, all 19 blocking and non-blocking checks recorded Pass. Independent verification: `pip check` clean, `pytest -q` 156 passed. ET-026 is closed. Status changed to Closed — IR-021 approved; Deliverables #6–#8 and the S8 stage record updated to reflect the reviewer's decision. All S1–S8 historical stage records, test figures (17/23/28/44/51 focused; 122/128/133/149/156 full regression), and the S7 23-direct-plus-1-isolated-proof coverage description are preserved unchanged. This decision was issued by the reviewer, not self-declared by the ET-026 implementer. |
