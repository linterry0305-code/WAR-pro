# Versioning Policy

## Document Metadata

| Field | Value |
|---|---|
| Document ID | GOV-002 |
| Version | 1.0.0 |
| Status | Approved |
| Owner | Chief Architect |
| Approver | Product Owner |
| Effective date | 2026-07-18 |
| Related documents | DOC-002, DOC-004, GOV-001 |

## Purpose and Scope

Define versioning rules for specifications, requirements, ADRs, ETs, and future implementation artefacts.

## Normative Rules

- Formal specifications shall use `MAJOR.MINOR.PATCH`; drafts append `-draft`.
- A MAJOR version represents an incompatible approved contract change and requires impact assessment and migration planning.
- A MINOR version adds backward-compatible requirements or clarifications.
- A PATCH version corrects wording without changing requirement meaning.
- Requirement IDs are immutable. A retired requirement remains recorded and shall never be reused for a different meaning.
- ADR IDs use sequential `ADR-0001`, `ADR-0002`, and so on; IDs are never reused.
- ET IDs use sequential `ET-000`, `ET-001`, and so on; an ET revision does not change its ET ID.

## Informative Notes

Git tags and software-package versioning are `TBD`; this policy controls documentation and governance versions only.

## Constraints

No version change may silently change Architecture, layer dependencies, or the Evidence/Knowledge relationship.

## Acceptance Criteria

- Version increment meanings are explicit.
- Requirement, ADR, and ET identifiers have non-reuse rules.

## Traceability

Implements REQ-00006, REQ-00012 through REQ-00019, and REQ-00031.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-18 | Initial version policy. |

