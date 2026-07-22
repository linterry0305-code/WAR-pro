# ET-026 Completion Report — Research Record JSON Schema Runtime Validation Pilot

| Metadata | Value |
|---|---|
| Task | ET-026 |
| Status | **Closed — IR-021 approved** |
| Date | 2026-07-22 |
| Governing standard | EDS-001 |
| Governing decision | ADR-0008, Accepted 2026-07-22, commit `ae69bfe` |
| Requirement authorization | RCR-001, Approved 2026-07-22, commit `4fb204d` |
| Related requirements | REQ-11801 through REQ-11808 |
| Review | IR-021 — **Approved (unconditional) by Architecture / Implementation Review** |

## Closure

| Field | Value |
|---|---|
| IR-021 decision | **Approve** (unconditional) |
| Decided by | Architecture / Implementation Review |
| Evidence baseline | S8 submission commit `35a98c250fb559869d174ca1276edfcec7b1562f` |
| Independent verification | `pip check` clean; `pytest -q` — **156 passed** |

This report originally recorded S1 through S7 implementation evidence and the S8 evidence submission, before any decision existed. That evidence is unchanged below. **The decision above was issued by Architecture / Implementation Review; it is not, and has never been, self-declared by the ET-026 implementer.** Full detail is in `tasks/IR-021-et-026-research-record-schema-runtime-validation-pilot.md` Decision Record.

## Purpose

Record the ET-026 implementation, its stage-by-stage evidence, and the runtime and governance state, so IR-021 can review a fixed body of evidence rather than a moving target.

## Governance chain

| Document | Role | Reference |
|---|---|---|
| ADR-0008 | Architecture decision: JSON Schema becomes the executable source of truth for Research Record structure; approves the eight-package runtime closure and the Security and Execution Design rules | Accepted 2026-07-22, commit `ae69bfe` |
| RCR-001 | Requirement-change authorization that created REQ-11801 through REQ-11808 and permitted ET-026 to modify artifacts of the closed ET-025 | Approved 2026-07-22, commit `4fb204d` |
| ET-026 | This engineering task; implements the pilot against exactly one contract, `schemas/research/research_record.schema.json` | `tasks/ET-026-research-record-schema-runtime-validation-pilot.md` |
| IR-021 | Implementation Review that will decide Approve, Approve with conditions, or Return for changes | `tasks/IR-021-et-026-research-record-schema-runtime-validation-pilot.md` |

ADR-0008 records the architecture judgement; IR-021 does not re-open it. RCR-001 is the only requirement-authorization step; no other requirement change was made.

## Stage-by-stage evidence

| Stage | Commit | Scope | Evidence |
|---|---|---|---|
| Planning | `1086e19` — `docs(et-026): plan research schema validation pilot` | ET-026 and IR-021 planning documents created | `tasks/ET-026-research-record-schema-runtime-validation-pilot.md` v1.0.0, `tasks/IR-021-...md` v1.0.0 |
| S1 | `54498bc` — `docs(et-026): record S1 verification and ADR erratum` | Re-verified the eight-package closure at approved pins; captured per-artifact hashes from PyPI metadata; recorded OSV/GitHub Advisory results without describing them as zero risk; confirmed the `rpds-py` Windows wheel exists for the target interpreter; recorded a narrow ADR-0008 sdist erratum | `docs/et-026-s1-supply-chain-and-wheelhouse-record.md` |
| S2 | `f671e2d` — `build(et-026): declare and verify runtime dependency closure` | Declared `[project.dependencies]` as exactly the eight approved packages; built and byte-verified a 12-wheel `wheelhouse/`; offline install exit 0; `pip check` clean; 116 regression tests passing at the time | `docs/et-026-s2-manifest-and-wheelhouse-install-record.md`, `pyproject.toml`, `requirements-et026.txt` |
| S3 | `d7f1877` — `feat(et-026): prepare fixed research schema loading` | Closed, fixed in-repository schema path derived from the module location; single load at import with in-process reuse; no public interface accepts a schema parameter | `war_pro/research/foundation.py`, `tests/test_research_foundation.py`; focused 17 passed, full regression 122 passed |
| S4 | `32bde9f` — `feat(et-026): prepare fail-closed date-time validation` | Single module-level `Draft202012Validator` built with an explicit `FormatChecker`; `date-time` registration asserted before construction; `ContractError` raised and validation fails closed if absent | Same files; focused 23 passed, full regression 128 passed |
| S5 | `4bc5708` — `feat(et-026): enforce research schema at runtime` | `ResearchValidator.validate()` executes the schema validator and routes structural/format violations into `findings` as sorted `schema:{path}: {keyword}` entries; the two REQ-11803 checks proven still Python-only and effective | Same files; focused 28 passed, full regression 133 passed |
| S6 | `9e02766` — `refactor(et-026): consolidate research validation under schema` | 13 duplicated Python structure checks removed, matched one-to-one to the schema constraint that replaces each; the two REQ-11803 checks and four other semantic-only groups retained | Same files; 19-row removal matrix; focused 44 passed, full regression 149 passed |
| S7 | `44f9c44` — `test(et-026): complete schema validation coverage` | 24/24 schema constraint coverage matrix; format, retrieval-boundary, and no-network-I/O tests added; no production code changed | `tests/test_research_foundation.py` only; focused 51 passed, full regression 156 passed |
| S8 | `35a98c25` — `docs(et-026): submit IR-021 evidence package` (evidence submission); closure decision recorded 2026-07-22, not itself a code commit | This report, IR-021 evidence, and traceability update | `tasks/ET-026-completion-report.md`, `tasks/IR-021-...md`, `spec/governance/traceability-matrix.md` |

