# ET-027 — Aggregation Contract JSON Schema Runtime Validation Pilot

| Metadata | Value |
|---|---|
| Task | ET-027 |
| Status | **In progress — S5 completed; awaiting authorization for S6** |
| Governing standard | EDS-001 |
| Governing decision | ADR-0008, Accepted 2026-07-22, commit `ae69bfe` |
| Requirement authorization | RCR-002, Approved 2026-07-22, commit `9ade957` |
| Related requirements | REQ-11901 through REQ-11908 |
| Review | IR-022 |
| Architecture impact | Low and contained — see `ET-027-architecture-impact-assessment.md` |
| Backward compatibility | Maintained (anticipated) |

**S1 through S5 are complete. S6 through S7 have not started.** S1 was a read-only re-verification only: no package was installed, upgraded, downgraded, or removed; no file under `schemas/` changed; `war_pro/knowledge/aggregation.py` and `tests/test_knowledge_aggregation.py` are untouched. Evidence is in `docs/et-027-s1-dependency-and-schema-boundary-reverification-record.md`. S2 requires a separate authorization. All facts about the schema, the current Python validator, and their relationship cited below were gathered in a read-only audit performed before RCR-002 and have now been re-verified, not merely assumed, at S1.

## Background

The Aggregation Contract currently has two independent interpretations: the published JSON Schema (`schemas/knowledge/aggregated_knowledge_record.schema.json`) and the hand-written `AggregatedKnowledgeValidator`. EDS-VAL-001 prohibits exactly that, requiring validation to consume existing authoritative rules and not create a second interpretation of the same contract.

ADR-0008 named this contract the intended second pilot but explicitly deferred authorization to a separate requirement-change step. RCR-002 supplied that step and created REQ-11901 through REQ-11908, mirroring the ET-026 / RCR-001 pattern for the Research Record contract, which IR-019 and IR-020 had already shown the cost of this duplication for both hardened v1.1 contracts.

RCR-002's own audit (2026-07-22) found the schema declares **68 keyword occurrences** capable of independently raising a `jsonschema` validation error — **33 `type`** and **35 non-`type`** structural/format constraints — of which at least **6 are enforced by the schema today but nowhere in the running Python validator** (`aggregation_id` pattern, `generated_at` format, nested `knowledge_content_hash` / `source_metadata_hash` patterns, nested `contract_version` consts, `citations` `minItems`, and nested `additionalProperties`). Beyond that verified-unenforced set, further Python checks *appear* duplicated with schema constraints on inspection, but the exact equivalence and any resulting removal is **not** established by that audit — it is this task's S5 obligation, proven check by check before deletion (REQ-11908).

Unlike the Research Record schema (zero `$ref`), this schema contains **six local `$ref` occurrences**, all in the exact form `#/$defs/<name>`. RCR-002 approved same-document fragment resolution as a boundary condition, on the explicit requirement that this task prove, by test, that all six are traversed with no network I/O — not by inspection alone.

## Objective

Make the published Aggregation Contract JSON Schema executable at runtime for the Aggregation Contract only, and reduce `AggregatedKnowledgeValidator` to the semantic rules JSON Schema cannot express, without changing the contract, schema content, record shape, or public interface.

## Architecture Boundary

**Allowed:** `war_pro/knowledge/aggregation.py`; `tests/test_knowledge_aggregation.py`; ET-027 and IR-022 governance documents; traceability updates for REQ-11901 through REQ-11908.

**Forbidden:** `war_pro/research/` and the Research Record contract, which ET-026 already closed; ET-018 through ET-023 and the Data Adapter foundations; the v1.0 frozen path `war_pro/data`, `war_pro/evidence`, `war_pro/presentation` and their schemas and tests; any file under `schemas/`; `pyproject.toml`, `requirements-et026.txt`, and `wheelhouse/`; CI configuration; lockfile policy; ADR-0008 and RCR-002 themselves; ET-024, ET-025, ET-026, IR-019, IR-020, IR-021; D5 (carrying Aggregation non-action provenance flags into the Research Record); any general-purpose validation framework, schema registry, an external or caller-configurable schema resolver, or schema version negotiation; any remote, dynamic, or externally sourced schema reference; any AI, analysis, inference, summary, recommendation, decision, scoring, ranking, fusion, conflict resolution, trust decision, search, repository, scheduler, database, cache, or network capability.

## Required Work

Stages are ordered; a later stage must not begin before its predecessor is complete and reviewable.

### S1 — Dependency and schema-boundary re-verification (read-only) — **COMPLETED 2026-07-22**

| Field | Value |
|---|---|
| Scope | Re-confirm, without installing anything, that the approved eight-package closure has not drifted since RCR-002, and re-confirm the schema's `$ref` / dynamic-reference / `format` inventory exactly as RCR-002 recorded it. |
| Deliverable | A re-verification record: `pip check` result, exact closure comparison against `pyproject.toml`, and a fresh programmatic scan of the schema for `$ref`, `$dynamicRef`, `$recursiveRef`, `$dynamicAnchor`, `$recursiveAnchor`, and `format`. |
| Acceptance | The installed set matches the RCR-002 closure exactly, with no addition, removal, or re-pin; the schema scan reproduces RCR-002's findings (six `#/$defs/...` references, zero dynamic-reference keywords, one `format: date-time` on `generated_at`) byte for byte. |
| Prohibited | Installing, upgrading, downgrading, or removing any package; building or touching `wheelhouse/`; modifying `pyproject.toml` or `requirements-et026.txt`; modifying any file under `schemas/`. |
| **Evidence** | `docs/et-027-s1-dependency-and-schema-boundary-reverification-record.md` |
| **Outcome** | **PASS.** `pip check` reports no broken requirements. All seven applicable closure members (`jsonschema==4.26.0`, `attrs==26.1.0`, `jsonschema-specifications==2025.9.1`, `referencing==0.37.0`, `rpds-py==2026.6.3`, `rfc3339-validator==0.1.4`, `six==1.17.0`) match `pyproject.toml` exactly with zero drift; `typing-extensions` is correctly absent under its `python_version < '3.13'` marker on the running Python 3.14.2 interpreter, not missing. The schema's six `$ref` occurrences are confirmed, all in the exact form `#/$defs/<name>`; zero `$dynamicRef`/`$recursiveRef`/`$dynamicAnchor`/`$recursiveAnchor`; exactly one `format` constraint, `date-time` on `generated_at`. The schema passes `Draft202012Validator.check_schema()` against the Draft 2020-12 metaschema. |
| **Not done** | No validator was constructed for use against any Aggregation record; no schema-loading code was added to `war_pro/knowledge/aggregation.py`; no socket-blocked traversal of the six local references was attempted — both are S2/S6 obligations. `pyproject.toml`, `requirements-et026.txt`, `wheelhouse/`, every file under `schemas/`, and every test file are unchanged. At S1 completion, S2 through S7 had not started and each required separate authorization. |

