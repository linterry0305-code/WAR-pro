# ADR-0004 — Adopt Interface First and Change Impact Indicator

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | ADR-0004 |
| Status | Accepted |
| Owner | Chief Architect |
| Effective date | 2026-07-19 |
| Related documents | DOC-001, DOC-002, GOV-005, A2-001 |
| Related requirements | REQ-00040 to REQ-00044 |

## Purpose

Record the design-governance decision that cross-module collaboration is governed by logical interface contracts before implementation, and that design reviews observe the likely change impact of adding a module.

## Scope

This decision governs cross-module logical design only. It does not define concrete implementation technology.

## Normative Statement

The decision in this ADR is binding on future Design Review and implementation work unless superseded by an approved ADR.

## Informative Notes

The examples describe intended governance and do not create a concrete API or schema.

## Context

WAR Pro will combine replaceable data sources, analytical layers, and future AI agents. Direct module-to-module coupling would make replacement and testing expensive, and could silently violate the approved layer model.

## Decision

1. **Interface First:** every cross-module interaction SHALL have an approved, technology-neutral logical interface contract before implementation begins.
2. Each module design SHALL state its Responsibility, Boundary, Dependencies, and Interface.
3. Module dependencies SHALL be explicit, directional, and shall not bypass an approved layer boundary.
4. Design Reviews SHALL record a Change Impact assessment. The target of changing no more than two existing modules for one new module is a health indicator, not an automatic rejection rule.

## Consequences

### Positive

- Data sources, AI agents, storage, and presentations can be replaced behind stable contracts.
- Design reviews can identify hidden dependencies before code exists.
- The Data, Evidence, and Knowledge ownership boundaries remain auditable.

### Costs

- Interface contracts must be reviewed before coding.
- Early design documentation requires additional care.

## Alternatives considered

| Alternative | Decision |
| --- | --- |
| Permit direct calls between modules | Rejected: creates hidden coupling and replacement cost. |
| Define concrete APIs and schemas immediately | Rejected: prohibited before Gate 3 by ADR-0002. |
| Use Change Impact as a hard limit | Rejected: it is a useful health signal, not a substitute for engineering judgment. |

## Constraints

- This ADR does not authorize concrete schemas, APIs, databases, or production code.
- It does not change the approved layer dependency model.
- Evidence and Knowledge remain independent upstream inputs to future Research.

## Acceptance Criteria

- DR-001 includes logical repository/package rules, interface catalog, module design cards, and a Change Impact assessment.
- DOC-002, DOC-004, ADR index, and the traceability matrix reference this ADR and its requirements.

## Traceability

| Requirement | Design artifact |
| --- | --- |
| REQ-00040 | Interface Catalog |
| REQ-00041 | Module Design Cards |
| REQ-00042 | Repository/Package Logical Design |
| REQ-00043 | Change Impact Health Indicator |
| REQ-00044 | DR-001 Review Package |

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-07-19 | Initial approved decision. |
