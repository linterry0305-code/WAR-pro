# DR-002 ??Logical Data Model

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | DR-002-A |
| Status | Approved |
| Owner | Chief Architect |
| Review type | Design Review |
| Related ADR | ADR-0002, ADR-0005 |
| Related requirements | REQ-00035, REQ-00037, REQ-00045, REQ-00048 |

## Purpose

Define a technology-neutral logical information model for WAR Pro's future implementation baseline.

## Scope

This model describes entity ownership, relationships, lifecycle, retention responsibility, and audit needs. It is not a database design, table model, storage engine decision, migration, or Concrete Schema.

## Design Decision

Use layer-owned logical records with explicit immutable references across boundaries, rather than a shared mutable record used by all layers.

## Alternatives Considered

| Alternative | Decision | Reason |
| --- | --- | --- |
| One shared cross-layer record | Rejected | Blurs ownership and weakens traceability. |
| Layer-owned records linked by immutable identifiers | Selected | Preserves provenance, ownership, and replacement boundaries. |
| Choose relational/document/event storage now | Deferred | Physical design is prohibited before Gate 3. |

## Normative logical entities

| Logical entity | Owner | Key relationships | Lifecycle / retention responsibility | Audit need |
| --- | --- | --- | --- | --- |
| Source Definition | data | governs Source Snapshot provenance | retained while source is approved or historically referenced | source identity and terms |
| Source Snapshot | data | contains normalized logical Data records | immutable; retention per future approved policy | retrieval time, source version, integrity result |
| Data Record | data | belongs to one snapshot; may support Evidence | immutable after validation | source reference, timestamp, quality state |
| Evidence Record | evidence | references one or more Data Records | immutable evidence version; validity may expire | provenance, direction, quality, conflict state |
| Evidence Set | evidence | groups Evidence Records for a scope/time | retained with research references | coverage and conflict summary |
| Knowledge Reference | knowledge | supports Knowledge Record attribution | retained per citation and approval policy | source, license/attribution, approval state |
| Knowledge Record | knowledge | may support Research or Review | versioned; retired rather than overwritten | framework/version/disclosure state |
| Research Run | research | consumes Evidence Set and Knowledge Records | immutable run with explicit inputs | claim chain, limitations, model/prompt future TBD |
| Review Record | review | evaluates one Research Run | immutable independent assessment | reviewer framework, dissent, confidence |
| Decision Record | decision | consumes Research Run and Review Record | immutable governed output | authorization state, rationale, risk |
| Presentation Artifact | presentation | renders an approved Decision Record | retention policy TBD | rendered version and source decision |
| Operational Event | platform | may refer to any logical entity | retained per future observability policy | correlation, timestamp, classification |

## Informative relationship view

```text
Source Definition ??Source Snapshot ??Data Record ??Evidence Record ??Evidence Set ???Knowledge Reference ??Knowledge Record ????????????????????????????????????????????????                                                                                       ??Research Run ??Review Record ??Decision Record ??Presentation Artifact
```

## Constraints

- Evidence and Knowledge remain independent; neither entity type directly owns or mutates the other.
- Logical identifiers and references are required; physical key, table, index, and serialization choices are TBD until Gate 3.
- Retention durations, privacy classification details, and storage technology remain TBD pending an approved later specification.

## Impact Analysis

Changing a layer-owned entity may affect its published logical interface and immediate consumers only. A change to Data Record should not require direct changes in Knowledge; an Evidence change should reach Research through IF-EVD-001 rather than private storage.

## Acceptance Criteria

- Every future layer has a named logical entity or an explicit `N/A` rationale.
- Ownership, relationship, lifecycle/retention responsibility, and audit need are stated.
- No physical database or Concrete Schema is selected.
- The model preserves Evidence/Knowledge independence.

## Traceability

| Requirement | Artifact section |
| --- | --- |
| REQ-00035 | Normative logical entities |
| REQ-00037 | Constraints |
| REQ-00045 | Design Decision, Alternatives Considered, Impact Analysis |
| REQ-00048 | Acceptance Criteria |

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-07-19 | Initial Gate 3 review logical data model. |