### S2 — Fixed local schema loading — **COMPLETED 2026-07-22**

| Field | Value |
|---|---|
| Scope | Load `schemas/knowledge/aggregated_knowledge_record.schema.json` from a closed set of fixed in-repository paths resolved relative to the package, mirroring the ET-026 S3 design in `war_pro/knowledge/aggregation.py`. Build the single module-level pre-configured schema validator. |
| Deliverable | A single, centralized schema-loading and validator-construction call site. `validate()` is **not yet** modified to call it. |
| Acceptance | The loadable set is closed and declared in code; the schema is read once and reused; no public interface accepts a schema parameter; no caller can supply, override, inject, or select a schema; a `Draft202012Validator` can be constructed from the fixed schema without error. **S2 proves only that the schema loads safely and a validator can be built from it — not that all six local `$ref` occurrences have been resolved or traversed.** `jsonschema` resolves `$ref` lazily, against instance data, not eagerly at validator construction. Full instance-level traversal of all six references, and the accompanying socket-blocked zero-network proof, are exclusively S6's responsibility and remain not started. |
| Prohibited | Remote `$ref` resolution; HTTP or HTTPS retrieval; dynamic or caller-derived URIs; externally sourced schema documents; re-reading the schema per record; caching outside process memory; wiring the validator into `validate()`; claiming `$ref` traversal or a no-network proof at this stage. |
| **Files changed** | `war_pro/knowledge/aggregation.py`, `tests/test_knowledge_aggregation.py` |
| **Design** | `_SCHEMA_DIRECTORY = Path(__file__).resolve().parents[2] / "schemas" / "knowledge"` derives the location from this module's own file, independent of cwd, environment variables, configuration, or caller input. `_SCHEMA_PATHS` is a `MappingProxyType` holding exactly one entry, `aggregated_knowledge_record`, making the loadable set closed, declared in code, and immutable at runtime. `_AGGREGATED_KNOWLEDGE_RECORD_SCHEMA` is parsed **once at module import** (via `utf-8-sig`) and returned by the private accessor `_aggregated_knowledge_record_schema()`. `_build_schema_validator()` constructs a bare `Draft202012Validator` from that schema — no `FormatChecker`, mirroring the S2/S3 split this task's plan requires — and the result is held once at import as `_AGGREGATED_KNOWLEDGE_RECORD_SCHEMA_VALIDATOR`. |
| **Outcome** | **PASS.** The schema resolves to the one in-repository file and is loaded once; repeated access returns the identical object. `validate()` and `aggregate()` **do not call the accessor**, proven by a test that replaces it with a function that raises and still observes a `valid` result. A `Draft202012Validator` is constructed successfully from the fixed schema at import, and again on demand from `_build_schema_validator()`, both bound to the identical schema object. AST and text scans of `AggregatedKnowledgeValidator.validate()` and the whole module confirm no `FormatChecker` import or call, no `iter_errors`, no `is_valid`, and no schema-execution call inside `validate()` — the two textual mentions of "FormatChecker" are explanatory docstring prose about the future S3 stage, not an import or invocation. Validation outcomes, `__all__`, public signatures, record shape, and finding shape are byte-for-byte unchanged. |
| **Tests** | 7 added: closed path set derived from the package and immutable; single load with identical reuse; zero schema file reads during validation and building; no public interface exposes a schema parameter and `war_pro.knowledge.__all__` is unchanged; the accessor is never called during validation; a validator can be constructed from the fixed schema (construction only, not `$ref` traversal); validation outcomes unchanged. Focused file **19 passed**, full regression **163 passed** (156 plus 7 new). |
| **Not done** | `FormatChecker` not enabled, `date-time` not checked, `iter_errors` and `is_valid` never called, no structural result reaches `findings`, no `$ref` traversal or socket-blocked no-network proof attempted. At S2 completion, S3 through S7 had not started and each required separate authorization. |

### S3 — FormatChecker and `date-time` fail-closed — **COMPLETED 2026-07-22**

