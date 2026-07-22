# RCR-002 - Authorize Aggregation Contract Schema Runtime Validation Pilot

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | RCR-002 |
| Type | Requirement Change Request |
| Status | **Approved** |
| Approved date | 2026-07-22 |
| Approved by | Product Owner and Architecture Review |
| Owner | Chief Architect |
| Governing process | GOV-003 `requirement-change-process.md` |
| Governing decision | ADR-0008, Accepted 2026-07-22, commit `ae69bfe` |
| Related tasks | ET-024 (Closed — IR-019 approved); ET-026 (Closed — IR-021 approved); future ET-027 / IR-022 (not created) |
| Related documents | AGG-V11-001, AGG-V11-VALIDATION-001, AGG-V11-REQ-001, DOC-004, GOV-001, EDS-001, EDS-VAL-001, EDS-RUNTIME-001, DR-002-G |
| New requirements | REQ-11901 through REQ-11908 |

## Purpose

Authorize the requirement baseline for the second ADR-0008 pilot — the Aggregation Contract — so a future ET-027 may modify artifacts of the closed ET-024 without violating the closed-task boundary. This mirrors RCR-001's role for ET-026, and does not authorize implementation.

## What this change request authorizes

RCR-002 authorizes **authoritative document updates only**, specifically:

1. Creation of REQ-11901 through REQ-11908 as new, immutable requirement identifiers.
2. `spec/knowledge/v1.1-aggregation-requirements.md` (`AGG-V11-REQ-001`) — add REQ-11901 through REQ-11908.
3. `spec/knowledge/v1.1-aggregation-validation-report.md` (`AGG-V11-VALIDATION-001`) — record the Aggregation schema/Python responsibility boundary this document establishes.
4. `spec/04-requirements-catalog.md` (`DOC-004`) — register the new requirement block.
5. `spec/governance/traceability-matrix.md` (`GOV-001`) — register the new requirement block.
6. This change request (`RCR-002`) and its architecture impact assessment (`RCR-002-AIA`) — the two documents themselves.
7. **The approved local-`$ref` condition** for the future pilot's retrieval and network boundary, recorded under Retrieval and network boundary below.

## What this change request does NOT authorize

**Implementation remains unauthorized.** Specifically, RCR-002 does not authorize:

- Creating ET-027 or IR-022.
- Changing `war_pro/knowledge/aggregation.py` or any other Python module.
- Changing `tests/test_knowledge_aggregation.py` or any other test.
- Changing `pyproject.toml`, declaring any dependency, or installing any package. No new dependency is anticipated — the existing eight-package closure applies unmodified — but none is authorized here either way.
- Changing any file under `schemas/`, including `schemas/knowledge/aggregated_knowledge_record.schema.json`.
- Touching ET-018 through ET-023, the Data Adapter foundations, or any of their schemas or tests.
- Touching the v1.0 frozen path: `war_pro/data`, `war_pro/evidence`, `war_pro/presentation`, and their schemas and tests.
- Touching `war_pro/research/` or the Research Record contract, which ET-026 already closed. Reopening it is out of scope.
- D5, the proposal to carry Aggregation non-action provenance flags into the Research Record. D5 is unrelated to this pilot and remains a separate, unauthorized item.
- Creating CI configuration or deciding lockfile policy, both of which remain `TBD` under DR-002-G normative statement 4.

A separate authorization is required before ET-027 and IR-022 may be created.

## Rationale

EDS-VAL-001 requires that validation "SHALL consume existing authoritative rules where they exist" and "MUST NOT create a second interpretation of the same contract." The Aggregation Contract currently has two interpretations: the published JSON Schema (`schemas/knowledge/aggregated_knowledge_record.schema.json`) and the hand-written `AggregatedKnowledgeValidator`.

