# ET-026 Architecture Impact Assessment

| Metadata | Value |
|---|---|
| Task | ET-026 |
| Status | **Confirmed against delivered implementation — pending IR-021 review** |
| Governing standard | EDS-001 |
| Governing decision | ADR-0008, Accepted 2026-07-22, commit `ae69bfe` |
| Requirement authorization | RCR-001, Approved 2026-07-22, commit `4fb204d` |

## Purpose

Assess whether ET-026 changes approved architecture, layer dependencies, or v1.0 behaviour. Produced at planning time; to be re-confirmed against the delivered implementation before IR-021.

## Assessment

**Architecture impact: Low and contained. It is not `None`.**

ET-022 through ET-025 each recorded `None`. ET-026 must not copy that wording, for three reasons:

1. **The source of truth for structural validation moves.** Assigning structure to JSON Schema and semantics to Python is a normative responsibility reassignment, not an implementation detail.
2. **The project acquires its first third-party runtime dependency.** The pure-standard-library property of the runtime ends permanently.
3. **A natively compiled package enters the runtime.** `rpds-py` is built from Rust and publishes no sdist, which changes environment portability and offline setup.

The architectural judgement on all three was made in ADR-0008 and accepted on 2026-07-22. ET-026 cites that decision; it does not re-argue it, and IR-021 does not re-open it.

## Boundary assessment

| Boundary | Assessment |
|---|---|
| Layer dependency direction | Unchanged. `war_pro.research` depends on the public Aggregation validator and on `war_pro.platform`. The new dependency is external to the package graph, not a new internal layer edge. |
| Knowledge and Evidence independence | Unchanged. No new cross-layer dependency is created. |
| v1.0 frozen path | Untouched. `war_pro/presentation` depends only on `data`, `evidence`, and `platform`; `war_pro/evidence` depends only on `data` and `platform`. Neither imports `knowledge` or `research`. |
| ET-024 and the Aggregation contract | Untouched. The second pilot remains unauthorized. |
| Contracts and schemas | Unchanged. No `$id`, `schema_version`, record shape, or public interface is modified, and no file under `schemas/` is edited. |
| Runtime boundary | EDS-RUNTIME-001 prohibitions remain in force. Schema execution must not become a network egress path: closed in-repository path set, no remote `$ref`, no HTTP retrieval, no dynamic URI, no caller-supplied schema, and no network I/O during validation. |

## Confirmation against delivered implementation

This assessment was produced at planning time, before S1. It is confirmed here against the ET-026 implementation delivered through S7 (commits `1086e19` through `44f9c44`), as this document's own Purpose requires before IR-021.

| Boundary | Confirmed against delivered code |
|---|---|
| Layer dependency direction | Confirmed unchanged. `war_pro/research/foundation.py` imports only `war_pro.knowledge.aggregation` and `war_pro.platform` from the internal package graph; the eight-package `jsonschema` closure is external to it. |
| Knowledge and Evidence independence | Confirmed unchanged. No commit under ET-026 touches `war_pro/knowledge/` or `war_pro/evidence/`. |
| v1.0 frozen path | Confirmed untouched. No ET-026 commit touches `war_pro/data`, `war_pro/evidence`, `war_pro/presentation`, or their schemas or tests. |
| ET-024 and the Aggregation contract | Confirmed untouched. No ET-026 commit touches `war_pro/knowledge/aggregation.py` or `schemas/knowledge/aggregated_knowledge_record.schema.json`. |
| Contracts and schemas | Confirmed unchanged. No ET-026 commit touches any file under `schemas/`; `schemas/research/research_record.schema.json` `$id` and `schema_version` are unchanged, verified by `test_research_schema_is_versioned`. |
| Runtime boundary | Confirmed held. Static AST import scan of `war_pro/research/foundation.py` finds no network-capable module; `test_s7_validation_and_build_perform_no_network_io` and `test_s7_schema_declares_no_ref_or_dynamic_resolution_keywords` both pass. Full detail in `tasks/ET-026-completion-report.md` Runtime Boundary section. |
| Third-party dependency and native package | Confirmed as anticipated. `jsonschema` and its declared transitive closure are now mandatory runtime dependencies in `[project.dependencies]`; `rpds-py` is the one compiled, Rust-built package in the closure, installed from a pre-verified Windows wheel with no local toolchain required. This is the change ADR-0008 already accepted, not a new one. |

**Architecture impact remains Low and contained, confirmed rather than revised.** No boundary assessed above changed as a result of implementation; the delivered code matches the boundaries this assessment predicted at planning time. This confirmation does not reopen ADR-0008 — the architectural judgement was made there and is cited, not re-argued, here.

## Backward compatibility

**Maintained.** No persistent state, serialization format, or record shape changes, so no migration plan is required under GOV-003 normative statement 7. The only behavioural change is that records invalid under the published schema, which currently pass, will be rejected. That is a tightening of an already-published contract.

## Constraints

Any future change that introduces cross-file `$ref`, a schema registry, a schema resolver, schema version negotiation, a general-purpose validation framework, or an extension of schema execution to another contract requires separate authorization and a new architecture decision.

## Acceptance criteria

- Architecture impact is recorded as contained rather than `None`, citing ADR-0008.
- Layer dependencies, contracts, and the v1.0 frozen path are confirmed unaffected by the delivered implementation.
- The runtime boundary inspection shows no network capability introduced by validation.

## Traceability

REQ-11801 through REQ-11808; ET-026; IR-021; RCR-001; ADR-0008; EDS-RUNTIME-001; GOV-003; GOV-005.

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-22 | Initial planning-time assessment. No implementation performed. |
| 1.1.0 | 2026-07-22 | Confirmed against the delivered ET-026 implementation (S1 through S7, commits `1086e19` through `44f9c44`) at S8. Every boundary in the planning-time assessment is confirmed unchanged by the delivered code. Architecture impact remains Low and contained; ADR-0008 is not reopened. |
