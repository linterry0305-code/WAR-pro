# Evidence Conflict and Coverage Policy

## Document Metadata

| Field | Value |
|---|---|
| Document ID | EVD-003 |
| Version | 1.0.0 |
| Status | Approved — baseline retained; deferred scope remains explicit |
| Owner | Evidence Layer |
| Approver | Product Owner |
| Last updated | 2026-07-19 |
| Related documents | DOC-103, EVD-001, EVD-002, ET-003 |

## Purpose and Scope

Define how conflicting observations and incomplete evidence are represented without forcing a false conclusion.

## Normative Policy

- Conflicting Evidence shall be retained and linked through an EvidenceConflict object.
- A data conflict is a disagreement about the same asserted datum; an interpretation conflict is a disagreement in the implications of valid observations. The two types shall be distinguishable.
- A higher-quality source may be preferred for a data conflict only under a future approved source-quality rule; lower-quality conflicting records shall remain auditable.
- EvidenceSet shall identify material Data gaps and Coverage status.
- Insufficient coverage shall constrain downstream confidence or require a disclosed `Insufficient Evidence` state; it shall not be silently converted into certainty.

## Informative Notes

Examples include strong revenue growth alongside valuation risk, or two providers reporting inconsistent numbers. Exact coverage scores, source hierarchy values, and resolution mechanisms are `TBD`.

## Constraints

- The Evidence Layer shall not decide whether to buy, sell, hold, or allocate.
- Conflict resolution must not delete historical conflicting Evidence.

## Acceptance Criteria

- Conflict types and Coverage limitations are explicit.
- Downstream layers can inspect both supporting and opposing Evidence.

## Traceability

Implements REQ-03008 and REQ-03009; supports REQ-01004 and REQ-01007.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0-draft | 2026-07-19 | Initial conflict and coverage policy. |