| Field | Value |
|---|---|
| Scope | Enable `jsonschema.FormatChecker` explicitly on the S2 validator and guarantee the `date-time` checker is genuinely active for the `generated_at` constraint. |
| Deliverable | Format enforcement wired into the S2 validator construction, with a runtime assertion that the `date-time` checker is registered. |
| Acceptance | If the `date-time` checker is not registered, validator construction fails closed with `ContractError` rather than degrading to annotation-only behaviour, mirroring ET-026 S4. |
| Prohibited | Relying on default `format` behaviour, which is annotation-only; executing the schema against any record at this stage. |
| **Files changed** | `war_pro/knowledge/aggregation.py`, `tests/test_knowledge_aggregation.py` |
| **Design** | `_REQUIRED_FORMAT_CHECKERS = ("date-time",)` names the checker the contract depends on. `_build_schema_validator()` now instantiates `jsonschema.FormatChecker()`, asserts every required checker is present in `format_checker.checkers`, and **raises `ContractError` naming the missing checkers and `rfc3339-validator` if any is absent** — the assertion happens before the validator is constructed, so a degraded validator can never exist. It then builds `validator_for(schema)(schema, format_checker=format_checker)` from the already-loaded S2 schema object, reading no file and selecting no schema. `_AGGREGATED_KNOWLEDGE_RECORD_SCHEMA_VALIDATOR` holds the single instance, built once at import. |
| **Outcome** | **PASS.** The module-level validator is `Draft202012Validator` with a `FormatChecker` attached carrying 9 registered formats including `date-time`, bound to the identical schema object returned by `_aggregated_knowledge_record_schema()`. Simulating a checker registry without `date-time` makes `_build_schema_validator()` raise `ContractError` naming the missing checker and pointing to `rfc3339-validator`. **No Aggregation record was validated against this validator at S3** — no `iter_errors` or `is_valid` call exists anywhere in the module, confirmed by AST scan of `AggregatedKnowledgeValidator.validate()` and a full-module text scan. **Schema is not yet wired into `validate()`; the `generated_at` format constraint produces no finding through the formal validation path, because schema execution is S4.** |
| **Boundary** | `_AGGREGATED_KNOWLEDGE_RECORD_SCHEMA_VALIDATOR` is referenced at exactly one line in the module — its own assignment. AST scan of `AggregatedKnowledgeValidator.validate()` lists zero calls to the schema validator, `_aggregated_knowledge_record_schema`, `iter_errors`, `is_valid`, `FormatChecker`, or `validator_for`. The three occurrences of the string `FormatChecker` in the module are: the import, an explanatory docstring line, and the actual `FormatChecker()` instantiation inside `_build_schema_validator()` — none inside `validate()`. Schema content, engine, public interfaces, and the `status` / `validation_version` / `findings` report shape are all unchanged. |
| **Tests** | 5 added: `FormatChecker` attached with `date-time` registered and bound to the fixed schema; a fresh call to `_build_schema_validator()` also carries `date-time`; fail-closed `ContractError` when the `date-time` checker is missing; `validate()` still returns the same results as S2 — including a record with a malformed `generated_at` producing **no** new finding, proving the schema is still not reached; public interfaces, `__all__`, and report shape unchanged. Focused file **24 passed**, full regression **168 passed** (163 plus 5). |
| **Not done** | No Aggregation record was validated against the schema. `iter_errors` and `is_valid` are never called. No schema result reaches `findings`. No `$ref` traversal or socket-blocked no-network proof was attempted — that is S6. At S3 completion, S4 through S7 had not started and each required separate authorization. |

### S4 — Structure to schema, semantics retained in Python — **COMPLETED 2026-07-22**

| Field | Value |
|---|---|
| Scope | Wire the S2/S3 validator into `AggregatedKnowledgeValidator.validate()`. Schema-derived findings are added to the report; **no existing Python check is removed yet.** |
| Deliverable | `AggregatedKnowledgeValidator.validate()` executing the schema and routing structural/format violations into `findings` as sorted `schema:{path}: {keyword}` entries, alongside the unmodified existing Python findings. |
| Acceptance | A valid record stays valid with schema findings empty; the six previously-unenforced constraints (identified in Background) newly produce schema findings when violated; every tampered-record test recomputes the canonical `content_hash` first and asserts no `content_hash` finding. |
| Prohibited | Removing, relaxing, or rewriting any existing Python check; changing the `status` / `validation_version` / `findings` report shape. |
| **Files changed** | `war_pro/knowledge/aggregation.py`, `tests/test_knowledge_aggregation.py` |
| **Design** | `ResearchValidator`-equivalent pattern mirrored from ET-026 S5: `_instance_path()` renders a jsonschema instance path (`.` for object keys, `[index]` for array items, `<root>` when empty) built from structural facts only, never library message wording. `_schema_findings(aggregation_record)` runs `_AGGREGATED_KNOWLEDGE_RECORD_SCHEMA_VALIDATOR.iter_errors()` — the single module-level validator built at S2/S3 — and returns `sorted(set(...))` of `schema:{path}: {keyword}` strings, so duplicates collapse and order never depends on iteration order. `validate()` now calls `findings.extend(_schema_findings(aggregation_record))` as its first line, before every existing Python check, which are otherwise byte-for-byte unchanged. |
| **Outcome** | **PASS.** A valid record stays `valid` with empty `findings`. `generated_at = "not-a-timestamp"` yields `schema:generated_at: format` and `invalid`. Non-format violations yield `schema:aggregation_id: pattern`, `schema:knowledge_references[0]: required` (a nested `$defs` required violation), and `schema:source_registry_references[0].contract_version: const`. Every tampering test recomputes the canonical hash first and asserts no `content_hash` finding via the shared `_findings()` helper. Two schema-blind semantic violations — `source_registry_references[0].source_id` positional mismatch and a `constituent_validation[0].overall_status` other than `valid` — are proven caught by Python alone with **zero** schema findings, confirming the schema still cannot express them. |
| **Net new enforcement** | `aggregation_id` pattern, `generated_at` format, nested `knowledge_content_hash`/`source_metadata_hash` patterns, nested `contract_version` consts, `citations` `minItems`, and nested `additionalProperties` had **no Python equivalent** before S4 and are now enforced — the exact six-item drift RCR-002's audit identified. |
| **Boundary** | AST scan of `AggregatedKnowledgeValidator.validate()` shows it now calls `_schema_findings` once, alongside every pre-existing call (`_provenance_findings`, `_declaration_findings`, `_hash`, `_hash_material`, `fullmatch`, and all the inline field checks) — nothing was deleted. `_schema_findings()` itself calls only `_AGGREGATED_KNOWLEDGE_RECORD_SCHEMA_VALIDATOR.iter_errors()`; it contains no `is_valid`, no `_build_schema_validator()` call, and no `read_text` call. A monkeypatch test proves the validator executes exactly three times for three `validate()` calls with **zero** file reads and **zero** rebuilds. |
| **Tests** | 7 added: valid record unchanged; invalid `date-time` produces a schema format finding; three non-format schema violations (root, and two nested `$defs`) produce schema findings; two schema-blind Python semantic checks remain effective with zero schema findings; the validator executes without re-reading or rebuilding across three `validate()` calls; findings are sorted and reproducible across five runs; an AST check confirms every pre-existing Python helper call is still present in `validate()`. One S3 test narrowed to what remains true after S4 (renamed, no longer asserting the now-crossed S3 boundary). Focused file **31 passed**, full regression **175 passed** (168 plus 7). |
| **Not done** | No Python check was removed, relaxed, or rewritten — duplicate coverage between schema and Python is expected at this point; its removal is S5. No `$ref` traversal or socket-blocked no-network proof was attempted — that is S6. S5 through S7 remain unauthorized. |

