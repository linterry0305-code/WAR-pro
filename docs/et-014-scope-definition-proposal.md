# ET-014 Scope Definition Proposal ??Governed Data Acquisition and Daily Snapshot

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | ET-014-SCOPE-001 |
| Version | 1.0-approved |
| Status | Approved — implemented and closed |
| Owner | Chief Product Architect |
| Related product baseline | MVP-DEF-001, MVP-BCR-001 |
| Related architecture | DOC-001, DOC-102 |
| Related task identifier | ET-014 (redefined proposal only) |

## Purpose

Define a product-aligned proposed scope for ET-014 that directly addresses the first currently identified MVP blocking capability: governed production data acquisition and a current daily Snapshot.

## Scope

This approved scope governs ET-014 implementation authority only. It does not authorize Evidence Integration, Research, Review, Decision, Presentation, scheduling, or any other MVP blocker.

## Normative Statements

1. ET-014 addressed only MVP Blocking Capability 1: governed production data acquisition and a current daily Snapshot.
2. ET-014 SHALL produce or accept a governed current Snapshot that can enter the existing Data validation, integrity, and summary path with visible source status.
3. ET-014 SHALL use only Product Owner-approved, production-eligible sources whose licensing and terms are documented before use.
4. ET-014 SHALL fail closed when a required source, timestamp, contract, or validation condition is unavailable.
5. ET-014 SHALL not claim to resolve Evidence Integration or the end-to-end morning brief blocker.

## Informative Notes

This proposal replaces the earlier informal association of ET-014 with Evidence Integration. No ET-014 implementation was authorized or created under that former association, so this is a product-scope alignment rather than an Architecture change.

## MVP Blocking Capability Alignment

| Item | Definition |
| --- | --- |
| Blocking capability | Governed production data acquisition and current daily Snapshot |
| First-user outcome | User can obtain a current, source-identified Data Snapshot without editing raw JSON or source code. |
| Release risk removed | A morning brief cannot silently rely on stale, manually assembled, unlicensed, or unknown-origin input. |
| Existing assets reused | Data contracts, catalog, validation, integrity verification, validation report, and integrity summary from ET-006 through ET-012. |
| Not resolved | Evidence Package generation, Research/Review/Decision/Presentation, scheduled report delivery. |

## Approved In-Scope Outcome

For at least one Product Owner-approved source, a first user can initiate a supported daily acquisition flow that:

1. identifies the source and its terms reference;
2. captures a current source Snapshot with an as-of timestamp and content hash;
3. runs the existing Data validation and integrity path;
4. exposes validated, incomplete, or failed source status explicitly;
5. makes the resulting governed Snapshot available to downstream approved consumers.

## Explicit Exclusions

- Read-only Evidence Integration and ET-013/ADR-0007 implementation.
- Knowledge, Research, Review, Decision, Committee, and Presentation work.
- Automatic trading, investment recommendation, or portfolio features.
- External API publication, database persistence beyond an approved current Data scope, cache, dashboard, mobile app, and backtesting.
- Fixed-time scheduling, notification delivery, or background jobs unless Product Owner separately confirms these as a v1.0 minimum need.
- Additional data sources beyond the minimum approved source needed for first-user MVP verification.

## Product Decisions Required Before Authorization

| Decision | Current status | Why it is required |
| --- | --- | --- |
| Minimum production-eligible source | Resolved — SRC-TWSE official OpenAPI `MI_INDEX` | Single official source with documented endpoint and terms reference. |
| User-initiated versus scheduled daily run | Resolved — user initiated | No schedule or background job is permitted in v1.0 ET-014. |
| Minimum Snapshot content for the first brief | Resolved — canonical TWSE `MI_INDEX` payload plus provenance metadata | Includes source, endpoint, retrieval/as-of time, content hash, status, immutable Data Record, and Validation Report. |

## Verification of Blocking Capability Resolution

ET-014 may be considered to resolve Blocking Capability 1 only when a documented first-user acceptance demonstration shows:

1. the user initiates the supported acquisition flow without raw JSON or source-code preparation;
2. the resulting Snapshot identifies source, as-of time, terms reference, content hash, and status;
3. the Snapshot passes or explicitly fails the existing validation/integrity process deterministically;
4. unavailable, partial, invalid, or source-failure conditions fail closed and are visible to the user;
5. the exact input and resulting governed Snapshot can be traced and reproduced.

## Architecture Impact

None. ET-014 uses the current Data Layer public contracts and shall not change Layer Dependency or Evidence/Knowledge independence.

## Constraints

- ET-014 is authorized only for the resolved single-source, manual Minimum Viable Snapshot scope.
- This approved scope excludes all product abilities other than the ET-014 acquisition and Snapshot boundary.
- Any scope that does not directly resolve Blocking Capability 1 shall be excluded from WAR Pro v1.0 under the Product Baseline Freeze Rule.

## Acceptance Criteria

- The proposal maps ET-014 to exactly one MVP blocking capability.
- Release risk, explicit exclusions, verification criteria, and pre-authorization decisions are clear.
- The scope authorizes ET-014 without altering Architecture.
- ET-013 is closed; ET-014 remains deliberately independent of Evidence Integration and proceeds only for MVP Blocking Capability 1.

## Traceability

| Source | Proposal use |
| --- | --- |
| MVP-DEF-001 | Frozen first-user outcome and Scope Freeze Rule |
| MVP-BCR-001 | Blocking Capability 1 and engineering-work conclusion |
| PCA-001 | Release Hold rationale and evidence standard |
| DOC-001 / DOC-102 | Data Layer and traceability boundaries |

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 1.0-approved | 2026-07-19 | Initial product-aligned ET-014 scope definition proposal. |



