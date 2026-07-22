# ET-027 Architecture Impact Assessment

| Metadata | Value |
|---|---|
| Task | ET-027 |
| Status | **Closed -- IR-022 approved** |
| Governing standard | EDS-001 |
| Governing decision | ADR-0008, Accepted 2026-07-22, commit `ae69bfe` |
| Requirement authorization | RCR-002, Approved 2026-07-22, commit `9ade957` |

## Purpose

Assess whether ET-027 changes approved architecture, layer dependencies, or v1.0 behaviour. Produced at planning time; to be re-confirmed against the delivered implementation before IR-022.

## Assessment

**Architecture impact: Low and contained. It is not `None`.**

ET-022 through ET-025 each recorded `None`. ET-026 correctly did not, because it introduced the project's first third-party runtime dependency. ET-027 must not copy the `None` wording either, for two reasons, and is narrower than ET-026's impact for a third:

1. **The source of truth for Aggregation Contract structural validation moves.** Assigning structure to JSON Schema and semantics to Python, for this contract, is a normative responsibility reassignment, mirroring what ET-026 already did for the Research Record contract.
2. **Same-document local `$ref` resolution is exercised for the first time in an executed schema.** The Research Record schema had none; this schema's six `#/$defs/...` references are resolved in-process under the local-`$ref` boundary condition RCR-002 approved. This is a narrower reading of ADR-0008 §14 than the first pilot needed, and RCR-002 recorded that reading explicitly rather than leaving it implicit.
3. **Unlike ET-026, this pilot introduces no new runtime dependency and no new native package.** The eight-package closure is reused exactly as already declared and installed; no manifest change, installation, or wheelhouse build is anticipated. This makes ET-027's incremental architectural footprint narrower than ET-026's, not equivalent to it.

The architectural judgement on all three points was made in ADR-0008 and RCR-002 and is cited rather than re-argued here. ET-027 cites those decisions; it does not re-argue them, and IR-022 did not re-open them.

## Confirmation against delivered implementation

The delivered S1-S7 evidence confirms the assessment: no new dependency or package was introduced, the six local references were traversed under blocked socket construction, the schema remained unchanged, and the v1.0 frozen path and Research contract were untouched. Architecture / Implementation Review recorded IR-022 as **Approve (unconditional)** at evidence baseline `5912043`.

## Boundary assessment

| Boundary | Assessment |
|---|---|
| Layer dependency direction | Unchanged. `war_pro.knowledge.aggregation` depends on the public ET-020 validation pipeline and on `war_pro.platform`. The schema-execution dependency (`jsonschema` and its closure) is external to the package graph and already present, not a new internal layer edge. |
| Knowledge and Evidence independence | Unchanged. No new cross-layer dependency is created. |
| v1.0 frozen path | Untouched. `war_pro/presentation` depends only on `data`, `evidence`, and `platform`; `war_pro/evidence` depends only on `data` and `platform`. Neither imports `knowledge` or `research`. |
| Research Record contract | Untouched. ET-026 and IR-021 remain Closed / Approved and are not reopened by this pilot. |
| ET-018 through ET-023 | Untouched. The Data Adapter foundations and their schemas and tests are out of ET-027's Architecture Boundary. |
| Contracts and schemas | Unchanged. No `$id`, `schema_version`, record shape, or public interface is modified, and no file under `schemas/` is edited. |
| Runtime boundary | EDS-RUNTIME-001 prohibitions remain in force. Schema execution must not become a network egress path: closed in-repository path set, `$ref` resolution limited to the approved `#/$defs/...` local form, no HTTP retrieval, no dynamic URI, no caller-supplied schema, and no network I/O during validation — including while resolving all six local references, proven by full traversal under a blocked-socket test. |
| D5 | Untouched and unauthorized. Carrying Aggregation non-action provenance flags into the Research Record is unrelated to this pilot and remains a separate, unauthorized item. |

## Backward compatibility

**Maintained (anticipated).** No persistent state, serialization format, or record shape changes, so no migration plan is anticipated under GOV-003 normative statement 7. The only anticipated behavioural change is that Aggregation records invalid under the published schema, which currently pass, would be rejected. That is a tightening of an already-published contract.

## Constraints

Any future change that introduces cross-file `$ref`, a remote or dynamic reference, an external or caller-configurable schema resolver, a schema registry, schema version negotiation, or an extension of schema execution beyond the Aggregation Contract requires separate authorization and a new architecture decision. The local-`$ref` condition RCR-002 approved is scoped to this schema exactly as it exists as of RCR-002's approval and does not extend to any other schema, including a hypothetical third pilot.

## Acceptance criteria

- Architecture impact is recorded as contained rather than `None`, citing ADR-0008 and RCR-002.
- Layer dependencies, contracts, and the v1.0 frozen path are confirmed unaffected by the delivered implementation before IR-022.
- The runtime boundary inspection shows no network capability introduced by validation, including full six-reference `$ref` traversal proof.
- No new runtime dependency, package, pin, or installation is present in the delivered implementation.

## Traceability

REQ-11901 through REQ-11908; ET-027; IR-022; RCR-002; ADR-0008; EDS-RUNTIME-001; GOV-003; GOV-005.

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-22 | Initial planning-time assessment. No implementation performed. |
| 1.1.0 | 2026-07-22 | Re-confirmed against delivered S1-S7 implementation and IR-022 approval at baseline `5912043`. |