A read-only pre-implementation audit conducted 2026-07-22 verified that the schema declares **68 keyword occurrences** capable of independently raising a `jsonschema` validation error, consisting of **33 `type`** declarations and **35 non-`type`** structural/format constraints (the same counting method ADR-0008 and ET-026 use). Of the 35 non-`type` constraints, at least six are enforced by the schema today but enforced nowhere in the running Python validator — `aggregation_id` pattern, `generated_at` format, the nested `knowledge_content_hash` / `source_metadata_hash` patterns, nested `contract_version` consts, `citations` `minItems`, and nested `additionalProperties` — matching, item for item, the unenforced-constraint list ADR-0008's own Context section already recorded before ET-026 began. Beyond this verified unenforced set, several further Python checks *appear* structurally duplicated with schema constraints on inspection. **That impression is not a settled requirement baseline.** The exact equivalence between each Python check and its candidate schema constraint — including byte-level pattern comparison and falsy-lookalike probing, the standard ET-026 S6 already established — and the resulting removal set are a **future ET-027 obligation**, to be proven check by check before any Python code is deleted, not assumed here. REQ-11908 below makes this an explicit normative rule.

ADR-0008 approved this as the intended second pilot but explicitly deferred authorization: "`schemas/knowledge/aggregated_knowledge_record.schema.json` is the intended second pilot but is explicitly out of scope for the first Engineering Task... Extension beyond the pilot requires a separate authorization referencing this ADR." RCR-001 independently confirmed this by explicitly excluding "the Aggregation contract" and "the second pilot" from its own authorization. RCR-002 is that separate authorization step.

## Affected closed items

| Item | Status | Effect |
| --- | --- | --- |
| ET-024 | **Remains Closed — IR-019 approved** | Its engine, validator, tests, and specification are in the future implementation scope. Its closed status is not reopened or reverted by RCR-002. |
| IR-019 | **Remains Approved** | Its recorded evidence, 12 focused and 110 full regression, stays as the record of that review round. |
| REQ-11601 through REQ-11610 | Closed — IR-019 approved | **Identity and meaning preserved, unchanged by RCR-002.** The pilot changes how structure is validated, not what is required. |
| AGG-V11-VALIDATION-001 | Revised by RCR-002 | Adds the schema execution boundary section, mirroring the revision RCR-001 made to RES-V11-VALIDATION-001. |
| AGG-V11-REQ-001 | Revised by RCR-002 | Adds REQ-11901 through REQ-11908. |
| DOC-004, GOV-001 | Approved | Extended with the new requirement block. |
| ET-026 / IR-021 | **Remains Closed — IR-021 approved** | Unrelated contract (Research Record). Not reopened, not a dependency of this pilot beyond providing a proven pattern. |

## Requirement identity

Per the identifier-immutability discipline RES-V11-REQ-001 and RCR-001 both establish:

- REQ-11601 through REQ-11610 **retain their identifiers and meaning**. They are not amended by RCR-002.
- The obligations this pilot introduces are **new normative statements** and therefore receive a new block: **REQ-11901 through REQ-11908**, recorded in full in `spec/knowledge/v1.1-aggregation-requirements.md`.
- The identifier range `REQ-119xx` was verified unused across the repository on 2026-07-22 (grep across every `spec/`, `tasks/`, and `adr/` markdown file; highest allocated block was REQ-11801–REQ-11808 from RCR-001). These identifiers must never be reassigned to a different meaning, including if the pilot is later rolled back.

## Validation responsibility boundary

Authoritative for any future implementation of this pilot. Derived from a line-by-line audit of `war_pro/knowledge/aggregation.py` against `schemas/knowledge/aggregated_knowledge_record.schema.json`, not from field-name inference.

| Rule class | Source of truth | Examples |
| --- | --- | --- |
| Field presence, type, enumeration, constant, pattern, format, array bounds, `additionalProperties` | **JSON Schema** | `version`/`content_hash` patterns, `contract_version` const, `generated_at` format `date-time`, `provenance` non-action constants, `knowledge_references` `minItems`, rejection of undeclared top-level fields |
| Cross-field and cross-array relationships | **Python semantic validation** | `source_registry_references` length and positional identity correspondence to `knowledge_references`; `citation_references` / `coverage_declarations` / `gap_declarations` length and `knowledge_id` multiset correspondence to `knowledge_references`; `provenance.constituent_validation` length and `(knowledge_id, source_registry_id)` multiset correspondence |
| Canonical identity | **Python semantic validation** | Deterministic `content_hash` recomputation over canonical material |
| Upstream validation evidence semantics | **Python semantic validation** | Every `provenance.constituent_validation[i].overall_status` must be exactly `valid` (ET-020 semantics) — the schema declares no `items` sub-schema for this array at all, so it cannot express this even in principle |
| Architectural boundary and fail-closed semantics | **Python semantic validation** | Refusing to return a valid artifact for an unproven contract state |

