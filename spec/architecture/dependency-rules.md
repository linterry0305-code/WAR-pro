# Dependency Rules

## Document Metadata

| Field | Value |
|---|---|
| Document ID | ARC-002 |
| Version | 1.0.0 |
| Status | Approved |
| Owner | Chief Architect |
| Approver | Product Owner |
| Effective date | 2026-07-19 |
| Related documents | DOC-001, DOC-101, ARC-001, ET-001 |

## Purpose and Scope

Define the allowed direction of logical dependencies in the WAR Pro architecture.

## Normative Rules

```text
External sources ??Data ??Evidence ???                                    ?? Research ??Review ??Decision ??Presentation
Approved source material ??Knowledge ??```

- Data may depend on external providers through Data-layer adapters only.
- Evidence may depend on governed Data contracts only.
- Knowledge may depend on approved cited source material and shared governance conventions only.
- Research may consume Evidence and Knowledge as independent inputs.
- Review may consume Research and approved Knowledge.
- Decision may consume Research and Review.
- Presentation may consume approved Decision outputs.
- No downstream layer may mutate an upstream-owned object.
- No direct dependency from Evidence to Knowledge or Knowledge to Evidence is allowed without an approved ADR.

## Informative Notes

This direction is a logical contract. The eventual runtime topology, process boundaries, and language imports are not decided in ET-001.

## Constraints

Circular dependencies are prohibited. Convenience dependencies are not a sufficient reason to change the architecture.

## Acceptance Criteria

- The dependency graph is acyclic.
- The Evidence/Knowledge independence rule is explicit.
- Future layers are described without implementation detail.

## Traceability

Implements REQ-01001, REQ-01003, REQ-01008 through REQ-01012.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-19 | Initial dependency-rule baseline. |

