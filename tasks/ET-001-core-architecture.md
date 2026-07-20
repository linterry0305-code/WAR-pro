# ET-001 — Core Architecture Formalization

## Document Metadata

| Field | Value |
|---|---|
| Document ID | ET-001 |
| Version | 1.0.0 |
| Status | Closed ? Foundation & Governance completed |
| Owner | Lead Engineer |
| Approver | Product Owner |
| Effective date | 2026-07-19 |
| Related documents | DOC-001, DOC-005, DOC-101, ARC-001 to ARC-003 |

## Purpose and Scope

Translate the approved Master Architecture into reviewable logical module responsibilities, dependency rules, and Foundation data flow. This ET does not change the Architecture or implement it.

## Normative Completion Statement

ET-001 shall preserve the approved seven-layer flow, the independent Evidence/Knowledge relationship, and the prohibition on production implementation before Gate 3.

## Informative Notes

ET-001 is a documentation and architecture-boundary task. It intentionally does not choose a runtime topology, code structure, database, schema, or API.

## Inputs

| Input | Status |
|---|---|
| DOC-001 Master Specification | Available |
| DOC-002 Engineering Standards | Available |
| DOC-003 Glossary | Available |
| DOC-005 Object Catalog | Available |
| DOC-101 Core Architecture | Available |
| ET-000 Completion Report | Available |

## Outputs and Deliverables

| Deliverable | Location | Status |
|---|---|---|
| Module Responsibility Matrix | `spec/architecture/module-responsibility-matrix.md` | Complete |
| Dependency Rules | `spec/architecture/dependency-rules.md` | Complete |
| Foundation Data Flow | `spec/architecture/foundation-data-flow.md` | Complete |
| ET-001 Completion Report | `tasks/ET-001-completion-report.md` | Complete |

## Dependencies

- ET-000: complete.
- Approved Master Architecture: unchanged.
- Gate 0 Architecture Baseline: approved.

## Constraints

- Do not modify the Master Architecture, layer dependencies, or Evidence/Knowledge relationship.
- Do not create production code, schemas, databases, APIs, frontend work, ET-002, ET-003, ET-004, or ET-006.
- Architecture conflicts require an ADR and review; none are assumed.

## Acceptance Criteria

1. Each Foundation object has a single owning module.
2. Allowed dependencies are acyclic and explicit.
3. Evidence and Knowledge remain independent inputs to Research.
4. Future-layer responsibilities are identified without implementation details.
5. No prohibited artefacts are created.

## Definition of Done

- All listed deliverables are present and structurally reviewed.
- Traceability is updated for architecture requirements.
- No ADR is required or any required ADR is approved.
- Remaining unknown implementation choices are explicitly `TBD`.
- Gate 1 review remains required before ET-002, ET-003, or ET-004 begins.

## ADR Status

**No ADR required.** No architecture change or conflict was identified.

## Traceability

Implements REQ-01001 through REQ-01012. See `spec/governance/traceability-matrix.md`.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-19 | Initial ET-001 completion record. |
