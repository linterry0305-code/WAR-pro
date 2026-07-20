# DOC-101 ??Chapter 01: Core Architecture

## Document Metadata

| Field | Value |
|---|---|
| Document ID | DOC-101 |
| Version | 1.0.0 |
| Status | Approved — baseline retained; deferred scope remains explicit |
| Owner | Chief Architect |
| Approver | Product Owner |
| Last updated | 2026-07-18 |
| Related documents | DOC-001, DOC-003, DOC-005 |

## Purpose and Scope

Define responsibility boundaries and allowed dependency directions for the WAR Pro architecture baseline.

## Normative Requirements

- **REQ-01008** ??A layer shall consume only the upstream artefacts defined by DOC-001 or an approved contract.
- **REQ-01009** ??Downstream layers shall not mutate Data, Evidence, or Knowledge owned by upstream layers.
- **REQ-01010** ??External source access shall be isolated to the Data Layer.
- **REQ-01011** ??Presentation shall not create analysis, evidence, or decisions.
- **REQ-01012** ??Research, Review, Decision, and Presentation are future layers and shall not be implemented under the Foundation baseline.

## Informative Notes

The architecture is platform-first: Data, Evidence, Knowledge, scheduler, catalog, and governance are shared platform capabilities; user-facing applications are downstream consumers.

## Constraints

New direct dependency paths require ADR review. In particular, Knowledge must not depend on Evidence by convenience.

## Acceptance Criteria

- The dependency direction is unambiguous.
- Evidence and Knowledge independence remains explicit.
- Future layers are named but not prematurely implemented.

## Traceability

Implements REQ-01001..01007 and adds REQ-01008..01012 to DOC-004.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0-draft | 2026-07-18 | Initial core architecture chapter. |

