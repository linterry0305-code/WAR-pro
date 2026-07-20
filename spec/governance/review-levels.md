# Review Levels Standard

## Document Metadata

| Field | Value |
|---|---|
| Document ID | GOV-005 |
| Version | 1.0.0 |
| Status | Approved |
| Owner | Chief Architect |
| Approver | Product Owner |
| Effective date | 2026-07-19 |
| Related documents | ADR-0003, DOC-002, A2-001 |

## Purpose and Scope

Define the review levels used to control WAR Pro maturity and prevent architecture, detailed design, and implementation concerns from being conflated.

## Normative Review Levels

| Review | Focus | Required evidence | Authorisation result |
|---|---|---|---|
| Architecture Review (AR) | Architecture, layers, dependencies, ET sequence, ADR impact | Architecture documents, impact assessment, ADR when needed | Architecture / governance baseline approval |
| Design Review (DR) | Interfaces, logical contracts, objects, module/package rules, logical data model, configuration, testing, logging, errors, security, build design | A2 design documents and review package | Gate 3 request eligibility |
| Implementation Review (IR) | Code, tests, performance, security implementation, maintainability, release quality | Implementation package, tests, traceability, review package | Integration or release progression |

- A review shall not approve work outside its maturity level.
- AR shall not substitute for DR, and DR shall not substitute for IR.
- A failed or incomplete review shall identify required changes and preserve open issues.

## Informative Notes

The same reviewer may participate in multiple review tiers, but the artefacts and acceptance criteria remain distinct.

## Constraints

Review-level definitions do not themselves authorise implementation.

## Acceptance Criteria

- AR, DR, and IR have distinct scopes and evidence requirements.
- Gate 3 requires completed A2 DR, not merely Foundation AR approval.

## Traceability

Implements REQ-00033, REQ-00036, and REQ-00038.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-19 | Initial review-level standard. |

