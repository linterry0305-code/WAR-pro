# DR-001 ??Change Impact Health Indicator

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | DR-001-D |
| Status | Approved |
| Owner | Chief Architect |
| Review type | Design Review |
| Related ADR | ADR-0004 |
| Related requirements | REQ-00043, REQ-00044 |
| Classification | Internal project specification |

## Purpose

Define a lightweight architecture-health indicator for observing how many existing modules would require changes when adding one logical module.

## Scope

The indicator applies during Design Review. It is not a productivity target, a release gate by itself, or a substitute for judgment about safety, security, or correctness.

## Normative statements

1. A Design Review SHALL document the expected existing-module changes for any proposed new logical module.
2. The preferred target is changes to **two or fewer** existing modules.
3. An expected impact above two existing modules SHALL trigger a coupling discussion and recorded rationale; it SHALL NOT automatically reject a design.

## Informative measurement

Count only existing modules whose public interface, responsibility, or internal implementation would need modification to add the proposed module. Creating a new adapter or a new consumer through an existing stable interface normally does not count as changing an existing module.

## Constraints

- This is a non-binding health indicator.
- Safety, security, legal, or domain-correctness requirements may justify a higher impact.
- The indicator must not be used to bypass required ADRs or interface review.

## Acceptance Criteria

- DR-001 records the baseline method and target.
- Future DR packages include an impact estimate and rationale when the target is exceeded.

## Traceability

| Requirement | Artifact section |
| --- | --- |
| REQ-00043 | Normative statements |
| REQ-00044 | Acceptance Criteria |

## Revision History

| Version | Date | Change |
| --- | --- |
| 0.1 | 2026-07-19 | Initial DR-001 health indicator. |

