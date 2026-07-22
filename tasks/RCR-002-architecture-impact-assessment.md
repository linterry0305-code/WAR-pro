# RCR-002 Architecture Impact Assessment

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | RCR-002-AIA |
| Status | **Approved** |
| Date | 2026-07-22 |
| Owner | Chief Architect |
| Governing process | GOV-003 `requirement-change-process.md` step 2 |
| Governing decision | ADR-0008, Accepted 2026-07-22, commit `ae69bfe` |
| Related change request | RCR-002 |

## Purpose

Record the architecture impact of RCR-002 itself, and the impact its authorized requirement baseline anticipates for a future, separately authorized ET-027.

## Impact of RCR-002

Document-only. RCR-002 changes no code, no schema, no manifest, no test. It creates new requirement identifiers and revises two specification documents (`AGG-V11-REQ-001`, `AGG-V11-VALIDATION-001`). No architecture impact beyond documentation.

## Impact anticipated for a future ET-027 (not authorized here)

**Low and contained — same class of impact ADR-0008 already accepted for the first pilot, plus one incremental item this AIA flags explicitly:** the **approved local-`$ref` condition** in RCR-002 is a narrower interpretation of ADR-0008 §14's "self-contained" language than the first pilot needed, because the first pilot's schema happened to have zero `$ref`. This AIA records that interpretation as an approved boundary condition, not a reopening of ADR-0008: the intent that no external resolver or registry lookup, no relative-file reference, no HTTP/HTTPS retrieval, and no externally sourced schema document may be reachable is preserved unchanged; only the literal absence of any `$ref` character is relaxed, and only for same-document `#/$defs/...` forms.

| Boundary | Assessment |
|---|---|
| Layer dependency direction | Unchanged. A future `war_pro/knowledge/aggregation.py` schema call site would depend only on the already-approved `jsonschema` closure, external to the internal package graph. |
| Contracts and schemas | Unchanged. No `$id`, `schema_version`, record shape, or public interface would be modified; no file under `schemas/` would be touched. |
| v1.0 frozen path | Untouched by this RCR or by anything it authorizes. |
| Runtime boundary | EDS-RUNTIME-001 prohibitions remain in force, subject to the local-`$ref` boundary condition above, which a future ET-027 must prove by test — traversing every one of the schema's six permitted local references while network-socket construction is blocked — not by inspection alone. |
| Research Record contract | Untouched. ET-026 / IR-021 remain Closed / Approved and are not reopened by this pilot. |

## Backward compatibility

**Maintained**, anticipated for a future implementation. No persistent state, serialization format, or record shape changes, so no migration plan would be required under GOV-003 normative statement 7. The only anticipated behavioural change is that Aggregation records invalid under the published schema, which currently pass, would be rejected — a tightening of an already-published contract, not a breaking change.

## Constraints

Any future change that introduces cross-file `$ref`, a remote or dynamic reference, an external or caller-configurable schema resolver, a schema registry, schema version negotiation, or an extension of schema execution beyond the Aggregation Contract requires separate authorization and a new architecture decision. The local-`$ref` condition approved here is scoped to the Aggregation Contract schema exactly as it exists on 2026-07-22 and does not extend to any other schema.

## Acceptance criteria

- Architecture impact is recorded as contained rather than `None`, citing ADR-0008.
- The local-`$ref` condition is explicitly recorded as approved by Product Owner and Architecture Review, not self-approved by this document.
- Layer dependencies, contracts, and the v1.0 frozen path are confirmed unaffected by any future delivered implementation, re-confirmed against that implementation before a future IR-022, mirroring the pattern ET-026-AIA used.
- The runtime boundary inspection for a future implementation shows no network capability introduced by validation, proven by the full-traversal test the local-`$ref` condition requires.

## Traceability

REQ-11901 through REQ-11908; RCR-002; ADR-0008; EDS-RUNTIME-001; GOV-003; GOV-005.

## Revision history

| Version | Date | Change |
| --- | --- | --- |
| 1.0.0 | 2026-07-22 | Approved alongside RCR-002 by Product Owner and Architecture Review. Architecture impact recorded as Low and contained; the local-`$ref` boundary condition approved as a narrower, explicitly scoped reading of ADR-0008 §14. No implementation authorized. |