Full detail for each stage, including design notes, boundary proofs, and per-stage outcome statements, is recorded in `tasks/ET-026-research-record-schema-runtime-validation-pilot.md`. This report does not restate it; it summarizes and cross-references it.

## What was implemented

`war_pro/research/foundation.py` now executes `schemas/research/research_record.schema.json` at runtime as the single source of truth for Research Record structure, exactly as ADR-0008 requires:

- **Precise runtime closure.** `pyproject.toml` `[project.dependencies]` declares exactly the eight approved packages at their approved pins (`jsonschema==4.26.0`, `attrs==26.1.0`, `jsonschema-specifications==2025.9.1`, `referencing==0.37.0`, `rpds-py==2026.6.3`, `typing-extensions==4.16.0`, `rfc3339-validator==0.1.4`, `six==1.17.0`). `pip check` reports no broken requirements.
- **`FormatChecker` / `date-time` fail-closed.** `_build_schema_validator()` asserts `date-time` is registered on a freshly constructed `FormatChecker` before the validator is built, and raises `ContractError` naming the missing checker and `rfc3339-validator` if it is not. An invalid `created_at` produces `schema:created_at: format` through the formal validator; test `test_s4_builder_fails_closed_when_the_date_time_checker_is_missing` proves the fail-closed path.
- **Fixed local schema, no remote `$ref`, no network I/O.** `_SCHEMA_DIRECTORY` is derived from the module's own file location; `_SCHEMA_PATHS` is a closed, immutable, single-entry `MappingProxyType`; the schema is read once at import and reused. A static import scan of `war_pro/research/foundation.py` finds no network-capable module (`socket`, `http`, `urllib`, `requests`, or equivalent) among its imports. `test_s7_schema_declares_no_ref_or_dynamic_resolution_keywords` recursively scans the raw schema document and confirms zero occurrences of `$ref`, `$dynamicRef`, `$recursiveRef`, `$dynamicAnchor`, or `$recursiveAnchor`. `test_s7_validation_and_build_perform_no_network_io` patches `socket.socket` to raise if constructed and runs a valid `validate()`, an invalid `validate()`, and a full `ResearchBuilder().build()` through it without triggering it.
- **Python-only retained semantics.** After S6, `war_pro/research/foundation.py` enforces no structure rule that the schema already enforces. What remains in Python is exactly what the published schema cannot express: the two REQ-11803 checks (`aggregation_reference.version` semantic-version form; `aggregation_reference.aggregation_id` non-empty form — the schema declares both as `type: string` only), canonical `content_hash` recomputation over canonical material, upstream `validation_evidence` semantics (`aggregation_validation_status` exactly `"valid"`, constituent multiset correspondence, per-constituent `overall_status`), and retention-multiset correspondence between `knowledge_references` and the four dependent collections.

## S6 removal matrix conclusion

S6 produced a 19-row removal matrix (`tasks/ET-026-research-record-schema-runtime-validation-pilot.md`, S6 section) built from measured equivalence evidence, not assumption: schema patterns were compared byte-for-byte against the Python regexes they replaced, and `const: false` was probed against nine falsy-lookalike values before removal. **13 Python checks were removed**, each matched to the exact schema pointer and keyword that replaces it, along with the `_CONTRACT_FIELDS` and `_VALIDATION_EVIDENCE_FIELDS` whitelists, the dead `_HASH` constant, and the unused `AGGREGATION_CONTRACT_VERSION` import. **6 groups were retained**, every one a rule the published schema does not express. No structure rule exists in both places after S6; no schema-covered rule was kept "for safety."

