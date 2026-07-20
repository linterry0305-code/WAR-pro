# ADR-0006 — Establish ADR Lifecycle and Interface Versioning Governance

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | ADR-0006 |
| Status | Accepted |
| Owner | Chief Architect |
| Effective date | 2026-07-19 |
| Related documents | DOC-002, GOV-005, ADR-INDEX, DR-001-B |
| Related requirements | REQ-00049 to REQ-00052 |

## Purpose

Record the governance additions approved as DR-002 comments: ADR lifecycle status and logical interface versioning/compatibility rules.

## Scope

This decision governs future ADR and interface evolution. It does not select a versioning library, API transport, serialization format, Concrete Schema, or implementation language.

## Normative Statement

The lifecycle and versioning rules in this ADR are binding on future design and implementation artifacts unless superseded by an approved ADR.

## Decision

1. ADRs SHALL use one lifecycle status: `Proposed`, `Accepted`, `Superseded`, or `Deprecated`.
2. An Accepted ADR remains effective until a later ADR explicitly supersedes or deprecates it.
3. Logical interfaces SHALL use a major/minor version identifier once Concrete implementation begins; pre-Gate-3 documents may state planned version `0.x` only.
4. Backward-compatible changes increment the minor version. A Breaking Change increments the major version and requires consumer impact analysis, migration/deprecation plan, and Design Review.
5. A Breaking Change is any change that removes or changes a required input, output, semantic guarantee, error behavior, security classification, or compatibility promise relied upon by an approved consumer.
6. Deprecated interface behavior SHALL remain documented with a replacement path and retirement condition until an approved removal decision.

## Informative Notes

`Experimental` interface stability can evolve more rapidly, but it does not remove the requirement to notify identified consumers or assess compatibility. Stability labels and version numbers serve different purposes.

## Alternatives Considered

| Alternative | Decision | Reason |
| --- | --- | --- |
| Keep a single generic ADR status | Rejected | Does not show whether an ADR remains authoritative. |
| Add lifecycle statuses and explicit supersession | Selected | Preserves a clear historical decision trail. |
| Let each module invent interface versioning | Rejected | Would make consumer compatibility inconsistent. |
| Use centralized logical versioning policy | Selected | Supports replacement and traceable evolution. |

## Impact Analysis

Future interface changes must identify direct consumers through the interface catalog. This should normally limit change assessment to the owner, direct consumers, and review/governance artifacts rather than unrelated modules.

## Constraints

- This ADR does not authorize Gate 3 implementation.
- Concrete schema and wire compatibility details remain deferred until Gate 3.
- No existing ADR is superseded by this decision.

## Acceptance Criteria

- ADR Index displays lifecycle status definitions and individual ADR status.
- An Interface Versioning Policy exists and is linked from the Interface Catalog.
- Requirements Catalog and Traceability Matrix contain REQ-00049 through REQ-00052.

## Traceability

| Requirement | Artifact |
| --- | --- |
| REQ-00049 | ADR lifecycle policy and ADR Index |
| REQ-00050 | Interface Versioning Policy |
| REQ-00051 | Breaking-change compatibility rules |
| REQ-00052 | Gate 3 review package |

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-07-19 | Initial accepted decision. |
