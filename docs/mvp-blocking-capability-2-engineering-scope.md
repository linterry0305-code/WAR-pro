# WAR Pro v1.0 — MVP Blocking Capability #2 Engineering Scope

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | MVP-B2-SCOPE-001 |
| Version | 1.0 |
| Status | Engineering authorization preparation — not authorized for implementation |
| Owner | Chief Software Architect |
| Related product baseline | MVP-DEF-001 |
| Related MVP blocker | #2 — Executable Read-only Evidence Integration |
| Related architecture decision | ADR-0007 (Accepted by Architecture Authority; no ADR modification in this document) |
| Related design artifacts | EVD-DES-001, EVD-INT-001, EVD-FLOW-001 |
| Related Data contract | GovernedSnapshot / ET-014 |

## Purpose

Define the minimum engineering scope required to remove MVP Blocking Capability #2: a first user must be able to turn an already validated governed Snapshot into attributable, executable, read-only Evidence without creating investment analysis, recommendations, or a morning report.

## Scope

This document is an authorization-preparation artifact only. It does not create an Engineering Task, Implementation Review, executable Evidence component, concrete schema, or a change to Architecture, ADR, Snapshot, or Data Foundation.

## Informative Notes

This scope treats Evidence as a governed factual handoff, not a market opinion. The selected ET-014 TWSE Snapshot is only the first supported input; this document does not imply a requirement to add another source before v1.0.
## First-user Evidence Need

The first user does **not** need an AI interpretation at this stage. They need a reliable answer to four factual questions about a Snapshot:

1. Which governed Snapshot supplied this information?
2. Which official source and endpoint did it come from?
3. What source content and validation result are available right now?
4. What information is unavailable, incomplete, or cannot be asserted from that Snapshot?

The minimum Evidence output is therefore an immutable, provenance-preserving package of declared source observations. It must distinguish source fact from unavailable information; it must not infer market meaning, rank opportunities, calculate a score, or recommend an action.

## Responsibility Boundary

| Component | Minimum responsibility | Explicit boundary |
| --- | --- | --- |
| Governed Snapshot (existing Data) | Supplies source, Snapshot, immutable record, canonical payload, and Validation Report | Does not create Evidence. |
| Future Evidence Adapter | Accepts a supplied governed Snapshot through its public contract | Does not query Data Catalog internals, retrieve a source, or alter Snapshot content. |
| Future Evidence Provider | Creates ordered Evidence items with copied provenance and declared coverage/gaps | Does not validate, classify, calculate compatibility, interpret investments, or persist data. |
| Future Evidence Package | Provides a read-only package for a future Research consumer | Does not become a second source of Data governance or a Decision object. |
| Knowledge (independent) | Remains a separate future Research input | Is not read, merged, imported, or referenced by Evidence implementation. |

## Normative Statements

1. The minimum implementation SHALL accept only an already successful `GovernedSnapshot` from ET-014 or a future compatible public Snapshot contract.
2. The implementation SHALL reject a Snapshot whose supplied Validation Report is not `valid`; it SHALL not attempt repair, revalidation, or fallback acquisition.
3. Each Evidence item SHALL preserve the supplied Source ID, endpoint/provenance reference, Snapshot ID, content hash, retrieval/as-of time, source record ID, and source-contract identity.
4. Evidence content SHALL be an immutable view of supplied source observations only.
5. The Evidence Package SHALL declare its coverage and unavailable fields explicitly. Missing information SHALL remain missing; it SHALL not be inferred, synthesized, or repaired.
6. Evidence generation SHALL be deterministic for identical supplied Snapshot content and an explicit generation timestamp.
7. Evidence SHALL have no write path to Data, Catalog, Validation, Compatibility, Classification, Summary, or source systems.
8. Evidence SHALL have no dependency on Knowledge modules, Knowledge records, Knowledge references, or WUZHI frameworks.
9. The implementation SHALL expose no AI Review, Decision, Morning Report, scheduling, UI, database, API, cache, background job, or external-fetch capability.

## Minimum Required Engineering Capabilities

| Capability | Why it is required to remove the blocker |
| --- | --- |
| Public Snapshot input boundary | Ensures Evidence consumes the existing governed Snapshot instead of Data internals. |
| Immutable Evidence Item | Carries only source observations plus complete provenance. |
| Immutable Evidence Package | Supplies one stable, ordered, downstream-ready Evidence input. |
| Provenance and coverage declaration | Lets the first user and later consumers see the exact source, Snapshot, available fields, and gaps. |
| Valid-Snapshot gate | Prevents incomplete, failed, or unknown-origin input from becoming Evidence. |
| Deterministic conversion and focused tests | Makes results reproducible and prevents hidden interpretation. |
| Concrete Evidence contract and compatibility metadata | Makes the executable boundary machine-readable and governed. |

