# Requirement Change Process

## Document Metadata

| Field | Value |
|---|---|
| Document ID | GOV-003 |
| Version | 1.0.0 |
| Status | Approved |
| Owner | Chief Architect |
| Approver | Product Owner |
| Effective date | 2026-07-18 |
| Related documents | DOC-002, DOC-004, GOV-002 |

## Purpose and Scope

Define how a requirement, standard, or specification is changed after a baseline exists.

## Normative Process

1. Record a change request with rationale, affected Requirement IDs, and requested document versions.
2. Assess impact on architecture, objects, contracts, ETs, implementation, tests, data migration, and release compatibility.
3. Raise an ADR if the change affects Architecture or a layer dependency; otherwise record the decision in the relevant specification revision.
4. Obtain Product Owner approval for product or scope changes and Architecture approval for architectural changes.
5. Update the authoritative specification and DOC-004 before creating or changing an ET.
6. Update GOV-001 and affected review evidence.
7. Create a migration plan before approving an incompatible change.

## Informative Notes

Minor clarifications that do not alter a requirement's meaning may be handled as PATCH revisions, but must still retain revision history.

## Constraints

- An implementation must not be used to define, override, or retroactively justify a requirement.
- `TBD` must not be silently changed to an assumption.

## Acceptance Criteria

- Every material change has impact assessment evidence.
- Architecture-affecting changes are blocked until ADR approval.
- Requirement identity is preserved across revisions.

## Traceability

Implements REQ-00008, REQ-00012 through REQ-00016, REQ-00029 through REQ-00031.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-18 | Initial requirement change process. |

