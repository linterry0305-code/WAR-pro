# WAR Pro v1.1 Architecture Charter

## Document Metadata

| Field | Value |
|---|---|
| Document ID | V11-ARCH-CHARTER-001 |
| Version | 0.1 |
| Status | Planning baseline - pending Product and Architecture Review |
| Owner | Chief Product Architect / Chief Software Architect / Technical Roadmap Owner |
| Related release | WAR Pro v1.0 (Released) |
| Classification | Architecture planning; no implementation authorization |

## Purpose

Define the proposed architectural direction for WAR Pro v1.1: a knowledge-driven investment research platform that expands attributable inputs while preserving the frozen v1.0 governed path.

## v1.1 Product Goal

Enable a user to inspect governed market data alongside versioned, cited Knowledge and additional attributable context (historical data, macro data, and news) without automated investment judgment.

The v1.1 product goal is **better research context**, not advice. It does not include AI analysis, Five Wisdom, Decision, Recommendation, scoring, or automated action.

## Architecture Goal

Add a standalone Knowledge Layer and a governed multi-source ingestion capability that can grow independently of the v1.0 Data -> Evidence -> Presentation path.

## System Boundary

### In scope for planning

- Knowledge Contract and Knowledge Repository.
- Cited, versioned Knowledge records.
- Historical Data, Macro Data, and News as attributable source domains.
- Multi-source registration and adapter boundaries.
- Scheduler design for future delivery only after manual flows are stable.

### Explicitly out of scope

- AI, LLM prompts, Five Wisdom, Decision, Recommendation, scoring, ranking, portfolio, risk control, backtesting, UI, API, and database implementation.
- Any modification to v1.0 contract semantics, Snapshot behavior, Evidence behavior, or Morning Report behavior.

## New and Extended Logical Layers

| Layer / component | Responsibility | Boundary |
|---|---|---|
| Knowledge Layer | Store curated, cited, versioned reference material and its declared applicability. | Does not analyze market data or create decisions. |
| Knowledge Repository | Retrieve immutable Knowledge versions by identifier, topic, source, and effective period. | Does not mutate Data, Evidence, or v1.0 reports. |
| Source Registry | Record approved source identity, licensing, freshness, and contract metadata. | Does not itself fetch or interpret content. |
| Source Adapter | Translate one approved source into a governed source-specific input contract. | Cannot bypass validation, provenance, or source approval. |
| Historical / Macro / News domains | Supply attributable factual inputs through adapters. | No AI classification, recommendation, or hidden source substitution. |
| Scheduler (future delivery boundary) | Trigger already-approved manual-equivalent flows at a defined time. | Must not contain business rules, repair data, or bypass validation. |

## Architectural Principles

1. **v1.0 Compatibility First:** Existing v1.0 contracts and the released Morning Report remain valid and unchanged.
2. **Knowledge Independence:** Knowledge and Evidence remain independent upstream inputs; neither automatically depends on the other.
3. **Interface First:** Cross-component interaction is contract-based and versioned before implementation.
4. **Attribution Before Use:** Every new external item has source, retrieval/effective time, version, license or terms reference, and freshness state.
5. **Manual Before Scheduled:** Every scheduled flow must first work as an observable manual flow.
6. **No Hidden Interpretation:** v1.1 records and renders facts, citations, coverage, and gaps; it does not produce judgments.

## Dependency Graph

```mermaid
flowchart LR
  V10["v1.0 Governed Snapshot"] --> E["v1.0 Evidence Package"] --> P["v1.0 Morning Report"]
  SR["Source Registry"] --> HA["Historical Adapter"]
  SR --> MA["Macro Adapter"]
  SR --> NA["News Adapter"]
  HA --> GS["Governed Source-specific Snapshot"]
  MA --> GS
  NA --> GS
  GS --> E
  KC["Knowledge Contract"] --> KR["Knowledge Repository"]
  KR --> K["Versioned Knowledge Records"]
  K -. independent input .-> R["Future Research Layer"]
  E -. independent input .-> R
  S["Future Scheduler"] -. triggers approved flow only .-> GS
```

