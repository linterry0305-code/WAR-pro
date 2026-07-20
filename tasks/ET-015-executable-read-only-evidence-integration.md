# ET-015 — Executable Read-only Evidence Integration

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | ET-015 |
| Version | 1.0 |
| Status | Closed — IR-010 Approved |
| Owner | Chief Software Architect |
| Related MVP blocker | #2 — Executable Read-only Evidence Integration |
| Related ADR | ADR-0007 (Accepted) |
| Related input contract | `GovernedSnapshot` / ET-014 |

## Purpose

Resolve MVP Blocking Capability #2 by converting one valid ET-014 governed Snapshot into an immutable, provenance-preserving, read-only Evidence Package.

## Scope

ET-015 adds only `war_pro.evidence`, the Evidence Package contract, focused tests, a boundary compliance report, traceability, and IR-010 material.

## Normative Statements

1. `EvidencePackageGenerator` SHALL accept only a `GovernedSnapshot` whose Validation status is `valid`.
2. It SHALL produce immutable Evidence items and an immutable Evidence Package.
3. It SHALL copy source facts and provenance only; it SHALL not analyse, score, infer, decide, fetch, retry, persist, or write back.
4. It SHALL declare covered and not-covered content, plus explicit gaps.
5. Identical governed Snapshot input SHALL produce identical Evidence Package output.
6. The Evidence module SHALL not import or use Knowledge, AI, Decision, Report, scheduler, or legacy Evidence modules.

## Informative Notes

The package's generation timestamp is the supplied Snapshot acquisition timestamp. This avoids a hidden "current time" input and makes output deterministic for the same governed Snapshot.

## Constraints

- No ET-014 Snapshot, Data Foundation, Validation Pipeline, Compatibility, Classification, Summary, Knowledge, ADR, or Architecture artifact is modified.
- No AI analysis, WUZHI analysis, Decision Engine, Morning Report, scheduler, job, database, API, UI, multi-source aggregation, cache, write-back, or auto retry is added.

## Acceptance Criteria

- A valid Snapshot becomes one Evidence Package with immutable source observation data.
- Provenance contains Snapshot ID, Source, acquisition time, source-contract version, and content hash.
- Coverage explicitly separates supplied content from unsupported content.
- Gaps explicitly identify unavailable or unsupported content.
- Invalid Snapshot input is rejected without repair or fallback.
- Focused and full regression tests pass.

## Traceability

| Source | ET-015 response |
| --- | --- |
| MVP-B2-SCOPE-001 | Implements only the minimum read-only Evidence responsibility. |
| ADR-0007 | Uses public Snapshot input; no Data internal access or write path. |
| EVD-INT-001 | Implements read-only provenance, unavailable-fields, immutability, and deterministic ordering principles. |
| ET-014 | Consumes `GovernedSnapshot` as the sole input. |

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-07-19 | Initial ET-015 implementation record. |

