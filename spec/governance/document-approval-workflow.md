# Document Approval Workflow

## Document Metadata

| Field | Value |
|---|---|
| Document ID | GOV-004 |
| Version | 1.0.0 |
| Status | Approved |
| Owner | Chief Architect |
| Approver | Product Owner |
| Effective date | 2026-07-18 |
| Related documents | DOC-002, DOC-100, GOV-002, GOV-003 |

## Purpose and Scope

Define the lifecycle and minimum review evidence for formal WAR Pro documents.

## Normative Workflow

```text
Draft ??Review ??Approved ??Implemented (where applicable) ??Deprecated
```

- Documents shall identify owner, approver, status, version, and effective date.
- Approved documents become authoritative only after Product Owner approval is recorded in the project conversation or a future approved approval register.
- An ET may move to completion only when all its required inputs are Approved, all acceptance criteria have evidence, and the relevant Gate is approved.
- `Implemented` is valid only for artefacts that have an implementation outcome; policy documents may remain `Approved`.

## Informative Notes

Named approvers, approval-record file format, and escalation contacts are `TBD`. Until defined, the user? explicit approval in the current project conversation is accepted as interim approval evidence.

## Constraints

No document may claim formal Gate closure while approver identity, approval evidence, or required input status is missing.

## Acceptance Criteria

- The workflow distinguishes Draft, Review, Approved, and Implemented.
- Approval evidence limitations are visible.

## Traceability

Implements REQ-00017, REQ-00020 through REQ-00024, and REQ-00032.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-18 | Initial document approval workflow. |

