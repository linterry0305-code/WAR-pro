# Architecture Milestone A2 ??Implementation Baseline

## Document Metadata

| Field | Value |
|---|---|
| Document ID | A2-001 |
| Version | 1.0.0 |
| Status | Completed |
| Owner | Chief Architect |
| Approver | Product Owner |
| Last updated | 2026-07-19 |
| Related documents | ADR-0003, DOC-001, DOC-002, DOC-005, INT-001 to INT-003 |

## Purpose and Scope

Define the final technology-neutral design baseline required before Gate 3 Implementation Authorization. A2 answers how WAR Pro will be organised and controlled without implementing domain business logic.

## Normative A2 Deliverables

| Design area | Required A2 output | Boundary |
|---|---|---|
| Repository Structure | Approved logical project layout | No source package or executable code required |
| Module Package Rules | Layer-to-module ownership and dependency rules | No programming language import structure required |
| Interface Definition | Internal logical interface catalog | No deployable API or Concrete Schema |
| API Contract | Boundary-level internal API intent and error semantics | No HTTP endpoints, wire schema, or server implementation |
| Logical Database Design | Entity relationship and retention responsibility model | No physical database, tables, migrations, or SQL |
| Configuration Strategy | Configuration domains, precedence, secrets boundary | No real credentials or runtime configuration file |
| Testing Strategy | Test pyramid, fixture approach, traceability expectations | No executable tests or framework selection |
| Logging Strategy | Event categories, correlation, privacy and audit needs | No logger implementation |
| Error Handling Strategy | Error taxonomy, recoverability, user-facing disclosure rules | No exception classes or code |
| Security Baseline | Secret handling, least privilege, source and data access principles | No security implementation or deployment controls |
| Build Strategy | Reproducible build and dependency governance principles | Toolchain and CI provider `TBD` |

## Normative Rules

- **REQ-00033** ??A2 shall define implementation organisation without creating business logic or Concrete Schemas.
- **REQ-00034** ??A2 logical interfaces shall identify owner, consumer, inputs, outputs, error semantics, versioning, and security classification without choosing a transport or wire format.
- **REQ-00035** ??A2 logical data design shall identify entity ownership, relationships, lifecycle, retention responsibility, and audit needs without selecting a database technology.
- **REQ-00036** ??A2 shall define configuration, testing, logging, error handling, security, and build strategies before Gate 3 is requested.
- **REQ-00037** ??A2 shall preserve Data/Evidence/Knowledge ownership and the independent Evidence/Knowledge relationship.
- **REQ-00038** ??A2 shall submit a Design Review package before a Gate 3 authorization request.
- **REQ-00039** ??Every A2 review package shall include Completion Report, Updated Documents, Architecture Impact, ADR if applicable, Open Issues, Self Review, and Authorization Request.
- **REQ-00045** ??Starting with DR-002, each design artifact shall state Design Decision, Alternatives Considered, and Impact Analysis.
- **REQ-00046** ??Module design shall distinguish Allowed Dependencies and Forbidden Dependencies.
- **REQ-00047** ??Logical interfaces shall declare Stability Level: Stable, Evolving, or Experimental.
- **REQ-00048** ??Gate 3 review shall map every A2 design area to an approved technology-neutral artifact.

## Informative Notes

`Logical database design` means a technology-neutral entity and responsibility model. `API Contract` means an internal boundary contract and is not an HTTP API, OpenAPI document, protocol buffer, or JSON Schema.

## Constraints

- Concrete Schemas, physical database design, migrations, executable APIs, production code, frontends, collectors, engines, and ET-006 remain prohibited.
- Technology choices may remain `TBD` when unsupported by an approved requirement.

## Acceptance Criteria

- All eleven A2 design areas have an approved design document or a documented `TBD` decision with rationale.
- A Design Review verifies consistency with ADR-0002 and ADR-0003.
- No A2 deliverable crosses the Concrete Schema or implementation boundary.

## Traceability

Implements REQ-00033 through REQ-00039; references REQ-01001 through REQ-01012 and REQ-05001 through REQ-05007.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0-draft | 2026-07-19 | Initial A2 baseline charter. |
| 1.1.0-draft | 2026-07-19 | Added DR-001 comments and DR-002 Design Traceability requirements via ADR-0005. |
| 1.2.0-draft | 2026-07-19 | DR-002 approved; Gate 3 review package prepared. |
| 1.0.0 | 2026-07-19 | Architecture Milestone A2 completed following Gate 3 approval. |