### S5 — Equivalence and removal matrix — **COMPLETED 2026-07-22**

| Field | Value |
|---|---|
| Scope | For each Python check that appears structurally duplicated with a schema constraint, gather measured equivalence evidence (byte-identical pattern comparison, `const`/falsy-lookalike probing, `required`/`additionalProperties` set comparison) **before** removing anything, mirroring ET-026 S6. Remove only checks proven duplicated; retain the eight REQ-11903 semantic checks unconditionally: (1) `source_registry_references` length correspondence to `knowledge_references`; (2) `source_registry_references[i].source_id` positional correspondence to `knowledge_references[i].source_registry_id`; (3) `source_registry_references[i].version` positional correspondence to `knowledge_references[i].source_registry_version`; (4) `provenance.constituent_validation` length correspondence to `knowledge_references`; (5) `provenance.constituent_validation` `(knowledge_id, source_registry_id)` multiset correspondence to `knowledge_references`; (6) every `constituent_validation[i].overall_status` exactly `valid`; (7) length correspondence of `citation_references`, `coverage_declarations`, and `gap_declarations` to `knowledge_references`; (8) `knowledge_id` multiset correspondence of those same three declaration collections to `knowledge_references`. Canonical `content_hash` recomputation is a separate Python semantic protection, retained unconditionally but not one of these eight. |
| Deliverable | A removal matrix: Python check → schema pointer and keyword → decision (Removed / Retained) → reason → test, for every candidate identified in the RCR-002 audit and any others found during this stage. |
| Acceptance | No structure rule is enforced in both places after this stage; every removal is matched to the schema constraint that replaces it with measured evidence, not inference; the eight REQ-11903 checks and canonical `content_hash` recomputation are demonstrably **not** removed. |
| Prohibited | Leaving a duplicated check in place "for safety"; removing a check with no schema equivalent; removing a check based on apparent field-name similarity alone (REQ-11908). |
| **Files changed** | `war_pro/knowledge/aggregation.py`, `tests/test_knowledge_aggregation.py` |

#### Equivalence evidence gathered before any removal (measured, not inferred by name)

| Fact | Result |
|---|---|
| Schema root `required` vs the former `_CONTRACT_FIELDS` | Identical, 11 entries, same order (`schema['required'] == [...]` compared programmatically) |
| Schema `version` pattern vs the former `_SEMVER` | Byte-identical pattern strings, compared programmatically |
| Schema `content_hash` pattern vs the former `_HASH` | Byte-identical, compared programmatically |
| Schema `contract_version` const vs `AGGREGATION_CONTRACT_VERSION` | Identical string |
| Schema `const: false` on all four non-action flags vs the former Python `is not False` | **Agreed on every probed falsy lookalike**: `True`, `0`, `"0"`, `"false"`, `"False"`, `None`, `1` — verified by direct calls to `_AGGREGATED_KNOWLEDGE_RECORD_SCHEMA_VALIDATOR.iter_errors()`, not truthiness inference |
| Schema `type`/`minItems` on `knowledge_references`, `source_registry_references`, `citation_references`, `coverage_declarations`, `gap_declarations` | All five declare `array` + `minItems: 2`, matching the former type/minimum-length guards exactly |
| Schema `type: object` on the `knowledge_reference`, `source_reference`, `citation_reference`, `coverage`, `gaps` `$defs` | Present on every one; a non-object entry at any index of the five reference/declaration arrays is independently rejected by the schema at that exact path |
| Schema shape of `provenance.constituent_validation` | `{"type": "array", "minItems": 2}` only — **no `items` sub-schema**, confirmed by direct inspection and by feeding a non-object entry into the validator and observing zero errors at that path |
| Cross-field correspondence (`source_registry_references` length to `knowledge_references`; positional `source_id`/`version`/`knowledge_id`/`overall_status` correspondence) | **Not expressible** by this schema — every `$ref`'d collection is validated independently; nothing in the schema compares one array's contents against another's |

#### Removal matrix

Structure is the schema's responsibility. A rule is retained in Python only when the published schema cannot express it. Coarser schema wording is **not** a reason to keep a Python structure rule.

