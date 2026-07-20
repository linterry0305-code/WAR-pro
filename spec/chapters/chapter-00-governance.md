# DOC-100 ??Chapter 00: Governance

## Document Metadata

| Field | Value |
|---|---|
| Document ID | DOC-100 |
| Version | 1.0.0 |
| Status | Approved — baseline retained; deferred scope remains explicit |
| Owner | Chief Architect |
| Approver | Product Owner |
| Last updated | 2026-07-18 |
| Related documents | DOC-001, DOC-002, DOC-004 |

## Purpose and Scope

Define the governance applied to all Foundation work. This chapter does not introduce new business functionality.

## Normative Requirements

- **REQ-00028** ??Formal documents shall include metadata, purpose, scope, normative/informative distinction, constraints, acceptance criteria, traceability, and revision history.
- **REQ-00029** ??A lower-level artefact conflicting with a higher-level artefact shall be blocked until resolved by an approved ADR or specification revision.
- **REQ-00030** ??Baseline changes shall identify impacted requirements, documents, objects, ETs, tests, and migration implications before approval.
- **REQ-00031** ??A change that removes or changes a public contract incompatibly shall document deprecation and migration before implementation.
- **REQ-00032** ??Approval evidence format and named approver identities are `TBD`; absence of these details blocks formal gate closure but not draft authoring.

## Informative Notes

The project uses Draft ??Review ??Approved ??Implemented for ADRs; RFCs additionally use Released after implementation. This is governance guidance, not an authorisation to create new ADRs without a conflict.

## Constraints

No governance artefact may be used to silently alter architecture or to substitute for a missing functional requirement.

## Acceptance Criteria

- Governance rules align with DOC-002.
- All Foundation documents identify their authority and revision history.
- `TBD` governance owners are visible rather than assumed.

## Traceability

Implements REQ-00005..00024 and adds REQ-00028..00032 to DOC-004.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0-draft | 2026-07-18 | Initial governance chapter. |

