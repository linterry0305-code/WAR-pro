# DOC-004 ??WAR Pro Requirements Catalog

## Document Metadata

| Field | Value |
|---|---|
| Document ID | DOC-004 |
| Version | 1.1.0 |
| Status | Approved — baseline retained; deferred scope remains explicit |
| Owner | Chief Architect |
| Approver | Product Owner |
| Last updated | 2026-07-18 |
| Related documents | DOC-000 to DOC-105 |

## Purpose and Scope

This catalog is the authoritative registry for Foundation Requirement IDs. Requirement IDs are immutable identifiers: a retired ID shall never be reassigned to a different meaning.

## Normative Requirements

| ID | Summary | Source |
|---|---|---|
| REQ-00001..00004 | Product boundary, user responsibility, traceability, MVP focus | DOC-000 |
| REQ-00005..00027 | Specification governance, traceability, gates, AI safety | DOC-002 |
| REQ-00028..00032 | Foundation document governance, precedence, impact assessment | DOC-100 |
| REQ-00033..00039 | Architecture Milestone A2, design review, and review package governance | ADR-0003, A2-001, GOV-005, GOV-006 |
| REQ-00040..00044 | Interface First, module design cards, directional dependencies, Change Impact, and DR-001 package governance | ADR-0004, DR-001-A..D |
| REQ-00045..00048 | Design Traceability, dependency direction, interface stability, and Gate 3 review package governance | ADR-0005, DR-001-B..C, DR-002-A..G |
| REQ-00049..00052 | ADR lifecycle, interface versioning, breaking-change, and Gate 3 authorization governance | ADR-0006, GOV-007, GATE-003-REVIEW |
| REQ-01001..01007 | Architecture flow, separation, modularity, fail-closed behaviour | DOC-001 |
| REQ-01008..01012 | Layer dependency direction and future-layer scope control | DOC-101 |
| REQ-02001..02008 | Data acquisition, raw preservation, validation, snapshots, catalog, failure handling | DOC-102 |
| REQ-03001..03010 | Evidence object, provenance, quality, freshness, conflict, coverage | DOC-103 |
| REQ-04001..04008 | Knowledge sources, citation, approval, versioning, independence, disclosure | DOC-104 |
| REQ-05001..05007 | Cross-layer contracts, integration, traceability, compatibility, migration, scope control | DOC-105 |
| REQ-11801..11808 | Research Record schema runtime validation baseline: schema as the source of truth for structure, Python for semantics, `FormatChecker` and `date-time` registration, approved dependency closure, closed schema path set, no remote `$ref` or network I/O, installation integrity | RCR-001, ADR-0008, RES-V11-REQ-001, RES-V11-VALIDATION-001 |
| REQ-11901..11908 | Aggregation Contract schema runtime validation baseline: schema as the source of truth for structure, Python for cross-field/cross-array semantics and ET-020 evidence, `FormatChecker` and `date-time` registration, unmodified reuse of the approved dependency closure, closed schema path set, local `#/$defs/...` fragment `$ref` permitted with all remote/dynamic forms prohibited, equivalence-proof-before-removal discipline | RCR-002, ADR-0008, AGG-V11-REQ-001, AGG-V11-VALIDATION-001 |
| REQ-12001..12008 | D5 Aggregation provenance transfer baseline: explicit field mapping, reference-only semantics, fail-closed absence/contradiction handling, preservation of ET-020/REQ-11903/hash/determinism, and isolation from v1.0/runtime dependencies | RCR-003, RES-V11-REQ-001, RES-V11-VALIDATION-001 |

## Informative Notes

Detailed wording is owned by the source document. This catalog is an index, not a competing specification.

## Constraints

- Requirements for Review, Decision, and Presentation are `TBD` until their respective specifications exist.
- REQ-11801..11808 is an **authorized requirement baseline with implementation not started**. Registration here does not authorize creating ET-026 or IR-021, nor any implementation.
- The v1.1 blocks REQ-116xx and REQ-117xx were allocated by ET-024 and ET-025 and recorded in GOV-001 without being registered here. **Backfilling them remains an open governance item and is not resolved by RCR-001**, because it would reach into the baselines of two closed tasks.
- REQ-11901..11908 is an **authorized requirement baseline with implementation completed and IR-022 closed**.
- REQ-12001..12008 is an **authorized requirement baseline with implementation not started**. Registration here does not authorize creating ET-028 or IR-023, nor any implementation.
- Test identifiers, deployment requirements, and approver identity records are `TBD`.

## Acceptance Criteria

- Every normative statement in DOC-000 through DOC-105 is represented by a unique Requirement ID.
- No identifier is assigned to multiple meanings.

## Traceability

This document is the top-level input to the traceability matrix required by REQ-00009 through REQ-00011.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0-draft | 2026-07-18 | Initial Foundation requirement registry. |
| 1.1.0-draft | 2026-07-19 | Added REQ-00033..00039 for A2 and review governance. |
| 1.2.0-draft | 2026-07-19 | Added REQ-00040..00044 for Interface First and DR-001 governance. |
| 1.3.0-draft | 2026-07-19 | Added REQ-00045..00048 for DR-002 and Gate 3 review governance. |
| 1.4.0-draft | 2026-07-19 | Added REQ-00049..00052 for ADR lifecycle, interface versioning, and Gate 3 authorization. |
| 1.5.0 | 2026-07-22 | Registered REQ-11801..11808 under RCR-001. Requirement baseline only; implementation not started. Recorded the open REQ-116xx and REQ-117xx registration gap. |
| 1.6.0 | 2026-07-22 | Registered REQ-11901..11908 under RCR-002. Requirement baseline only; implementation not started. |
| 1.7.0 | 2026-07-22 | Registered REQ-12001..12008 under approved RCR-003. Requirement baseline only; ET-028 / IR-023 implementation not started. |




