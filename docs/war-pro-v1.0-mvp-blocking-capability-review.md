# WAR Pro v1.0 ??MVP Blocking Capability Review

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | MVP-BCR-001 |
| Version | 1.0 |
| Status | Superseded ? historical product assessment; current release authority is RC-VAL-001 and RC-001 |
| Owner | Chief Product Architect |
| Related documents | MVP-DEF-001, PCA-001 |
| Assessment date | 2026-07-19 |

## Current Governance Notice

This historical assessment is superseded by RC-001 status alignment and the current Release Candidate records. Its earlier pending/blocker statements are not current governance state.

## Purpose

Assess the three currently identified v1.0 MVP blocking capabilities against the frozen Product Baseline, focusing on the first user's actual morning-brief workflow.

## Scope

This review evaluates existing capability sufficiency only. It does not create an Engineering Task or Implementation Review, authorize ET-014, modify Architecture, add requirements, or expand MVP scope.

## Normative Statements

1. Each blocker SHALL be assessed against the first user's ability to complete the five-minute morning-brief workflow without using raw JSON or source code.
2. Existing capability SHALL count as sufficient only when it is governed, connected to the product flow, and demonstrated for the relevant user scenario.
3. An unverified legacy artifact or pending design SHALL NOT be counted as released MVP capability.
4. Recommendations SHALL remain limited to existing capability sufficiency or engineering work required.

## Informative Notes

Engineering work required does not imply that every underlying component must be built from scratch. Existing legacy artifacts may be reusable implementation inputs after separate validation, but they are not current release evidence.

## MVP Blocking Capability Matrix

| Blocking capability | First-user scenario | Current gap | Release risk removed when complete | Existing capability sufficient? | Recommendation |
| --- | --- | --- | --- | --- | --- |
| Governed production data acquisition and current daily snapshot | Before market open, user obtains current Taiwan/ETF and relevant global context without preparing technical input files | Data contracts, catalog, validation, and integrity exist, but no approved user-accessible acquisition path or current production snapshot workflow is evidenced | Prevents stale, unknown-origin, or manually hand-assembled inputs from being presented as a morning brief | No | Engineering work required |
| Executable read-only Evidence Integration | User sees governed results transformed into traceable evidence with provenance, gaps, and unavailable fields | Historical state (superseded): ET-013 was design-only; current state: ET-015 is closed and produces the governed read-only Evidence Package | Prevents unsupported inference and broken traceability between Data results and research | No | Engineering work required |
| Governed end-to-end morning brief flow | User reads a five-minute brief showing facts, evidence, uncertainty, research context, and decision context | No approved connected Research ??Review ??Decision ??Presentation flow consumes the governed path | Prevents release of a Data-only system that cannot deliver the defined user outcome | No, not yet demonstrated | Engineering work required; reuse may be possible |

## User Scenario Mapping

### 1. Governed production data acquisition and current daily snapshot

**Scenario:** At approximately pre-market time, the first user opens WAR Pro and requests the current morning brief. The user should not prepare a JSON file, run a command, or decide whether a source is current.

**Missing capability:** A supported path that obtains or accepts current licensed inputs, preserves a governed snapshot, and exposes source status for brief generation.

**Existing capability:** ET-006 through ET-012 can validate, catalogue, preserve, and summarize a supplied governed result. They do not provide a proven first-user acquisition workflow.

**Conclusion:** Engineering work is required. Existing Data Foundation reduces the work because the downstream contract, validation, integrity, and observability capabilities already exist.

### 2. Executable read-only Evidence Integration

**Scenario:** The user reads a statement such as ?ource snapshot is incomplete??or ? Schema change affects compatibility??and can see which governed result produced that evidence and what is unavailable.

**Missing capability:** An executable read-only path that converts approved public Data results into provenance-preserving Evidence Packages, without recalculating governance rules or writing back to Data.

**Existing capability:** Historical state (superseded): ET-013 documented the boundary before ET-015 delivered the runtime Evidence Package.

**Conclusion:** Engineering work is required. ET-013, if approved, would reduce ambiguity but does not itself satisfy the user scenario.

### 3. Governed end-to-end morning brief flow

**Scenario:** The user receives one concise, human-readable output that identifies snapshot/source status, separates fact from inference, presents supporting and opposing evidence, declares gaps, and leaves the investment decision to the user.

**Missing capability:** A governed connection from Evidence and independent Knowledge through Research, Review, Decision, and Presentation to the specified brief.

**Existing capability:** Legacy Evidence, Decision, Committee, and Report artifacts may exist, but no approved evidence demonstrates that they consume the governed Data/Evidence contracts or satisfy the frozen v1.0 traceability path.

**Conclusion:** Engineering work is required for release evidence. Reuse of legacy components may be feasible, but only after they are assessed and integrated against the approved product contracts; reuse alone is not sufficient today.

## Release Risk Assessment

| Risk | Current state | Release impact | Risk status after the corresponding capability is complete |
| --- | --- | --- | --- |
| Brief uses stale, unlicensed, manually assembled, or unknown-origin input | No governed first-user acquisition workflow demonstrated | High: source status and reproducibility cannot be assured | Controlled by governed acquisition and snapshot status |
| Brief contains unsupported interpretation or loses provenance | No executable Evidence Integration | High: facts, evidence, and inference cannot reliably be separated | Controlled by read-only, provenance-preserving Evidence Packages |
| First user cannot obtain the defined five-minute output | No approved end-to-end product flow | Blocking: core MVP outcome is unavailable | Controlled by an end-to-end demonstrated brief flow |

## Recommendation

### 1. Governed production data acquisition and current daily snapshot

**Engineering work required.** The existing Data Foundation is sufficient as a downstream foundation, but it is not a first-user data-acquisition experience.

### 2. Executable read-only Evidence Integration

**Engineering work required.** Historical state (superseded): the ET-013 design was later implemented and closed as ET-015.

### 3. Governed end-to-end morning brief flow

**Engineering work required.** Existing legacy components may reduce implementation effort, but they are not enough for release until they are verified and connected to the governed product flow.

## Fact, Inference, and Open Question Summary

### Fact

- ET-006 through ET-012 are closed Data Foundation / observability capabilities.
- Historical state (superseded): ADR-0007 is Accepted, IR-008 is Approved, and ET-015 provides executable Evidence integration.
- MVP-DEF-001 requires a first user to complete a reproducible, human-readable morning brief workflow without raw JSON or source code.

### Inference

All three currently identified blockers require engineering work before the full WAR Pro v1.0 morning-brief product can be released.

### Open Questions

- Can a manually initiated, rather than scheduled, acquisition flow satisfy the first release?
- Which legacy components can pass an integration assessment without semantic or traceability changes?
- Which licensed input sources are the minimum viable production set?

## Constraints

- This review does not authorize ET-014 or any other Engineering Task.
- It does not alter the v1.0 Product Baseline, Architecture, Layer Dependency, Data Foundation, or Roadmap.
- It does not add new release blockers; it evaluates only the three currently identified ones.

## Acceptance Criteria

- Each blocker has a user scenario, current gap, release risk, existing-capability assessment, and binary recommendation.
- Existing artifacts are not credited without governed end-to-end evidence.
- The review does not create a feature or engineering authorization.

## Traceability

| Source | Review use |
| --- | --- |
| MVP-DEF-001 | First-user workflow and v1.0 scope-freeze rule |
| PCA-001 | Currently identified release blockers and Hold decision |
| ET-006..ET-012 / IR-001..IR-007 | Completed governed Data Foundation evidence |
| ET-013 / ADR-0007 | Superseded historical design context |

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-07-19 | Initial MVP blocking capability review. |

