# ET-027 S1 — Dependency and Schema-Boundary Re-verification Record

## Document Metadata

| Field | Value |
|---|---|
| Document ID | ET-027-S1-RECORD |
| Version | 1.0.0 |
| Status | S1 completed — awaiting authorization for S2 |
| Date of verification | 2026-07-22 |
| Owner | Chief Architect |
| Governing standard | EDS-001 |
| Governing decision | ADR-0008, Accepted 2026-07-22, commit `ae69bfe` |
| Requirement authorization | RCR-002, Approved 2026-07-22, commit `9ade957` |
| Related task | ET-027 stage S1 |
| Related requirements | REQ-11905, REQ-11906, REQ-11907 |
| Review | IR-022 |

## Purpose

Hold the ET-027 S1 evidence that the ET work-order table cannot structurally contain: the read-only dependency-closure comparison and the programmatic schema `$ref` / dynamic-reference / `format` inventory, re-verifying the facts RCR-002's own audit already recorded.

**Nothing in this document reflects an installation, a manifest change, a schema change, a code change, or a test change.** No package was downloaded, installed, upgraded, downgraded, or removed. `pyproject.toml`, `requirements-et026.txt`, `wheelhouse/`, every file under `schemas/`, `war_pro/knowledge/aggregation.py`, and `tests/test_knowledge_aggregation.py` are unchanged. No schema validator was constructed for use against any record, and no socket-blocked traversal was performed — both are S2/S6 obligations, out of scope here.

## 1. Dependency closure re-verification

**Method:** `pip check` and `pip list --format=freeze` against the existing `.venv`, with no install, upgrade, downgrade, or removal. Compared line by line against the eight-package closure declared in `pyproject.toml` `[project.dependencies]`.

| Check | Result |
|---|---|
| `pip check` | **No broken requirements found.** |
| Interpreter | Python 3.14.2 (confirmed via `.venv\Scripts\python.exe --version`) |
| Installed package count | 14 |

### Closure comparison

| Package | `pyproject.toml` pin | Installed | Match |
|---|---|---|---|
| `jsonschema` | `==4.26.0` | `4.26.0` | ✅ |
| `attrs` | `==26.1.0` | `26.1.0` | ✅ |
| `jsonschema-specifications` | `==2025.9.1` | `2025.9.1` | ✅ |
| `referencing` | `==0.37.0` | `0.37.0` | ✅ |
| `rpds-py` | `==2026.6.3` | `2026.6.3` | ✅ |
| `typing-extensions` | `==4.16.0 ; python_version < '3.13'` | **absent** | ✅ — see marker note below |
| `rfc3339-validator` | `==0.1.4` | `0.1.4` | ✅ |
| `six` | `==1.17.0` | `1.17.0` | ✅ |

**Zero drift.** No package was added to, removed from, or re-pinned within the closure.

**Marker note — `typing-extensions` is correctly absent, not missing.** The running interpreter is CPython 3.14.2, and the manifest declares `typing-extensions==4.16.0 ; python_version < '3.13'`. Because `3.14 >= 3.13`, pip correctly does not install it on this interpreter. This is the same marker behaviour ET-026 S2 already documented (pip evaluates markers against the *running* interpreter, not a target version). It is not reported here as a missing or broken dependency, and no package was installed to "fix" it.

**Remaining installed packages** (7): `colorama`, `iniconfig`, `packaging`, `pip`, `pluggy`, `Pygments`, `pytest` — the pre-existing test-tooling set, unrelated to the ADR-0008 closure. Total: 7 applicable closure members (`typing-extensions` correctly absent) + 7 tooling packages = 14, matching the count already on record from ET-026 S2.

## 2. Schema `$ref` / dynamic-reference / `format` inventory

**Method:** A programmatic, read-only walk of the parsed JSON document at `schemas/knowledge/aggregated_knowledge_record.schema.json`, recording every occurrence of `$ref`, `$dynamicRef`, `$recursiveRef`, `$dynamicAnchor`, `$recursiveAnchor`, and `format`. No validator was built against any record; this is a scan of the schema document's own structure only.

