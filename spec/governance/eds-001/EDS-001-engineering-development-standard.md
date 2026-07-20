# EDS-001 — WAR Pro Engineering Development Standard

## Document Metadata

| Field | Value |
|---|---|
| Document ID | EDS-001 |
| Version | 1.0.0 |
| Status | Accepted |
| Owner | Chief Software Architect / Software Engineering Governance Owner / Architecture Governance Owner / Quality Assurance Lead |
| Applies to | WAR Pro v1.1 onward and v1.2 planning / implementation work |
| Classification | Normative engineering governance; no runtime capability |

## Purpose

Standardize the successful governance pattern used by ET-018 through ET-023. EDS-001 governs how work is proposed, bounded, implemented, verified, reviewed, traced, and released. It does not change product architecture or authorize a product capability.

## Normative terms

- **SHALL**: mandatory for any governed ET.
- **MUST NOT**: prohibited without an approved ADR and authorization.
- **MAY**: optional when compatible with the approved boundary.

## Governing principles

1. Specification and architecture boundary precede implementation.
2. One ET delivers one small, testable responsibility.
3. Interface / Contract First: cross-module interactions use an approved contract.
4. Reuse one source of truth; reports and adapters MUST NOT recreate governing rules.
5. Every boundary change is explicit, reviewed, and traceable.
6. Fail closed where an approved contract, validation, or provenance requirement cannot be satisfied.
7. Runtime capabilities not authorized by the ET are prohibited, even if technically convenient.

## EDS component index

| Component | Record |
|---|---|
| Lifecycle | `engineering-lifecycle.md` |
| Engineering Task standard | `engineering-task-standard.md` |
| Review standard | `review-standard.md` |
| Architecture boundary | `architecture-boundary-standard.md` |
| Runtime boundary | `runtime-boundary-standard.md` |
| Validation | `validation-standard.md` |
| Regression | `regression-standard.md` |
| Completion Report template | `completion-report-template.md` |
| Prompt templates | `prompt-templates.md` |
| Traceability | `traceability-standard.md` |

## Constraints

EDS-001 creates no runtime code, schema, adapter, source, AI, LLM, Knowledge Engine, Research, Repository, Search, Decision, Recommendation, Scoring, Scheduler, Historical, Macro, News, or multi-source capability. It does not modify v1.0 or any existing v1.1 Knowledge Contract, Source Registry, Validation Pipeline, or Adapter.

## Acceptance criteria

- All ten EDS components are documented and cross-referenced.
- ET and IR templates include every mandatory governance field.
- Boundary, validation, regression, and traceability checklists are actionable.
- Existing ET-018 through ET-023 patterns remain compatible.

## Traceability

See `spec/governance/traceability-matrix.md`, EDS-001 extension.

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-19 | Initial Engineering Development Standard. |
