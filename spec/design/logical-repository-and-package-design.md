# DR-001 ??Logical Repository and Package Design

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | DR-001-A |
| Status | Approved |
| Owner | Chief Architect |
| Review type | Design Review |
| Related ADR | ADR-0002, ADR-0003, ADR-0004 |
| Related requirements | REQ-00033 to REQ-00044 |
| Classification | Internal project specification |

## Purpose

Define the technology-neutral repository and package boundaries that will guide implementation after Gate 3.

## Scope

This document covers logical placement, ownership, and permitted dependency directions. It does not create folders, code packages, concrete schemas, database structures, APIs, or build configuration.

## Normative statements

1. The repository SHALL keep specifications, approved decisions, engineering tasks, and implementation artifacts separate.
2. The future logical modules SHALL be `platform`, `data`, `evidence`, `knowledge`, `research`, `review`, `decision`, and `presentation`.
3. `platform` SHALL provide shared cross-cutting contracts only and SHALL NOT contain investment-domain decisions.
4. A module SHALL depend only on the contracts it consumes; it SHALL NOT reach into another module's internal implementation.
5. Data and Knowledge SHALL NOT depend on Evidence. Evidence and Knowledge SHALL remain independent upstream inputs to Research.
6. Future implementation packaging SHALL preserve the directional flow shown below.

## Informative architecture view

```text
External Sources ??Data ??Evidence ????Approved References ??Knowledge ???????                                     ??                                  Research ??Review ??Decision ??Presentation

Platform: shared configuration, error, security, observability and contract conventions.
```

## Logical repository layout

```text
war-pro/
??? spec/             approved and draft specifications
??? adr/              approved architecture decisions
??? rfc/              proposals awaiting approval
??? tasks/            ET and DR work packages
??? docs/             informative user/developer material
??? examples/         approved illustrative, non-production examples
??? scripts/          reserved until authorized
??? schemas/          reserved for Concrete Schemas after Gate 3
??? src/              reserved for production implementation after Gate 3
??? tests/            reserved for executable tests after Gate 3
```

## Logical module package rules

| Module | Responsibility | Permitted upstream dependencies | Prohibited dependencies |
| --- | --- | --- | --- |
| platform | Shared non-domain conventions and logical contracts | None | All domain business logic |
| data | Acquire, normalize, validate, and preserve source data | platform | evidence, knowledge, research, review, decision, presentation |
| evidence | Derive traceable evidence from approved Data | platform, Data contracts | knowledge, research, review, decision, presentation |
| knowledge | Curate approved investment-framework knowledge and attribution | platform; optional shared metadata contracts | data-derived evidence and all downstream layers |
| research | Form traceable research from Evidence and Knowledge | platform, Evidence contracts, Knowledge contracts | decision, presentation |
| review | Challenge research using approved review frameworks | platform, Research contracts, Knowledge contracts | decision, presentation |
| decision | Form a governed decision from Research and Review | platform, Research contracts, Review contracts | presentation |
| presentation | Render approved decision outputs | platform, Decision contracts | upstream module internals |

## Constraints

- The table is a logical design, not a concrete package, runtime, or API design.
- No cyclic dependency is permitted.
- Any exception requires an approved ADR before implementation.
- Concrete schema and transport choices remain deferred to Gate 3.

## Acceptance Criteria

- Each logical module has one named responsibility and clear prohibited dependencies.
- No dependency reverses or bypasses the approved layer flow.
- The repository keeps `spec`, `docs`, `adr`, `rfc`, `tasks`, and future implementation artifacts distinct.
- The design is reviewed with the DR-001 interface catalog and module design cards.

## Traceability

| Requirement | Artifact section |
| --- | --- |
| REQ-00033 | Purpose and scope |
| REQ-00034 | Logical module package rules |
| REQ-00035 | Constraints |
| REQ-00037 | Logical module package rules |
| REQ-00042 | Logical module package rules |
| REQ-00044 | Acceptance Criteria |

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-07-19 | Initial DR-001 logical design. |

