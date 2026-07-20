# Evidence Integration Design

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | EVD-DES-001 |
| Version | 1.0 |
| Status | Approved — design baseline |
| Owner | Chief Architect |
| Related task | ET-013 |
| Related ADR | ADR-0007 (Accepted) |
| Related requirements | REQ-01008..REQ-01012, REQ-03001..REQ-03010, REQ-05001..REQ-05007 |

## Purpose

Define the logical design for integrating existing governed Data results into a future Evidence Layer without implementing Evidence functionality.

## Scope

This design defines responsibilities, boundaries, dependencies, extension points, and read-only data flow for a future Evidence implementation. It does not define executable classes, concrete schemas, APIs, storage, or pipelines.

## Normative Statements

1. Evidence Integration SHALL be read-only: it may consume approved result contracts but SHALL NOT modify Data, Catalog, Validation, Compatibility, Classification, or Summary outputs.
2. Evidence SHALL receive governed results through the approved logical contracts in EVD-INT-001 and SHALL NOT access Data Layer internal state.
3. Evidence SHALL preserve provenance by carrying a source contract identifier, source object type, source identifier, and source observation timestamp when available.
4. Evidence SHALL NOT duplicate Validation, Compatibility, Classification, Integrity, or Metrics rules.
5. Evidence and Knowledge SHALL remain independent upstream inputs to future Research.

## Informative Notes

The future Evidence Layer transforms existing governed results into attributable evidence packages. It does not decide whether an investment action is appropriate; future Research and Decision layers retain that responsibility.

## Module Responsibility

| Module | Responsibility | Boundary |
| --- | --- | --- |
| Data | Produce validated, classified, compatible, and summarized governed results | Does not create Evidence Packages. |
| Evidence Integration Adapter | Translate supplied public result contracts into logical Evidence Inputs | Does not read Data internals or persist data. |
| Evidence Provider | Convert logical Evidence Inputs into Evidence Packages with provenance | Does not revalidate, recalculate, or mutate source results. |
| Evidence Aggregation Contract | Define a stable package shape for downstream consumption | Does not prescribe storage or transport. |
| Research (future) | Consume Evidence Packages alongside independent Knowledge inputs | Does not modify Evidence or Knowledge sources. |

## Dependency Direction

```text
Public Data Result Contracts
        ??Evidence Integration Adapter
        ??IF-EVD-001 Evidence Provider
        ??IF-EVD-002 Evidence Aggregation Contract
        ??Future Research

Independent Knowledge ?????????????????????????????????Future Research
```

### Allowed Dependencies

- Evidence Integration Adapter ??approved public Data result contracts.
- Evidence Provider ??logical Evidence Input Contract.
- Future Research ??Evidence Aggregation Contract and independent Knowledge contract.

### Forbidden Dependencies

- Evidence ??Data Catalog internals, mutation methods, storage, or private implementation details.
- Data ??Evidence Provider or Evidence Package.
- Evidence ??Knowledge implementation or Knowledge storage.
- Evidence ??Decision, Presentation, API, database, cache, background job, or external connector in ET-014.

## Extension Points

| Extension point | Purpose | Constraint |
| --- | --- | --- |
| Additional Evidence Provider | Add a new read-only converter for a new approved result contract | Must implement IF-EVD-001 without altering existing providers. |
| New source contract adapter | Convert a future approved contract into an Evidence Input | Requires interface review if it changes public semantics. |
| Package consumer | Add Research or reporting consumers | Must consume IF-EVD-002; may not depend on provider internals. |

## Constraints

- ET-013 creates no executable Evidence component.
- Concrete Evidence schema, persistence, API, cache, pipeline, CLI, and background job are `TBD` and out of scope.
- Evidence scoring, quality weighting, freshness decay, conflict resolution, and investment conclusions remain governed by DOC-103 and future Research specifications; they are not invented here.

## Acceptance Criteria

- Responsibility and boundary table distinguishes Data, Evidence, and future Research roles.
- Dependency direction preserves Evidence/Knowledge independence.
- A future authorized Evidence implementation can implement against EVD-INT-001 without requiring Data internal access.
- No executable Evidence file, concrete schema, API, database, or pipeline is created by ET-013.

## Traceability

| Requirement | Design response |
| --- | --- |
| REQ-01008..REQ-01012 | Directional layer boundaries and future-layer scope control |
| REQ-03001..REQ-03010 | Evidence provenance and governed Evidence Layer boundaries |
| REQ-04001..REQ-04008 | Evidence/Knowledge independence preserved |
| REQ-05001..REQ-05007 | Cross-layer contract and integration traceability |

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 0.1-proposed | 2026-07-19 | Initial ET-013 design proposal. |