## Explicit v1.0 Exclusions

The following must **not** be included in an implementation for MVP Blocking Capability #2:

- AI Review, LLM calls, sentiment analysis, summarization, scoring, or investment inference.
- WUZHI, Knowledge content, Knowledge retrieval, citations from Knowledge, or any Evidence–Knowledge merge.
- Decision, Committee, portfolio recommendation, target price, risk ranking, or trading signal.
- Morning Report, Markdown rendering, dashboard, UI, notification, or scheduled delivery.
- External data fetching, source substitution, source updates, Data Catalog mutation, Snapshot mutation, or validation-rule changes.
- Database, API, cache, background job, queue, CLI, or persistence.
- Multi-source Evidence aggregation beyond the single supplied Snapshot.

## Read-only and Knowledge-decoupling Controls

### Read-only controls

- Accept a complete supplied Snapshot package; never obtain it internally.
- Store only immutable values or deep-immutable copies in Evidence output.
- Copy existing Validation status and provenance; never rerun or replace governance logic.
- Reject invalid input instead of mutating, repairing, or substituting it.
- Keep Data as the single source of truth for source content and validation.

### Knowledge-decoupling controls

- The Evidence module may import only Platform and the public Snapshot/Evidence contracts.
- It may not import `knowledge`, `references`, `committee`, `decision`, `reports`, or legacy Evidence implementations.
- The Evidence Package contains no investor-framework, opinion, citation-selection, or recommendation field.
- Future Research, not Evidence, is the first layer allowed to consume Evidence and independent Knowledge together.

## Proposed Deliverables for a Future Authorization

1. A public, concrete Evidence input contract derived from `GovernedSnapshot`.
2. A versioned, machine-readable Evidence Package contract with stability and compatibility metadata.
3. A small read-only adapter/provider implementation inside the Evidence boundary.
4. Focused tests for provenance, immutability, valid-Snapshot gating, missing-field declaration, deterministic ordering, and prohibited-dependency checks.
5. An implementation completion report, architecture impact summary, traceability update, and implementation-review package.

## Definition of Done

MVP Blocking Capability #2 may be considered resolved only when an acceptance demonstration shows that:

1. A user or approved caller supplies one ET-014 governed Snapshot without preparing raw JSON or changing source code.
2. The system rejects a non-`valid` Snapshot and does not repair or replace it.
3. A successful call produces one immutable, ordered Evidence Package containing only copied source observations and complete provenance.
4. The package explicitly identifies its source, Snapshot, content hash, validation state, covered content, and unavailable fields.
5. Identical Snapshot content plus the same explicit generation time produces the same Evidence output.
6. No Evidence output changes the supplied Snapshot, Data Catalog, or existing governance reports.
7. No Knowledge, AI Review, Decision, Presentation, scheduling, UI, API, persistence, or external source capability is present.
8. Focused tests and full regression pass, and an implementation review confirms the boundary.

## Constraints

- This is not an implementation authorization.
- This document does not modify ADR-0007, Data Foundation, Snapshot behavior, Architecture, or any existing Engineering Task.
- Any future work must map solely to MVP Blocking Capability #2 and must not be used to add unrelated v1.0 functionality.

## Acceptance Criteria

- The first-user Evidence need is stated in factual, non-analytical terms.
- Minimum responsibilities and forbidden responsibilities are separated.
- Required capabilities directly support the blocker; no Future Enhancement is treated as required.
- Read-only controls and Knowledge decoupling are concrete and testable.
- Definition of Done provides observable release-risk evidence.

## Traceability

| Source | Use in this scope |
| --- | --- |
| MVP-DEF-001 | First-user, five-minute workflow and v1.0 scope freeze. |
| MVP-BCR-001 | Blocking Capability #2 and its release risk. |
| ADR-0007 | Read-only, loose-coupled Evidence boundary. |
| EVD-DES-001 / EVD-INT-001 / EVD-FLOW-001 | Design responsibilities, contracts, and one-way flow. |
| ET-014 / GovernedSnapshot | Existing validated Data-only input boundary. |

## Recommendation

**Engineering work required.**

Existing ET-014 can supply a governed Snapshot, but it cannot create an executable Evidence Package or expose evidence coverage, provenance, and gaps in the required read-only form. A future, separately authorized implementation should be limited to the minimum capabilities listed above and should map exclusively to MVP Blocking Capability #2.

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-07-19 | Initial engineering-authorization preparation for MVP Blocking Capability #2. |