### `$ref` occurrences — expected exactly 6, all `#/$defs/...`

| Schema location | Value |
|---|---|
| `/properties/knowledge_references/items` | `#/$defs/knowledge_reference` |
| `/properties/source_registry_references/items` | `#/$defs/source_reference` |
| `/properties/citation_references/items` | `#/$defs/citation_reference` |
| `/properties/coverage_declarations/items` | `#/$defs/coverage` |
| `/properties/gap_declarations/items` | `#/$defs/gaps` |
| `/properties/provenance` | `#/$defs/provenance` |

**Count: 6. All six match `#/$defs/...` exactly.** This reproduces the RCR-002 audit byte for byte.

### Dynamic-reference keywords — expected 0

`$dynamicRef`, `$recursiveRef`, `$dynamicAnchor`, `$recursiveAnchor`: **0 occurrences of any of the four**, confirmed by the same walk.

### `format` occurrences — expected exactly 1

| Schema location | Value |
|---|---|
| `/properties/generated_at` | `date-time` |

**Count: 1.** No other `format` constraint exists anywhere in the schema.

## 3. Metaschema conformance

**Method:** `jsonschema.Draft202012Validator.check_schema(schema)` — a static syntax check of the schema document against the Draft 2020-12 metaschema. This does not construct a validator for use against any Aggregation record, does not resolve the six local `$ref` occurrences against instance data, and involves no network I/O: the Draft 2020-12 metaschema is bundled offline by `jsonschema-specifications` and resolved by `referencing` entirely in-process.

| Check | Result |
|---|---|
| `$schema` declared | `https://json-schema.org/draft/2020-12/schema` |
| `Draft202012Validator.check_schema(schema)` | **PASS** — no exception raised; the schema conforms to the Draft 2020-12 metaschema |

## What S1 completed vs. what remains not started

| Stage | Status |
|---|---|
| **S1 — this record** | **Completed 2026-07-22.** Dependency closure re-verified with zero drift; schema `$ref` / dynamic-reference / `format` inventory reproduced exactly; schema passes Draft 2020-12 metaschema check. |
| S2 — fixed local schema loading, module-level validator | **NOT STARTED.** No schema-loading code exists yet in `war_pro/knowledge/aggregation.py`. |
| S3 — `FormatChecker` / `date-time` fail-closed | **NOT STARTED.** |
| S4 — schema findings wired into `validate()` | **NOT STARTED.** |
| S5 — equivalence and removal matrix | **NOT STARTED.** |
| S6 — full constraint coverage, six-reference traversal, no-network proof | **NOT STARTED.** The socket-blocked traversal proof required by REQ-11907 is explicitly S6 work and was not attempted here. |
| S7 — Completion Report, IR-022 submission | **NOT STARTED.** No Completion Report exists. No IR-022 evidence, verification result, decision, or recommendation has been recorded. |

## Explicitly not done at S1

- No package was installed, upgraded, downgraded, or removed.
- `pyproject.toml` and `requirements-et026.txt` are unchanged.
- `wheelhouse/` was not built, rebuilt, or touched; it remains a local, untracked artifact.
- No file under `schemas/` was changed.
- `war_pro/knowledge/aggregation.py` was not modified; no schema-loading code, validator, or call site was added.
- `tests/test_knowledge_aggregation.py` was not modified.
- No socket-blocked six-reference traversal proof was attempted (S6 obligation).
- No Completion Report, IR-022 evidence, verification result, decision, or recommendation was recorded.

## Traceability

REQ-11905 (closure reused unmodified), REQ-11906 (fixed schema path, re-verified indirectly by confirming the schema file's content and location are unchanged), REQ-11907 (local-`$ref` inventory re-confirmed; full six-reference traversal deferred to S6); ET-027 S1; RCR-002 (`9ade957`); ADR-0008 (`ae69bfe`); reviewed under IR-022.

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-22 | Initial ET-027 S1 re-verification record. Dependency closure and schema `$ref`/format inventory reproduced with zero drift. No installation, manifest, schema, code, or test change. S2 through S7 not started. |