## S7: 24/24 schema constraint coverage

The Research Record schema declares 41 individual keyword occurrences capable of independently raising a `jsonschema` `ValidationError`. Of those, 17 are bare `type` declarations that gate a more specific keyword already present on the same schema node and can never fire independently of it. Excluding those 17 leaves exactly **24** structural and format constraints — matching both the ADR-0008 Pilot Success Criteria and the IR-021 blocking check #10. All 24 are enumerated in a coverage matrix (`tasks/ET-026-research-record-schema-runtime-validation-pilot.md`, S7 section) mapping schema JSON Pointer, keyword, trigger, expected finding, and test. **23 of the 24 are directly and independently triggerable through the formal `ResearchValidator.validate()` path.** The 24th, row 8 (`/properties/content_hash` `pattern`), is also rejected through the formal path, but there it always co-occurs with the Python canonical-hash finding rather than appearing in isolation; its `pattern` keyword is proven independently effective by a separate isolated proof at the module-level schema validator, described below.

**Logical limitation, not a gap.** Row 8 (`/properties/content_hash` `pattern`) cannot be isolated from the Python canonical-hash check through the formal validator path: a malformed `content_hash` can never simultaneously equal the canonical SHA-256 digest, so both findings always fire together there. `test_s6_removed_content_hash_format_check_is_still_rejected_by_the_schema` proves both fire together and fail closed through the formal path. `test_s7_content_hash_pattern_is_independently_provable_at_the_schema_validator_level` proves the schema `pattern` keyword is independently effective by calling the module-level schema validator directly, bypassing canonical recomputation. No test claims a malformed hash can pass canonical matching.

Every tampered-record test in S5 through S7 recomputes the canonical `content_hash` before asserting a schema finding, so interception is proven to come from the schema or from Python semantics, not from an incidental hash mismatch.

## Runtime boundary

ET-026 introduces exactly one new runtime capability: executing an already-published JSON Schema against an in-process record. It introduces no AI, LLM, analysis, inference, summary, recommendation, decision, scoring, ranking, fusion, conflict resolution, trust decision, search, repository, scheduler, database, cache, or network capability.

| Check | Method | Result |
|---|---|---|
| No network-capable import | Static AST scan of every `import` and `from ... import` in `war_pro/research/foundation.py` | Imports are `__future__`, `copy`, `dataclasses`, `datetime`, `hashlib`, `json`, `jsonschema`, `jsonschema.validators`, `pathlib`, `re`, `types`, `typing`, `war_pro.knowledge.aggregation`, `war_pro.platform`. None is network-capable. |
| No network I/O during validation or build | `test_s7_validation_and_build_perform_no_network_io` — `socket.socket` patched to raise if constructed; a valid `validate()`, an invalid `validate()`, and a full `ResearchBuilder().build()` are all run through it | PASS — no construction attempted |
| No remote or dynamic schema resolution | `test_s7_schema_declares_no_ref_or_dynamic_resolution_keywords` — recursive scan of the raw schema document for `$ref`/`$dynamicRef`/`$recursiveRef`/`$dynamicAnchor`/`$recursiveAnchor` | PASS — zero occurrences |
| No caller-supplied schema | `test_s3_no_public_interface_can_supply_or_select_a_schema` — inspects every public callable's parameter names and `war_pro.research.__all__` | PASS — no `schema`-named parameter anywhere |
| Fixed, closed schema path | `test_s3_schema_path_is_closed_and_derived_from_the_package` — `_SCHEMA_PATHS` is a single-entry, module-derived `MappingProxyType` proven immutable | PASS |

## Wheelhouse and installation integrity

`wheelhouse/` holds **12 `.whl` files, zero source distributions**, as verified directly in the working tree at report time. It remains a **local, untracked binary artifact**: it is not staged, not committed, and `.gitignore` was not modified, so it stays visible in `git status`. It is fully reconstructible from the version-controlled `requirements-et026.txt` and official PyPI, per the S2 record (`docs/et-026-s2-manifest-and-wheelhouse-install-record.md`).

`pip check` reports **no broken requirements**. Installation used exact pins, `--require-hashes`, a single official PyPI index, and `--only-binary=:all:`, recorded in the S1 and S2 evidence documents.

## Advisory and supply-chain position

