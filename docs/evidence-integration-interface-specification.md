# Evidence Integration Interface Specification

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | EVD-INT-001 |
| Version | 1.0 |
| Status | Approved — design baseline |
| Owner | Chief Architect |
| Related task | ET-013 |
| Related ADR | ADR-0007 (Accepted) |
| Stability | Experimental |

## Purpose

Define technology-neutral logical contracts for future read-only Evidence Integration.

## Scope

This document describes contract fields and responsibilities only. It is not code, a concrete JSON Schema, an API specification, or an implementation authorization.

## Normative Statements

1. Every Evidence Input SHALL reference an existing source contract and source object identifier.
2. An Evidence Provider SHALL consume an Evidence Input and produce an Evidence Package without modifying source content.
3. An Evidence Package SHALL preserve all supplied provenance and SHALL identify unavailable fields as `null` or `TBD`; it SHALL NOT infer missing source facts.
4. Compatibility, validation, classification, and integrity values in an Evidence Package SHALL be copied from supplied source results, not recomputed.

## Informative Notes

Field names below are logical names. A separately authorized Evidence implementation may define concrete language types under this accepted contract.

## Logical Contract: Evidence Input

| Field | Meaning | Source rule |
| --- | --- | --- |
| `source_contract_id` | Identifier of the public result contract | Required |
| `source_object_type` | Logical type, such as Validation Report or Compatibility Report | Required |
| `source_identifier` | Source object or target identifier | Required |
| `source_observed_at` | Source report timestamp when available | Nullable; never inferred |
| `source_payload` | Immutable logical view of supplied result | Required; read-only |
| `provenance_reference` | Origin reference or contract path | Required |

## Logical Contract: Evidence Provider

| Interface | Input | Output | Responsibility | Forbidden behavior |
| --- | --- | --- | --- | --- |
| `IF-EVD-001` | One or more Evidence Inputs | Evidence Package | Read-only conversion with provenance preservation | Revalidation, compatibility calculation, mutation, persistence, external fetch |

## Logical Contract: Evidence Package

| Field | Meaning | Rule |
| --- | --- | --- |
| `package_id` | Stable identifier for the package | Required; generation strategy is `TBD` for ET-014 |
| `generated_at` | Explicit package generation timestamp | Required |
| `evidence_items` | Ordered read-only evidence entries | Required; stable source ordering |
| `provenance` | Source contract and source reference per item | Required |
| `coverage` | Declared source coverage only | Required; no inferred coverage score |
| `unavailable_fields` | Explicitly unavailable source facts | Required when applicable |

## Metadata Contract

| Metadata | Rule |
| --- | --- |
| Contract version | Required for every future concrete contract. |
| Stability | Starts Experimental under GOV-007 until an explicit review promotes it. |
| Provenance | Must be traceable to a public source contract; private Data internals are prohibited. |
| Immutability | A future Evidence implementation must expose read-only package values. |
| Compatibility | A future Evidence implementation must follow GOV-007; breaking changes require the established governance process. |

## Constraints

- No concrete interface, Schema, repository, API, service, pipeline, or provider implementation is created by this specification.
- No Evidence Package field may become a new source of Validation, Compatibility, Classification, Integrity, or investment decision logic.
- Knowledge contract fields are deliberately absent to maintain independent upstream inputs.

## Acceptance Criteria

- IF-EVD-001 is sufficient for a future adapter/provider implementation without Data internal access.
- Provenance, immutability, unavailable-information, and compatibility-versioning rules are explicit.
- Contract stays technology-neutral and has no executable artifact.

## Traceability

| Requirement | Contract response |
| --- | --- |
| REQ-00040..REQ-00044 | Interface-first, directional dependencies, and change-impact discipline |
| REQ-00049..REQ-00052 | Stability and interface-versioning governance |
| REQ-03001..REQ-03010 | Evidence provenance, freshness availability, and coverage boundaries |
| REQ-05001..REQ-05007 | Integration contract traceability |

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 0.1-proposed | 2026-07-19 | Initial logical Evidence Integration contract. |


