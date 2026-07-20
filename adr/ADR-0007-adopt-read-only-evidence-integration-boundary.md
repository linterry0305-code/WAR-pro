# ADR-0007 ??Adopt Read-only Evidence Integration Boundary

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | ADR-0007 |
| Status | Accepted |
| Owner | Chief Architect |
| Effective date | 2026-07-19 |
| Related task | ET-013 |
| Related documents | EVD-DES-001, EVD-INT-001, EVD-FLOW-001 |
| Related requirements | REQ-01008..REQ-01012, REQ-03001..REQ-03010, REQ-04001..REQ-04008, REQ-05001..REQ-05007 |

## Purpose

Record the proposed architectural boundary for future Evidence Integration.

## Scope

This ADR proposes a logical design decision. It does not authorize implementation, concrete schemas, storage, APIs, or a change to the approved layer model.

## Normative Statements

If accepted, future Evidence Integration SHALL consume public governed results through read-only logical contracts and SHALL produce provenance-preserving Evidence Packages without writing back to source layers.

## Informative Notes

This decision was accepted following IR-008. It is authoritative for future Evidence implementation boundaries.

## Context

ET-006 through ET-012 established governed Data results for validation, compatibility, classification, integrity, and observability. Future Research needs attributable Evidence Packages, but direct access to Data internals or duplicated governance rules would create coupling and conflicting sources of truth.

## Decision

1. Adopt a read-only Evidence Integration boundary based on EVD-INT-001.
2. Require all source access to use approved public result contracts, not Catalog internals or private implementations.
3. Preserve source provenance and explicit unavailable information in every future Evidence Package.
4. Keep Evidence and Knowledge as independent upstream inputs to future Research.
5. Require ET-014 to remain implementation-only within the accepted interface/design boundary; any deviation requires a new ADR and review.

## Alternatives Considered

| Alternative | Decision |
| --- | --- |
| Let Evidence read Data Catalog internals directly | Rejected: creates hidden coupling and exposes mutation-adjacent state. |
| Recalculate validation/compatibility/classification inside Evidence | Rejected: creates parallel governance rules and weakens traceability. |
| Merge Evidence and Knowledge before Research | Rejected: violates their approved independent upstream roles. |
| Define persistence/API before provider contract | Rejected: premature implementation detail without demonstrated need. |

## Consequences

### Positive

- Existing Data governance remains the single source of truth.
- Future providers can be added behind IF-EVD-001.
- Research can consume stable, attributable Evidence Packages without Data internal coupling.

### Costs and Limits

- ET-014 must supply adapter logic and provenance handling without relying on private shortcuts.
- Current Integrity Report timestamps are unavailable and must be disclosed, not inferred.
- Concrete schema, package identifier strategy, storage, and transport remain `TBD` until a separately authorized implementation design requires them.

## Constraints

- This ADR does not itself authorize implementation; subsequent product-aligned tasks remain separately authorized.
- No Evidence Provider, Repository, database, API, service, cache, pipeline, job, CLI, or external connector is created by this ADR.
- No existing Data, Validation, Compatibility, Classification, Summary, or Knowledge behavior is modified.

## Acceptance Criteria

- IR-008 confirms read-only, loose-coupled, and provenance-preserving boundaries.
- EVD-DES-001, EVD-INT-001, and EVD-FLOW-001 remain technology-neutral and implementation-free.
- ADR acceptance is recorded; future Evidence implementation still requires separate authorization.

## Traceability

| Requirement | ADR response |
| --- | --- |
| REQ-01008..REQ-01012 | Directional layer boundaries and future scope control |
| REQ-03001..REQ-03010 | Evidence provenance and no duplicated governance rules |
| REQ-04001..REQ-04008 | Evidence/Knowledge independence |
| REQ-05001..REQ-05007 | Cross-layer integration contract governance |

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 0.1-proposed | 2026-07-19 | Initial ET-013 ADR proposal. |

| 1.0-accepted | 2026-07-19 | Accepted after IR-008; read-only Evidence boundary is authoritative. |