## Component Responsibilities

| Component | Responsibility | Allowed dependencies | Forbidden dependencies |
|---|---|---|---|
| Knowledge Contract | Define logical Knowledge metadata, citation, version, applicability, and gap fields. | Glossary, versioning policy. | Data internals, Evidence internals, Presentation. |
| Knowledge Repository | Retrieve declared Knowledge versions. | Knowledge Contract, Platform contracts. | Data mutation, Evidence mutation, Decision. |
| Source Registry | Approve and describe sources. | Source policy, configuration. | Report rendering, Knowledge interpretation. |
| Source Adapter | Acquire and normalize one approved source. | Source Registry, source contract, Data validation boundary. | Evidence internals, Knowledge internals, Presentation. |
| Historical/Macro/News record | Carry attributable factual content. | Their source adapter and governed contract. | AI analysis, decision, recommendation. |
| Scheduler | Trigger a validated flow after manual equivalence is demonstrated. | Stable public interfaces, observability. | Contract mutation, direct report business logic. |

## Data Flow

```mermaid
sequenceDiagram
  participant User
  participant Adapter as Approved Source Adapter
  participant Data as Governed Data Boundary
  participant Evidence as Evidence Boundary
  participant Report as Existing v1.0 Presentation

  User->>Adapter: Manual source retrieval
  Adapter->>Data: Source-specific attributed input
  Data->>Data: Validate, version, preserve provenance
  Data->>Evidence: Valid governed Snapshot only
  Evidence->>Report: Read-only Evidence Package
  Report-->>User: Existing factual report path
```

## Knowledge Flow

```mermaid
sequenceDiagram
  participant Curator
  participant Contract as Knowledge Contract
  participant Repo as Knowledge Repository
  participant FutureResearch as Future Research Layer

  Curator->>Contract: Submit cited, versioned reference record
  Contract->>Repo: Store/retrieve immutable declared version
  Repo-->>FutureResearch: Read-only Knowledge input with citation and coverage/gap state
```

Knowledge is not consumed by v1.0 Presentation. Any Research use is a later, separately approved capability.

## Migration Strategy

- Additive only: v1.1 introduces new contracts and adapters without changing v1.0 paths.
- Start with a Source Registry and source-specific logical contracts; do not create a generic merged market model prematurely.
- Preserve each source as a separate governed Snapshot until a future approved aggregation contract exists.
- Keep v1.0 manual TWSE acquisition operational throughout migration.
- Introduce scheduler only after the equivalent manual end-to-end flow has production evidence and failure handling design approval.

## Backward Compatibility

| v1.0 contract | v1.1 rule |
|---|---|
| GovernedSnapshot v1.0 | Remains accepted and unchanged. |
| EvidencePackage v1.0 | Remains read-only and unchanged. |
| MorningReport v1.0 | Remains deterministic and readable from v1.0 inputs. |
| New Knowledge contracts | New versioned contracts; never required by v1.0 runtime. |
| New source adapters | Additive; cannot alter source identity or provenance of existing TWSE Snapshot. |

## Constraints

This Charter does not authorize implementation, create Engineering Tasks, modify Architecture, or add v1.1 functionality. It does not authorize AI, Decision, Recommendation, Five Wisdom, Scoring, or any investment advice.

## Acceptance Criteria

- v1.1 goal and boundaries are explicit.
- Knowledge is independent from Evidence and v1.0 Presentation.
- All new source domains pass through approved, attributable, versioned boundaries.
- Migration preserves v1.0 behavior.
- Work sequencing and risks are documented in companion planning records.

## Traceability

References ROADMAP-001, ARCH-FINAL-001, ADR-0004, ADR-0006, and the v1.0 traceability matrix.

## Revision History

| Version | Date | Change |
|---|---|---|
| 0.1 | 2026-07-19 | Initial v1.1 architecture planning charter. |