### Checks that must be retained in Python despite appearing structural

The published schema is **not strictly stronger** than the current Python validator, and is **weaker in some places Python already covers** (the six unenforced constraints under Rationale above). Because schema content modification is out of scope, the following checks have no schema equivalent and must survive any future implementation:

| Check | Why the schema does not cover it |
| --- | --- |
| `len(source_registry_references) == len(knowledge_references)` | JSON Schema has no construct for cross-property array-length equality |
| Positional correspondence: `knowledge_references[i].source_registry_id == source_registry_references[i].source_id` (and `.version`) | JSON Schema has no construct for positional cross-array field comparison |
| `content_hash` canonical recomputation | Not expressible as a declarative schema constraint |
| `provenance.constituent_validation` length equals `knowledge_references` length | Cross-property array-length equality |
| `provenance.constituent_validation[i].overall_status == "valid"` | The schema declares `constituent_validation` as `type: array, minItems: 2` only — no `items` sub-schema at all, so no member value can be constrained |
| `provenance.constituent_validation` `(knowledge_id, source_registry_id)` multiset matches `knowledge_references` | Cross-property multiset correspondence |
| `citation_references` / `coverage_declarations` / `gap_declarations` length equals `knowledge_references` length | Cross-property array-length equality |
| Their `knowledge_id` multiset matches `knowledge_references` | Cross-property multiset correspondence |

## Conditions on any future ET-027

These conditions derive from ADR-0008 where inherited unchanged, and from this pilot's own audit where new. They are recorded here as the requirement baseline. They do not authorize the work.

### Runtime dependency closure — inherited unchanged, no new decision needed

The eight-package closure approved by ADR-0008 and already declared in `pyproject.toml` `[project.dependencies]` applies without modification. No package may be added, removed, or re-pinned within this set without a new architecture decision. No new installation, wheelhouse build, or manifest change is anticipated for this pilot, because the closure is already project-wide rather than per-contract.

### Format enforcement — inherited unchanged

- `jsonschema.FormatChecker` must be enabled explicitly.
- The schema declares exactly one `format` constraint: `date-time` on `generated_at`. This is not optional to enforce — it was verified present by direct inspection, not assumed by analogy to the first pilot.
- Registration of the `date-time` checker must be asserted at runtime; absence must fail closed.
- An invalid `generated_at` must fail closed, proven by a test that recomputes the canonical `content_hash` first.

### Retrieval and network boundary — approved condition

Unlike the Research Record schema (zero `$ref`), the Aggregation schema contains **six `$ref` occurrences**, verified 2026-07-22, every one in the exact form `#/$defs/<name>` — a same-document fragment reference. No `$ref` value resolves outside the schema's own document: none is a relative file path, none is an `http://` or `https://` URI, and none names an externally sourced schema document. The same audit confirmed **zero** occurrences of `$dynamicRef`, `$recursiveRef`, `$dynamicAnchor`, or `$recursiveAnchor` anywhere in the schema.

A 2026-07-22 spot check, performed with the already-approved `jsonschema` package and with `socket.socket` patched to raise on construction, confirmed that resolving one such reference (into `$defs/provenance`) produces zero network calls. This is evidence that same-document fragment resolution is an in-memory operation, not evidence that every one of the six references was individually traversed under the same block — that stronger proof is future work, specified below.

**Approved local-`$ref` condition (Product Owner and Architecture Review, 2026-07-22):**

