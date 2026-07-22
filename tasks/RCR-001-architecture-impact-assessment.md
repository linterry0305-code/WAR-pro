# RCR-001 Architecture Impact Assessment

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | RCR-001-AIA |
| Status | Approved |
| Date | 2026-07-22 |
| Owner | Chief Architect |
| Governing process | GOV-003 `requirement-change-process.md` step 2 |
| Governing decision | ADR-0008, Accepted 2026-07-22, commit `ae69bfe` |
| Related change request | RCR-001 |

## Purpose

Record the architecture impact of RCR-001 itself, and the impact the authorized requirement baseline anticipates for a future, separately authorized implementation.

## Impact of RCR-001

**Architecture impact of this change request: None.**

RCR-001 updates authoritative requirement and specification documents. It creates no runtime capability, changes no module, contract, schema, interface, or dependency, and executes nothing.

## Anticipated impact of a future implementation

**Architecture impact: Low and contained. It is not `None`.**

ET-024 and ET-025 both recorded `Architecture impact: None`. A future implementation of this pilot must not copy that wording, for three reasons:

1. **The source of truth for structural validation rules moves.** Assigning structure rules to JSON Schema and semantic rules to Python is a normative responsibility reassignment, not an implementation detail.
2. **The project acquires its first third-party runtime dependency.** The pure-standard-library property of the runtime ends permanently.
3. **A natively compiled package enters the runtime.** `rpds-py` is built from Rust and publishes no sdist, which changes environment portability and offline setup.

The architectural judgement on all three was made in ADR-0008. A future implementation should cite that decision rather than re-argue it.

## Boundary assessment

| Boundary | Assessment |
| --- | --- |
| Layer dependency direction | **Unchanged.** `war_pro.research` depends on the public Aggregation validator and on `war_pro.platform`. The new dependency is external to the package graph, not a new internal layer edge. |
| Knowledge and Evidence independence | **Unchanged.** No new cross-layer dependency is created. |
| v1.0 frozen path | **Untouched.** `war_pro/presentation` depends only on `data`, `evidence`, and `platform`; `war_pro/evidence` depends only on `data` and `platform`. Neither imports `knowledge` or `research`. |
| ET-024 and the Aggregation contract | **Untouched.** The second pilot remains unauthorized. |
| Contracts and schemas | **Unchanged.** No `$id`, `schema_version`, record shape, or public interface is modified. |
| Runtime boundary | Preserved. EDS-RUNTIME-001 prohibitions remain, and the requirement baseline explicitly forbids remote `$ref`, HTTP retrieval, dynamic schema URIs, and any network I/O during validation. |

## Backward compatibility

**Maintained.**

- No persistent state, serialization format, or record shape changes, so no migration plan is required under GOV-003 normative statement 7.
- The only behavioural change anticipated in a future implementation is that records which are invalid under the published schema, and which currently pass, would be rejected. This is a tightening of an already-published contract, not a breaking change to it.

## Residual risks carried into any future implementation

| ID | Risk | Mitigation recorded in the requirement baseline |
| --- | --- | --- |
| A1 | Schema proves stricter than the current implementation, so existing records become invalid | Prove that every existing fixture satisfies the schema before tightening |
| A2 | Structural checks with no schema equivalent are deleted, causing a net loss of enforcement | RCR-001 names the two affected `aggregation_reference` checks that must be retained in Python |
| A3 | `date-time` enforcement silently does nothing because `rfc3339-validator` is absent | Mandatory closure, runtime assertion that the checker is registered, and an invalid-value acceptance test |
| A4 | The schema library becomes an unintended network egress path | Closed set of fixed in-repository schema paths; remote retrieval prohibited; no caller-supplied schema |
| A5 | The pinned install list is read as deciding lockfile policy | DR-002-G normative statement 4 keeps lockfile policy `TBD`; RCR-001 lists lockfile policy as out of scope |

## Acceptance criteria

- RCR-001 changes no code, test, schema, or manifest.
- The anticipated implementation impact is recorded as contained rather than `None`, with ADR-0008 cited.
- Layer dependencies, contracts, and the v1.0 frozen path are confirmed unaffected.

## Traceability

REQ-11801 through REQ-11808; RCR-001; ADR-0008; GOV-003; GOV-005; EDS-RUNTIME-001.

## Revision history

| Version | Date | Change |
| --- | --- | --- |
| 1.0.0 | 2026-07-22 | Initial RCR-001 architecture impact assessment. |
