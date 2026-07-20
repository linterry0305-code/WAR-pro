# DOC-001 ??WAR Pro Master Specification

## Document Metadata

| Field | Value |
|---|---|
| Document ID | DOC-001 |
| Version | 1.0.0 |
| Status | Approved — baseline retained; deferred scope remains explicit |
| Owner | Chief Architect |
| Approver | Product Owner |
| Effective date | TBD |
| Last updated | 2026-07-18 |
| Classification | Internal |
| Related documents | DOC-000, DOC-002 to DOC-105 |

## 1. Purpose

This document defines the system-level scope, architecture baseline, document hierarchy, and governance boundaries for WAR Pro. Detailed requirements belong to the linked chapter specifications and the requirements catalog.

## 2. Scope

WAR Pro is an evidence-driven investment research platform. The Foundation scope covers governance, core architecture, Data, Evidence, Knowledge, and Foundation Integration specifications. Research, review, decision, and presentation are future specifications and are not authorised for implementation by this baseline.

## 3. Product Boundary

WAR Pro supports research; it does not issue guaranteed recommendations, execute trades, or substitute for user judgment. Facts, interpretations, and decisions must remain distinguishable.

## 4. System Overview

The target information flow is:

```text
External sources
  ??Data Layer
  ??Evidence Layer ???                    ?? Research ??Review ??Decision ??Presentation
Knowledge Layer ??????```

Evidence and Knowledge are independent upstream inputs to Research. Neither layer may depend on the other without an approved Architecture Decision Record (ADR).

## 5. Architecture Layers

| Layer | Primary responsibility | Explicitly not responsible for |
|---|---|---|
| Data | Acquire, validate, preserve, normalise, and catalogue external data | Investment interpretation or recommendations |
| Evidence | Transform governed data into traceable observations | Investment decisions or modifying raw data |
| Knowledge | Store cited, approved, versioned domain knowledge | Market data, evidence, or decisions |
| Research | Combine Evidence and Knowledge into traceable analysis | Creating facts or final decisions |
| Review | Apply distinct investment-framework reviews | Fetching source data or changing evidence |
| Decision | Integrate research and review into user-facing decision context | Editing evidence or knowledge |
| Presentation | Render approved outputs | Analysis or scoring |

## 6. Architectural Principles

The following statements are normative:

- **REQ-01001** ??WAR Pro shall follow the information flow defined in 禮4; direct Raw Data-to-Decision paths are prohibited.
- **REQ-01002** ??Data, Evidence, and Knowledge shall be distinct object types with separate repositories and responsibilities.
- **REQ-01003** ??Evidence and Knowledge shall remain independent upstream inputs to Research unless an ADR approves a documented exception.
- **REQ-01004** ??Every material output shall preserve traceability to its upstream data snapshot, evidence, knowledge, or approved inference.
- **REQ-01005** ??Every component shall have a single primary responsibility and a replaceable boundary.
- **REQ-01006** ??Deterministic transformations shall be implemented as deterministic logic; generated reasoning shall be clearly labelled and validated.
- **REQ-01007** ??The system shall fail closed when required evidence, source validity, or traceability is insufficient; it shall not invent missing facts.

## Informative Notes

The architecture is deliberately layered so that a dashboard, report, or later application can be replaced without changing upstream data governance and evidence handling.

## 7. Single Source of Truth

| Artefact | Authoritative location |
|---|---|
| Product intent | DOC-000 |
| System-level specification | DOC-001 |
| Engineering governance | DOC-002 |
| Terms | DOC-003 |
| Requirement registry | DOC-004 |
| Domain objects | DOC-005 |
| Layer detail | DOC-100 to DOC-105 |
| Architecture changes | `adr/` after approval |
| Implementation work | `tasks/` |

## 8. Document Hierarchy

If artefacts conflict, the higher document prevails until an approved ADR changes the baseline:

```text
DOC-000 Vision
  ??DOC-001 Master Specification
  ??DOC-002 Engineering Standards
  ??DOC-100..105 Chapter Specifications
  ??DOC-004 Requirements Catalog
  ??Engineering Tasks
  ??Implementation, tests, and releases
```

## 9. Constraints

- The approved Master Architecture must not be modified by implementation work.
- Production code, databases, schemas, APIs, frontend work, and ET-006 are outside the present specification-authoring scope.
- Missing information shall be marked `TBD`, `Blocked`, or `Missing Specification`; it shall not be silently inferred.

## 10. Acceptance Criteria

- Layer responsibilities and boundaries are explicit.
- Evidence and Knowledge independence is explicit.
- Document precedence and future specification boundaries are explicit.
- Every normative system-level statement has a Requirement ID.

## 11. Traceability

| Requirement | Primary downstream document |
|---|---|
| REQ-01001 | DOC-101, DOC-105 |
| REQ-01002 | DOC-102, DOC-103, DOC-104 |
| REQ-01003 | DOC-103, DOC-104, DOC-105 |
| REQ-01004 | DOC-002, DOC-105 |
| REQ-01005 | DOC-101 |
| REQ-01006 | DOC-102, DOC-103 |
| REQ-01007 | DOC-102, DOC-103, DOC-105 |

## 12. Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0-draft | 2026-07-18 | Initial master specification baseline. |



