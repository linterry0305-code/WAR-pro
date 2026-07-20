# WAR Pro v1.1 - Architecture Diagrams and Risk Assessment

## Document Metadata

| Field | Value |
|---|---|
| Document ID | V11-DIAGRAM-RISK-001 |
| Version | 0.1 |
| Status | Planning baseline - no implementation authorization |
| Owner | Chief Software Architect / Technical Roadmap Owner |

## Component Diagram

```mermaid
flowchart TB
  subgraph V10["Released v1.0 - Frozen"]
    TWSE["Official TWSE"] --> SNAP["GovernedSnapshot"]
    SNAP --> EVID["EvidencePackage"]
    EVID --> REPORT["MorningReport"]
  end

  subgraph V11["Proposed v1.1 - Additive"]
    REG["Source Registry"]
    KCON["Knowledge Contract"] --> KREP["Knowledge Repository"]
    HIST["Historical Adapter"]
    MACRO["Macro Adapter"]
    NEWS["News Adapter"]
    REG --> HIST
    REG --> MACRO
    REG --> NEWS
    HIST --> NSNAP["Domain Governed Snapshot"]
    MACRO --> NSNAP
    NEWS --> NSNAP
    SCHED["Scheduler (last)"] -. approved trigger only .-> HIST
  end

  NSNAP -. future approved input .-> EVID
  KREP -. independent future input .-> FUTURE["Future Research (not v1.1 implementation scope)"]
  EVID -. independent future input .-> FUTURE
```

## Dependency Rules

- New source adapters may depend on Source Registry and public Data contracts only.
- Knowledge Repository may depend on Knowledge Contract and Platform contracts only.
- Presentation may not depend directly on new source adapters or Knowledge Repository in v1.1 without a separate approved interface.
- Knowledge and Evidence have no dependency edge between them.
- Scheduler may call only stable, authorized public interfaces and may not contain source parsing, validation logic, or report interpretation.

## Risk Assessment

| Risk | Why it matters | Mitigation / gate | Priority |
|---|---|---|---|
| Source license or terms ambiguity | News and some historical data may be restricted. | Source Registry approval must precede adapter work. | High |
| Source freshness mismatch | Daily, monthly, and event-driven inputs differ in cadence. | Domain-specific freshness contract and visible as-of state. | High |
| Knowledge curation drift | Unreviewed material could appear authoritative. | Versioned lifecycle, citation, coverage/gap declaration, curator review. | High |
| Multi-source semantic mismatch | Similar labels may have different definitions or times. | Keep source-specific Snapshots; aggregation requires separate Design Review. | High |
| Scheduler magnifies a defect | A bad manual flow becomes a repeated automated fault. | Manual-equivalence proof, observability, and failure policy before scheduler authorization. | Medium |
| v1.0 regression | New components could leak into released report path. | Additive packages, interface isolation, v1.0 regression suite as a release gate. | High |
| Scope creep toward investment advice | Knowledge context can be mistaken for recommendation. | Explicit product boundary; no Decision/Recommendation/Scoring/AI in v1.1. | High |

## Acceptance Criteria

- Diagrams preserve the frozen v1.0 flow.
- Risks have a stated mitigation and ordering implication.
- No diagram authorizes a new capability.

## Traceability

References V11-ARCH-CHARTER-001, V11-MIGRATION-ORDER-001, ARCH-FINAL-001, and ROADMAP-001.

## Revision History

| Version | Date | Change |
|---|---|---|
| 0.1 | 2026-07-19 | Initial v1.1 diagrams and risk assessment. |