- Permitted: `$ref` values matching exactly `#/$defs/...` — same-document fragment references only.
- Prohibited, unchanged from ADR-0008: any external resolver or registry lookup; any relative-file reference; any HTTP or HTTPS retrieval; any externally sourced schema document; and every `$dynamicRef`, `$recursiveRef`, `$dynamicAnchor`, and `$recursiveAnchor`, regardless of target.
- A future ET-027 must prove this boundary by test, not by inspection alone: the test must **traverse every one of the schema's six permitted local references** — not a single spot check — while `socket.socket` (or an equivalent network-construction primitive) is blocked, and must assert zero network I/O across that full traversal. It must also assert, by scanning the raw schema document, that no `$ref` value exists outside the `#/$defs/...` form and that none of the four dynamic-reference keywords is present.

### Installation integrity — not applicable

No new package installation is anticipated. If a future architecture decision changes the dependency closure, installation integrity conditions equivalent to ADR-0008's would apply again at that time.

### Regression and scope evidence

- The existing regression suite (156 passed as of this audit, commit `4ee57be`) must pass; new tests are counted separately.
- No file under `war_pro/data`, `war_pro/evidence`, or `war_pro/presentation` may be touched.
- No file under `schemas/` may be touched.
- No file under `war_pro/research/` may be touched.
- Architecture Impact must be recorded as contained, not `None`, citing ADR-0008 and RCR-002-AIA.
- No Python structural check may be removed without a documented, line-by-line equivalence proof against the specific schema constraint it is claimed to duplicate (REQ-11908).

## Impact summary

| Dimension | Assessment |
| --- | --- |
| Architecture | Low and contained; see `RCR-002-architecture-impact-assessment.md` |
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
| Basis | ADR-0008 Accepted at commit `ae69bfe`; this pilot's own 2026-07-22 conformance audit |
| Scope of approval | Authoritative requirement and specification documents only, including the local-`$ref` boundary condition above |
| Explicitly not approved | Creation of ET-027 or IR-022, and any implementation |

This decision was issued by Product Owner and Architecture Review. It is not, and has never been, self-declared by the implementer who drafted this request.

## Next steps

1. ~~Product Owner and Architecture Review decide RCR-002.~~ **Done, 2026-07-22: Approved**, including the local-`$ref` boundary condition.
2. Obtain a separate authorization to create ET-027 and IR-022, per the same two-step process ADR-0008 and RCR-001 used for the first pilot. **Not granted by RCR-002.**
3. Only then may implementation begin, under IR-022 review per GOV-005.

## Open governance item carried forward

Same as RCR-001: DOC-004 registers Foundation requirement ranges up to REQ-05001..05007 and states Research/Knowledge requirement ranges are `TBD`. The v1.1 blocks REQ-116xx, REQ-117xx, and REQ-118xx were allocated by ET-024, ET-025, and RCR-001 and recorded in GOV-001 without full DOC-004 registration until RCR-001 registered its own block. RCR-002 registers only its own block, REQ-11901 through REQ-11908. Backfilling the earlier ranges into DOC-004 remains open and is not resolved here.

## Traceability

| Requirement | RCR-002 response |
| --- | --- |
| REQ-11901..11908 | Created by this change request |
| REQ-11601..11610 | Identity and meaning preserved |
| GOV-003 | Change request, impact assessment, ADR reference, approval, specification and DOC-004 update, GOV-001 update |
| EDS-VAL-001 | Removes the prohibited second interpretation of the same contract |
| EDS-RUNTIME-001 | Local-`$ref` boundary condition keeps the network-call prohibition intact |
| ADR-0008 | Implements the second-pilot extension the accepted decision anticipated but did not itself authorize |

## Revision history

| Version | Date | Change |
| --- | --- | --- |
| 1.0.0 | 2026-07-22 | Approved by Product Owner and Architecture Review after one review-and-correction round (constraint-count wording, local-`$ref` terminology, and authorized-document scope corrected before approval). Requirement baseline and the local-`$ref` boundary condition approved; implementation and ET-027 / IR-022 creation remain unauthorized. |