| # | Python check | Schema pointer and keyword | Decision | Reason | Test |
|---|---|---|---|---|---|
| 1 | Per-field `"{field}: required"` loop and the `_CONTRACT_FIELDS` whitelist behind it | `/required` | **Removed** | Schema enforces presence over the identical 11-field set; `schema:<root>: required` is a coarser message for the same rule, not grounds for a second implementation | `test_s5_removed_root_required_check_is_still_rejected_by_the_schema` |
| 2 | Per-field `"{field}: is not an Aggregation Contract field"` loop | `/additionalProperties` | **Removed** | Same rule; the whitelist it depended on is gone | `test_validator_rejects_undeclared_top_level_runtime_field`, `test_s2_valid_records_pass_and_undeclared_fields_are_rejected` |
| 3 | `contract_version: incompatible` | `/properties/contract_version` `const` | **Removed** | Same constant | `test_s5_removed_contract_version_check_is_still_rejected_by_the_schema` |
| 4 | `version: must be semantic version` | `/properties/version` `pattern` | **Removed** | Pattern strings byte-identical | `test_s5_removed_version_pattern_check_is_still_rejected_by_the_schema` |
| 5 | `content_hash: must be a SHA-256 hexadecimal hash` | `/properties/content_hash` `pattern` | **Removed** | Pattern byte-identical. Also never independently observable through `validate()`: a malformed hash cannot simultaneously equal the canonical digest | `test_s5_removed_content_hash_pattern_check_is_still_rejected_by_the_schema`, `test_s5_content_hash_pattern_keyword_independently_effective_via_module_level_validator` |
| 6 | `knowledge_references: requires at least two independent references` | `/properties/knowledge_references` `type` + `minItems` | **Removed** | Same rule | `test_s5_removed_knowledge_references_minimum_check_is_still_rejected_by_the_schema` |
| 7 | `reference[i]: must be an object` (guarding both `knowledge_references[i]` and `source_registry_references[i]`) | `$defs/knowledge_reference` `type`, `$defs/source_reference` `type` | **Removed** | Each side is independently type-checked by its own `$ref` item schema at the exact array index | `test_s5_removed_reference_item_shape_check_is_still_rejected_by_the_schema` |
| 8 | `provenance: must be an object` | `$defs/provenance` `type` | **Removed** | Same rule | `test_s5_removed_provenance_shape_check_is_still_rejected_by_the_schema` |
| 9 | `provenance.aggregation_mode: must be reference_graph_only` | `$defs/provenance/properties/aggregation_mode` `const` | **Removed** | Same constant | `test_validator_rejects_content_merge_provenance` |
| 10 | `provenance.{flag}: must be exactly False` (four flags) | `$defs/provenance/properties/{flag}` `const: false` | **Removed** | Agreed on every probed falsy lookalike (see equivalence evidence above); the Python check was in fact no stricter | `test_validator_rejects_content_merge_provenance`, `test_validator_rejects_falsy_lookalike_non_action_flags` |
| 11 | `provenance.constituent_validation: must be an array` | `$defs/provenance/properties/constituent_validation` `type` | **Removed** | Same rule | `test_s5_removed_constituent_validation_array_check_is_still_rejected_by_the_schema` |
| 12 | `{field}: must be an array` (`citation_references`, `coverage_declarations`, `gap_declarations`) | `/properties/{field}` `type` | **Removed** | Same rule | `test_s5_removed_declaration_array_check_is_still_rejected_by_the_schema[field]` (×3) |
| 13 | `{field}[i]: must be an object` (same three collections) | `$defs/citation_reference`, `$defs/coverage`, `$defs/gaps` `type` | **Removed** | Same rule | `test_s5_removed_declaration_item_shape_check_is_still_rejected_by_the_schema[field]` (×3) |
| 14 | `source_registry_references` length correspondence to `knowledge_references` | none | **Retained — REQ-11903 (1)** | Only each array's own `minItems: 2` exists; cross-field length correspondence is not expressible | `test_s5_source_registry_reference_length_correspondence_remains_effective_with_zero_schema_findings` |
| 15 | `reference[i]: source_registry_id mismatch` | none | **Retained — REQ-11903 (2)** | Positional correspondence between two independent arrays is not expressible | `test_s4_existing_python_only_semantic_checks_remain_effective_with_zero_schema_findings` |
| 16 | `reference[i]: source_registry_version mismatch` | none | **Retained — REQ-11903 (3)** | Same | `test_s5_source_version_positional_correspondence_remains_effective_with_zero_schema_findings` |
| 17 | `provenance.constituent_validation: requires one entry for each Knowledge reference` | none | **Retained — REQ-11903 (4)** | Only `minItems: 2` exists; cross-field length correspondence to `knowledge_references` is not expressible | `test_s5_constituent_validation_length_correspondence_remains_effective_with_zero_schema_findings` |
| 18 | `provenance.constituent_validation: does not match the reference graph` | none | **Retained — REQ-11903 (5)** | `(knowledge_id, source_registry_id)` multiset correspondence is not expressible | `test_s5_constituent_validation_multiset_correspondence_remains_effective_with_zero_schema_findings` |
| 19 | `provenance.constituent_validation[i]: constituent is not ET-020 valid` | none | **Retained — REQ-11903 (6)** | The schema declares no `items` sub-schema for `constituent_validation`; member values are unconstrained | `test_s4_existing_python_only_semantic_checks_remain_effective_with_zero_schema_findings` |
| 20 | `{field}: requires one declaration for each Knowledge reference` (×3) | none | **Retained — REQ-11903 (7)** | Only each field's own `minItems: 2` exists; cross-field length correspondence to `knowledge_references` is not expressible | `test_s5_declaration_length_correspondence_remains_effective_with_zero_schema_findings[field]` (×3) |
| 21 | `{field}: does not match the reference graph` (×3, `knowledge_id` multiset) | none | **Retained — REQ-11903 (8)** | Multiset correspondence is not expressible | `test_s5_declaration_knowledge_id_multiset_correspondence_remains_effective_with_zero_schema_findings`, `test_validator_rejects_declarations_bound_to_an_unknown_knowledge_record` |
| 22 | Canonical `content_hash` recomputation | none | **Retained** | Not expressible in JSON Schema; independent of the `content_hash` `pattern` keyword removed at #5 | `test_s5_canonical_content_hash_recomputation_remains_independent_and_effective` |
| 23 | `provenance.constituent_validation[i]: must be an object` | none | **Retained (beyond the eight named checks)** | The schema declares no `items` sub-schema for `constituent_validation`, so per-item shape has no schema equivalent | `test_s5_constituent_validation_item_shape_check_has_no_schema_equivalent_and_remains_effective` |