OSV and the GitHub Advisory Database returned no advisory for any of the eight pinned versions at S1 review time, validated against control packages known to carry advisories so the result reflects a real query rather than a failed one. **This is explicitly not a statement of zero risk.** It means no advisory is recorded in those two databases, for those versions, as of the review date; it does not cover advisories published afterwards, unreported or embargoed issues, or Linux distribution package advisories. `rfc3339-validator` and `six` carry no PEP 740 provenance attestation, which is an accepted risk under ADR-0008 R12, conditioned on the installation-integrity controls above. This position is unchanged since S1 and is restated here, not re-derived.

## Test and dependency verification

| Check | Result |
|---|---|
| `pip check` | No broken requirements found |
| Full regression (`pytest -q`) | **156 passed** |
| S7 focused file (`tests/test_research_foundation.py`) | 51 passed |
| `git diff --check` | Clean |

The **116** figure recorded in S2 and in the ADR-0008 Pilot Success Criteria is the pre-ET-026 regression baseline; ET-026 added tests cumulatively across S3 (6), S4 (6), S5 (6 added, 1 replaced), S6 (16 added, 4 updated), and S7 (7 added, 2 updated), reaching the current 156. The historical per-stage figures (122, 128, 133, 149) are preserved unchanged in `tasks/ET-026-research-record-schema-runtime-validation-pilot.md` and are not overwritten by the current total.

## Files added

- `tasks/ET-026-completion-report.md` (this file)

## Files modified (S8 only)

- `tasks/ET-026-research-record-schema-runtime-validation-pilot.md`
- `tasks/IR-021-et-026-research-record-schema-runtime-validation-pilot.md`
- `spec/governance/traceability-matrix.md`
- `tasks/ET-026-architecture-impact-assessment.md` — reconfirmed against the delivered implementation, as its own Purpose field requires before IR-021

No production code, test, schema, manifest, or `wheelhouse/` file was touched at S8.

## Backward compatibility

**Maintained.** No schema content, `$id`, `schema_version`, record shape, or public interface changed. `ResearchBuilder` and the `status` / `validation_version` / `findings` report shape are unchanged. The only behavioural change is that records invalid under the published schema, which previously passed, are now rejected — a tightening of an already-published contract, not a breaking change.

## Architecture impact

**Low and contained. Not `None`.** The architectural judgement was made in ADR-0008 and is cited, not re-argued, here. See `tasks/ET-026-architecture-impact-assessment.md` for the boundary-by-boundary confirmation against the delivered implementation.

## What this report does not do

- It does not itself decide IR-021's outcome. The Decision recorded in the Closure section above was issued by Architecture / Implementation Review; this report transcribes that recorded decision, it does not declare it.
- It does not modify `war_pro/research/foundation.py`, `tests/test_research_foundation.py`, any file under `schemas/`, `pyproject.toml`, `requirements-et026.txt`, or `wheelhouse/`.
- It does not begin, plan, or scope any work beyond ET-026, including the second pilot on the Aggregation contract.

## Self review

- [x] EDS-001 lifecycle and ET boundary followed; S1 through S7 completed in order before this report was written, and S8 evidence was submitted before any decision existed.
- [x] Every S1–S7 outcome cited here matches the corresponding stage record in `tasks/ET-026-research-record-schema-runtime-validation-pilot.md`; no figure is restated differently.
- [x] The S6 removal matrix and the S7 coverage matrix are cited, not repeated in full, to avoid a second, divergent copy.
- [x] The `content_hash` logical limitation is recorded as a documented limitation, not omitted or claimed solved.
- [x] Advisory results are recorded without being described as zero risk.
- [x] No prohibited runtime capability was found on inspection.
- [x] No self-approval: the Closure section's Decision — Approve, unconditional — was issued by Architecture / Implementation Review, cited here with its evidence baseline commit and independent verification figures; it was not entered, declared, or self-graded by the ET-026 implementer.

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-22 | Initial ET-026 Completion Report. Records S1 through S7 evidence and the S8 documentation deliverables. Status: Completed — pending IR-021 review. No IR-021 decision recorded. |
| 1.1.0 | 2026-07-22 | Recorded IR-021's Decision Record: Approve, unconditional, decided by Architecture / Implementation Review, evidence baseline commit `35a98c25`, all 19 checks Pass, independent verification `pip check` clean and `pytest -q` 156 passed. Status changed to Closed — IR-021 approved. All S1–S7 evidence and figures above are unchanged. This decision was issued by the reviewer, not self-declared by the ET-026 implementer. |
