# ADR-0003 — Establish Implementation Baseline A2 and Review Tiers

## Document Metadata

| Field | Value |
|---|---|
| Document ID | ADR-0003 |
| Version | 1.0.0 |
| Status | Accepted |
| Owner | Chief Architect |
| Approver | Product Owner |
| Effective date | 2026-07-19 |
| Related documents | DOC-002, ADR-0002, A2-001, GOV-005, GOV-006 |

## Purpose and Scope

Record the transition from Foundation & Governance to Architecture Milestone A2: Implementation Baseline, and establish Architecture Review (AR), Design Review (DR), and Implementation Review (IR) as distinct governance levels.

## Decision

WAR Pro shall complete Architecture Milestone A2 before business-logic implementation begins. A2 defines how implementation will be structured and reviewed, but does not implement business logic.

Review tiers:

1. **AR** — architecture boundaries, layers, ET sequencing, and ADR impact.
2. **DR** — logical interfaces, object contracts, module/package boundaries, logical data model, configuration, testing, logging, errors, security, and build design.
3. **IR** — code, tests, performance, security implementation, maintainability, and release readiness.

## Impact

- No Master Architecture or layer dependency changes.
- Concrete Schemas, physical databases, deployable APIs, and business logic remain prohibited before Gate 3.
- A2 introduces a technology-neutral design baseline and review workflow before Gate 3 is requested.

## Alternatives Considered

| Alternative | Decision |
|---|---|
| Begin business implementation immediately after Foundation | Rejected: implementation choices would lack reviewed design contracts. |
| Treat all reviews as Architecture Reviews | Rejected: conflates high-level architecture with detailed design and code quality. |
| Add DR and IR after code exists | Rejected: loses early design control. |
| Establish A2 and review tiers before Gate 3 | Accepted. |

## Normative Rules

- Business-logic implementation shall not begin before A2 Design Review approval and Gate 3 authorisation.
- Every future review submission shall include Completion Report, Updated Documents, Architecture Impact, ADR if any, Open Issues, Self Review, and Authorization Request.
- A logical database design or internal API contract in A2 shall remain technology-neutral and shall not become a Concrete Schema or deployable API.

## Informative Notes

This ADR formalises process maturity. It does not pick a language, framework, database, hosting platform, or CI system.

## Constraints

Any change to Gate 3’s Concrete Schema boundary or to Evidence/Knowledge independence requires a separate ADR.

## Acceptance Criteria

- A2 scope and AR/DR/IR boundaries are documented.
- The review package requirement is documented.
- No implementation artefact is created by this ADR.

## Traceability

Introduces REQ-00033 through REQ-00039 and supports REQ-00005, REQ-00009 through REQ-00016, REQ-00020 through REQ-00024.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-19 | Initial A2 and review-tier decision. |