| Field | Value |
|---|---|
| **Removed** | 13 checks (rows 1–13), plus the `_CONTRACT_FIELDS`, `_NON_ACTION_FLAGS` whitelists and the dead `_HASH` constant. No field whitelist and no second `required`, `additionalProperties`, `const`, or pattern implementation remains in the module. `_SEMVER` and `AGGREGATION_CONTRACT_VERSION` are retained because `KnowledgeAggregationEngine.aggregate()` and `_record()` still use them independently of `validate()`. |
| **Retained** | 10 rows (14–23): all eight REQ-11903 semantic checks, canonical `content_hash` recomputation, and the `constituent_validation[i]` per-item shape guard — every one a rule the published schema does not express, each proven to fire with **zero** schema findings when the surrounding shape is otherwise schema-valid. |
| **Outcome** | **PASS.** Every removed check is proven still rejected by the schema, with the old Python finding string proven absent from the same report. All ten retained checks are proven to still fire, each with zero `schema:`-prefixed findings alongside them. Valid records still validate with empty findings. |
| **Tests** | 26 net added (28 new test items minus 2 retired as exact duplicates of existing S4 coverage), 6 existing tests updated to assert the new schema-based finding instead of the removed Python one, and 1 further test superseded (the S4 AST scan, which required `fullmatch`; the S5 version asserts its absence instead). Focused file **57 passed**, full regression **201 passed** (175 plus 26). |
| **Not done** | The 35-constraint full coverage matrix, the six-local-`$ref` traversal, and the socket-blocked no-network proof were not attempted — all three are S6's obligation. No Completion Report was written and no IR-022 evidence, verification, Decision, or Recommendation field was filled. S6 and S7 remain unauthorized. |

### S6 — Tests: full coverage, local-`$ref` traversal, no-network proof — NOT STARTED

| Field | Value |
|---|---|
| Scope | Build a coverage matrix for every one of the schema's non-`type` structural/format constraints (35 at the RCR-002 audit; re-confirmed at S1). **34 of the 35 must be directly and independently triggerable to an invalid result through the formal `AggregatedKnowledgeValidator.validate()` path.** The 35th, `content_hash` `pattern`, is also rejected through that path, but there it necessarily co-occurs with the Python canonical-hash finding — a malformed hash can never simultaneously equal the canonical digest — so its `pattern` keyword must instead be proven independently using the module-level schema validator built at S2, bypassing canonical recomputation. This is a formal-path logical limitation, not a coverage gap. Prove the local-`$ref` boundary by traversing all six permitted references under a blocked-socket test. Re-verify the eight REQ-11903 checks and canonical `content_hash` recomputation remain effective and fire with zero schema findings. |
| Deliverable | Extended `tests/test_knowledge_aggregation.py`. |
| Acceptance | 34 non-`type` constraints have a documented trigger and expected finding through the formal validator path, mirroring ET-026 S7's matrix; the `content_hash` pattern constraint is proven instead by an isolated test against the module-level schema validator; a test traverses all six `#/$defs/...` references with `socket.socket` (or equivalent) blocked and asserts zero network I/O; a test scans the raw schema document and asserts no `$ref` value exists outside the `#/$defs/...` form and none of `$dynamicRef`/`$recursiveRef`/`$dynamicAnchor`/`$recursiveAnchor` is present; the existing 156 regression tests pass, with new tests counted separately. |
| Prohibited | Asserting only that valid input passes; relying on hash mismatch to prove a contract violation; a single-reference spot check standing in for full six-reference traversal. |

### S7 — Completion Report, IR-022 submission — NOT STARTED

| Field | Value |
|---|---|
| Scope | Evidence assembly and review submission. |
| Deliverable | ET-027 Completion Report and the IR-022 evidence package. |
| Acceptance | Traceability updated before IR submission per EDS-TRACE-001; IR-022 decision recorded by the reviewer. |
| Prohibited | Self-approval; self-closure; writing the Completion Report before S1 through S6 are complete. |

## Deliverables

| # | Deliverable | State |
|---|---|---|
| 1 | Dependency-closure and schema-boundary re-verification record (S1) | **Delivered 2026-07-22** — `docs/et-027-s1-dependency-and-schema-boundary-reverification-record.md`; zero closure drift; schema `$ref`/format inventory reproduced exactly; Draft 2020-12 metaschema check passed |
| 2 | Fixed local schema loading and module-level validator (S2) | **Delivered 2026-07-22** — closed fixed-path loading with in-process reuse; a bare `Draft202012Validator` constructed from the fixed schema (no `FormatChecker`); not yet wired into `validate()`; construction proven, not `$ref` traversal, which remains S6's obligation |
| 3 | `FormatChecker` / `date-time` fail-closed enforcement (S3) | **Delivered 2026-07-22** — module-level validator carries an explicit `FormatChecker` with `date-time` registered; construction fails closed with `ContractError` if the checker is missing; no Aggregation record validated against it; schema still not wired into `validate()` |
| 4 | Schema-executing `AggregatedKnowledgeValidator` in `war_pro/knowledge/aggregation.py` (S4–S5) | **Delivered 2026-07-22 through S5** — `validate()` executes the fixed schema validator and routes violations into `findings` as sorted `schema:{path}: {keyword}` entries. Every Python structure check the schema already covers (13 checks) has been removed per the S5 removal matrix. The only Python rules retained are the eight REQ-11903 semantic checks, canonical `content_hash` recomputation, and the `constituent_validation[i]` per-item shape guard. |
| 5 | Extended `tests/test_knowledge_aggregation.py` (S6) | Not started |
| 6 | ET-027 Completion Report (S7) | Not started |
| 7 | IR-022 evidence package (S7) | Not started |
| 8 | Traceability update for REQ-11901 through REQ-11908 (S7) | Not started |

## Definition of Done

