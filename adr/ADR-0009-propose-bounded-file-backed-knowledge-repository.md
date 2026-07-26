# ADR-0009 - Adopt a Bounded File-backed Knowledge Repository

## Document metadata

| Field | Value |
|---|---|
| Document ID | ADR-0009 |
| Status | Accepted |
| Owner | Chief Architect / Knowledge Architecture Owner |
| Proposed date | 2026-07-24 |
| Accepted date | 2026-07-24 |
| Related work | ET-046; RCR-004; KREP-V02-DISCOVERY-001; KREP-V02-BOUNDARY-001 |
| Related requirements | REQ-12101 through REQ-12109, registered in DOC-004 v1.9.0 |

## Context

WAR Pro has approved Knowledge, Source Registry, and pair-validation contracts but no governed retrieval boundary. The v0.2 plan identifies a narrow operability need: deterministic access to manifest-declared immutable records without changing v1.0 or introducing network, mutation, search, or generic storage.

## Decision

Adopt an additive internal Knowledge Repository with one fixed local manifest. It selects only manifest-declared immutable Knowledge/Source pairs, invokes the existing ET-020 validation pipeline, and returns a read-only receipt or deterministic fail-closed findings. The manifest owns membership and selector resolution only; existing contracts remain authoritative for all domain semantics.

## RCR-004 decision recommendation

RCR-004's selector and receipt recommendations are accepted as the requirement basis recorded in DOC-004 v1.9.0 and GOV-001. This ADR grants no implementation authority.

### Selector and lifecycle

- A selector SHALL contain one `knowledge_id`; it MAY contain exact `topic`, manifest-bound exact `source_id`, and one ISO-8601 date-only `effective_on`. Partial IDs, normalization, fuzzy search, ranges, ranking, priority, caller paths, and latest-version requests are forbidden.
- The manifest binds the selected Knowledge identity/version to a Source Registry identity/version. `source_id` is not inferred from a reference locator.
- `effective_on` matches only an inclusive closed interval: both `effective_from` and `effective_to` must exist and `effective_from <= effective_on <= effective_to`. A missing bound is ineligible for date-filtered selection.
- Default eligibility is Knowledge `published` and Source Registry `approved`. Every other or unknown lifecycle is ineligible; no override exists in v0.2.
- Exactly one eligible declaration succeeds. Zero/multiple matches, overlap, invalid selectors, or inconsistent bindings fail closed. No fallback, priority, latest-wins, or arbitrary ordering is allowed.

### Receipt and ownership

- The receipt SHALL be hybrid: it snapshots repository resolution evidence and references immutable authoritative Knowledge, Source Registry, and Validation Report facts. It is neither a content archive nor a second truth source.
- Repository owns the receipt envelope/version, normalized request outcome, manifest identity/version/digest, declared-pair reference, resolution result, and repository findings. The validator owns report timestamp, identity, status, stages, and findings. Caller owns supplied selector and validation timestamp. Existing contracts own content, lifecycle, citations, coverage, gaps, terms, locator, and hashes.
- Every terminal result, success or fail-closed, produces a receipt. A failure has result code and ordered non-sensitive findings, selector when recordable, and manifest identity only after successful loading; it contains no selected content or partial success. Success additionally records selected IDs/versions and validation-report reference/digest.
- The receipt must not embed source content, Knowledge explanation/principle, secrets, absolute paths, environment details, or claim complete/current/compatible/zero-vulnerability content.

## Alternatives considered

| Alternative | Decision | Reason |
|---|---|---|
| Bounded file-backed repository with fixed manifest | Accepted | Smallest additive boundary; deterministic and testable without a network or new dependency. |
| Embed lookup in `ResearchBuilder` | Rejected | Couples retrieval to Research and duplicates/proliferates validation and provenance responsibility. |
| Generic repository for all future domains | Deferred | Prematurely merges domains with different lifecycle, provenance, and retention rules. |
| Database, index, API, or remote source | Deferred | Adds operational and security scope unrelated to the currently proven gap. |

## Consequences and constraints

- REQ-12101..12109 are authorized requirements recorded in DOC-004 v1.9.0 and GOV-001; this ADR does not authorize contract/schema creation, implementation, fixtures, tests, dependency changes, or releases.
- RCR-004 establishes the effective-period, lifecycle, source binding, ambiguity, and receipt decisions. Path normalization and symlink policy remain ET-047 contract questions after a separate Work Order authorizes that scope.
- `ResearchBuilder` remains outside this boundary unless a separate interface review approves consumption of a receipt.
- The v1.0 path and existing contract versions remain unchanged; rollback must be removal of v0.2 additive artifacts only.

## Acceptance record and evidence boundary

Acceptance is recorded in `tasks/ADR-0009-acceptance-and-current-state-reconciliation.md` following IR-041. No standalone Repository file for IR-040 exists; the acceptance record preserves this Known Governance Boundary and does not reconstruct or backdate such evidence. ET-047 needs a separate Work Order and ET-048 remains unauthorized.

## Traceability

V02-PLAN-001; KREP-V02-DISCOVERY-001; KREP-V02-BOUNDARY-001; RCR-004; GOV-003; ADR-0006; V11-ARCH-CHARTER-001.

## Revision history

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-07-24 | Initial Proposed architecture decision from ET-046. |
| 0.2.0-proposed | 2026-07-24 | Added RCR-004 selector and receipt recommendations. Status stays Proposed; no requirements, schema, runtime, or task authorization changed. |
| 1.0.0 | 2026-07-24 | Accepted after IR-041; reconciled current registered REQ-12101..12109 baseline without altering historical proposal evidence. No implementation authorization granted. |