- [x] S1 dependency closure and schema-boundary re-verification complete, read-only, no drift. — 2026-07-22, evidence `docs/et-027-s1-dependency-and-schema-boundary-reverification-record.md`
- [x] S2 schema loads only from the closed set of fixed in-repository paths; a `Draft202012Validator` can be constructed from the fixed schema (construction proven, not six-reference traversal, which remains S6's obligation). — 2026-07-22, 7 tests, focused 19 passed, full regression 163 passed
- [x] S3 `FormatChecker` enabled, `date-time` registration asserted, fail-closed proven. — 2026-07-22, 5 tests, focused 24 passed, full regression 168 passed. Schema still not wired into `validate()`.
- [x] S4 schema findings routed into `AggregatedKnowledgeValidator.validate()`; no existing Python check removed yet. — 2026-07-22, 7 tests, focused 31 passed, full regression 175 passed
- [x] S5 equivalence and removal matrix complete; superseded Python structure checks removed with no duplication remaining; the eight REQ-11903 checks and canonical `content_hash` recomputation retained. — 2026-07-22, 23-row removal matrix, 26 tests net added, focused 57 passed, full regression 201 passed
- [ ] S6 full constraint coverage, six-reference `$ref` traversal, and no-network-I/O proof complete; existing 156 regression tests pass.
- [ ] S7 Completion Report and IR-022 package submitted.
- [ ] IR-022 approval recorded by the reviewer.

## Runtime Boundary

ET-027 introduces **no** new runtime capability class: it reuses the closure and execution pattern ADR-0008 already approved and ET-026 already exercised. It introduces no AI, LLM, analysis, inference, summary, recommendation, decision, scoring, ranking, fusion, conflict resolution, trust decision, search, repository, scheduler, database, cache, or network capability. Validation must produce no network I/O, including while resolving the schema's six local `$ref` occurrences; this preserves the EDS-RUNTIME-001 prohibition.

## Backward Compatibility

**Maintained (anticipated).** No schema content, `$id`, `schema_version`, record shape, or public interface changes. `KnowledgeAggregationEngine` and the `status` / `validation_version` / `findings` report shape are unchanged. The only anticipated behavioural change is that records invalid under the published schema, which currently pass, will be rejected — a tightening of an already-published contract, not a breaking change. No persistent state or serialization format is affected, so no migration plan is anticipated under GOV-003 normative statement 7.

## Architecture Impact

**Low and contained. Not `None`.** The source of truth for structural validation moves, as it did for ET-026, but this pilot introduces **no new runtime dependency and no new native package** — the closure is reused exactly as declared. The architectural judgement was made in ADR-0008 and RCR-002 and is cited rather than re-argued. See `ET-027-architecture-impact-assessment.md`.

## Validation plan

| Check | Method |
|---|---|
| Dependency closure re-verification | `pip check`; exact comparison against the RCR-002 closure table; no install |
| Schema constraint coverage | Enumerate the schema's non-`type` constraints (35 at RCR-002; re-confirmed at S1); assert 34 can be triggered to an invalid result directly through the formal `AggregatedKnowledgeValidator.validate()` path, and that the `content_hash` pattern constraint is proven independently via the module-level schema validator |
| Format enforcement | Invalid `generated_at` fails closed; `date-time` checker registration asserted |
| Contract-grounded failure | Every tampered case recomputes the canonical hash and asserts no `content_hash` finding |
| No duplicated interpretation | Diff review of removals against the schema constraints that replace them, backed by the S5 equivalence matrix |
| REQ-11903 retention | Explicit tests for all eight semantic checks named in REQ-11903 |
| Local-`$ref` boundary | Test traverses all six permitted references with network-socket construction blocked; schema-document scan confirms no reference outside `#/$defs/...` and no dynamic-reference keyword |
| Runtime boundary | Import and dependency inspection recorded in the Completion Report, mirroring ET-026 |

## Regression plan

Full `pytest -q` must pass. The existing **156** tests (post–ET-026 closure baseline) are the regression baseline; new ET-027 tests are counted separately. No test outside `tests/test_knowledge_aggregation.py` may be modified. Files under `war_pro/data`, `war_pro/evidence`, `war_pro/presentation`, `war_pro/research`, and `schemas/` must show no change, evidenced by `git show --name-only`.

## Risks

| ID | Risk | Severity | Mitigation |
|---|---|---|---|
| E1 | The six previously-unenforced schema constraints make currently-valid Aggregation records invalid once wired in | High | S4 wires findings without removing anything first; S5 proves every existing fixture already satisfies the schema before any removal |
| E2 | S5 removes one of the eight REQ-11903 checks or canonical `content_hash` recomputation, neither of which has a schema equivalent | High | Named explicitly in RCR-002, this document, and the validation plan; IR-022 checks them item by item |
| E3 | `date-time` silently unenforced because `FormatChecker` is misconfigured | High | S3 runtime registration assertion plus an invalid-value test, mirroring ET-026 S4 |
| E4 | Local `$ref` resolution is later found to reach outside the schema document, or a future edit to the schema introduces a remote/dynamic reference undetected | High | S6 full six-reference traversal test plus a schema-document scan asserting the closed reference set; re-run at S1 of any future extension |
| E5 | The schema library becomes an unintended network egress path | High | Closed path set; retrieval prohibitions inherited from ADR-0008 and RCR-002; runtime boundary inspection |
| E6 | Someone adds, removes, or re-pins a package in the closure without a new architecture decision | Medium | S1 explicitly re-verifies the closure has not drifted; REQ-11905 prohibits any change |
| E7 | Findings volume grows and makes strict-equality assertions brittle | Low | Finding provenance prefix and coverage matrix, mirroring ET-026 S7 |
| E8 | The removal matrix relies on apparent field-name similarity instead of measured equivalence | Medium | REQ-11908 and S5 acceptance require documented, line-by-line proof before any removal |

## Explicit prohibitions

ET-027 shall not: install, upgrade, downgrade, or remove any package; build or touch `wheelhouse/`; modify `pyproject.toml` or `requirements-et026.txt`; modify any file under `schemas/`; touch the v1.0 frozen path; touch `war_pro/research/` or reopen the Research Record contract; implement D5; touch ET-018 through ET-023; create CI; decide lockfile policy; introduce cross-file `$ref`, a schema registry, an external or caller-configurable schema resolver, or schema version negotiation; permit any `$ref` outside the `#/$defs/...` form or any `$dynamicRef`/`$recursiveRef`/`$dynamicAnchor`/`$recursiveAnchor`; self-approve or self-close.

## Traceability

REQ-11901 through REQ-11908; RCR-002 (`9ade957`); ADR-0008 (`ae69bfe`); EDS-001, EDS-ET-001, EDS-VAL-001, EDS-RUNTIME-001, EDS-TRACE-001, EDS-LC-001; reviewed under IR-022.

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-22 | Initial ET-027 planning baseline. All stages recorded as not started. No implementation performed. |
| 1.1.0 | 2026-07-22 | S1 executed and recorded as completed, read-only. Dependency closure re-verified with zero drift against `pyproject.toml`; `typing-extensions` confirmed correctly absent under its Python-version marker. Schema `$ref` inventory reproduced exactly (six `#/$defs/...` references, zero dynamic-reference keywords, one `format: date-time` on `generated_at`); schema passes the Draft 2020-12 metaschema check. No package installed; no schema, manifest, code, or test file changed. S2 through S7 remain not started and still require separate authorization. |
| 1.2.0 | 2026-07-22 | S2 acceptance corrected before implementation: no claim that validator construction resolves or traverses the six local `$ref` occurrences, since `jsonschema` resolves `$ref` lazily against instance data, not eagerly at construction; that full traversal and its no-network proof remain exclusively S6's obligation. S2 then executed and recorded as completed. Fixed in-repository schema path derived from the module location; closed and immutable path set; single load at import with in-process reuse; a bare `Draft202012Validator` (no `FormatChecker`) constructed once at import and on demand, proven by construction only. 7 tests added; focused 19 passed, full regression 163 passed. `validate()` and `aggregate()` do not call the schema accessor; AST and text scans confirm no `FormatChecker`, `iter_errors`, or `is_valid` call inside `validate()` or elsewhere in the module beyond explanatory docstring prose about the future S3 stage. No public interface, `__all__`, record shape, or finding shape changed. S3 through S7 remain not started and still require separate authorization. |
| 1.3.0 | 2026-07-22 | S3 executed and recorded as completed. `_build_schema_validator()` now instantiates `jsonschema.FormatChecker()`, asserts `date-time` registration before construction, and raises `ContractError` if absent. The module-level validator carries the `FormatChecker` with `date-time` among 9 registered formats. No Aggregation record was validated against it — `iter_errors` and `is_valid` are absent from the whole module, confirmed by AST scan of `validate()` and a full-module text scan; the three occurrences of "FormatChecker" are the import, an explanatory docstring line, and the actual instantiation inside `_build_schema_validator()`, none inside `validate()`. 5 tests added; focused 24 passed, full regression 168 passed. Schema is not yet wired into `validate()`; `generated_at` produces no finding through the formal validation path. S4 through S7 remain not started and still require separate authorization. |
| 1.4.0 | 2026-07-22 | S4 executed and recorded as completed. `validate()` now runs the single module-level schema validator via a new `_schema_findings()` helper and converts structure and format violations into sorted, de-duplicated `schema:{path}: {keyword}` findings; report shape unchanged. `aggregation_id` pattern, `generated_at` format, and two nested `$defs` constraints become newly enforced. Two schema-blind Python semantic checks (source-reference positional correspondence; constituent ET-020 status) are proven retained and effective, with the schema reporting zero findings for those cases. 7 tests added; one superseded S3 boundary test narrowed to what remains true. Focused file **31 passed**, full regression **175 passed**. No Python check was removed, relaxed, or replaced — that is S5. No `$ref` traversal or no-network proof attempted — that is S6. S5 through S7 remain not started and still require separate authorization. |
| 1.5.0 | 2026-07-22 | S5 executed and recorded as completed. A 23-row removal matrix was produced from measured equivalence evidence (byte-identical pattern/const comparison, falsy-lookalike probing against the real validator, and direct inspection of the schema's `constituent_validation` shape). 13 Python structure checks were removed — the root required/unknown-field loops and the `_CONTRACT_FIELDS` whitelist behind them, the `contract_version`/`version`/`content_hash` root checks, the `knowledge_references` minimum-length check, the `reference[i]: must be an object` guard, the `provenance`/`aggregation_mode`/four-flag/`constituent_validation`-array checks and the `_NON_ACTION_FLAGS` whitelist, and the three declaration collections' array/item-shape checks — along with the dead `_HASH` constant. `_SEMVER` and `AGGREGATION_CONTRACT_VERSION` are retained because `aggregate()` and `_record()` still use them independently of `validate()`. Ten rows were retained: all eight REQ-11903 semantic checks, canonical `content_hash` recomputation, and the `constituent_validation[i]` per-item shape guard, none of which the published schema can express — each re-verified to fire with zero schema findings when the surrounding shape is otherwise schema-valid. 26 tests net added (28 new minus 2 retired as exact duplicates of existing S4 coverage), 6 existing tests updated to assert the schema-based finding in place of the removed Python one, and the S4 AST-scan test superseded to assert `fullmatch`'s absence instead of its presence. Focused file **57 passed**, full regression **201 passed**. No REQ-11903 check, canonical hash recomputation, or the `constituent_validation[i]` shape guard was removed. No `$ref` traversal, no-network proof, or full 35-constraint coverage matrix attempted — that is S6. No Completion Report was written; no IR-022 field was filled. S6 and S7 remain not started and still require separate authorization. |
