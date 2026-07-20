# ET-014 — Production Data Acquisition and Daily Snapshot

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | ET-014 |
| Version | 1.0 |
| Status | Closed — IR-009 Approved |
| Owner | Lead Engineer |
| Approver | Product Owner / Chief Software Architect |
| Related product baseline | MVP-DEF-001 |
| Related MVP blocker | Governed production data acquisition and daily Snapshot |
| Related requirements | REQ-02001, REQ-02003, REQ-02004, REQ-02007, REQ-02008 |

## Purpose

Resolve MVP Blocking Capability #1 by providing one user-initiated, source-identified, reproducible minimum viable Snapshot from a single official source.

## Scope

ET-014 implements only the manual Taiwan Stock Exchange (TWSE) OpenAPI `MI_INDEX` acquisition path, governed Snapshot generation, the `GovernedSnapshot` contract, and use of the existing validation path.

## Normative Statements

1. ET-014 SHALL use only `SRC-TWSE` through the fixed official endpoint `https://openapi.twse.com.tw/v1/exchangeReport/MI_INDEX`.
2. Each manual acquisition SHALL canonicalize the JSON payload, create a SHA-256 content hash, and derive a stable Snapshot identity from that content.
3. The acquisition SHALL record source identity, official terms reference, retrieval timestamp, source endpoint, and validation status.
4. The acquisition SHALL reuse `InMemoryDataCatalog` and `DataValidationPipeline`; it SHALL NOT duplicate or change their rules.
5. Invalid, empty, malformed, or unavailable source payloads SHALL fail closed and SHALL NOT substitute another source.
6. A successful `GovernedSnapshot` SHALL expose the Source Definition, Source Snapshot, immutable Data Record, canonical payload, and Validation Report as the single downstream input package.

## Informative Notes

The official OpenAPI portal states that TWSE provides the APIs for integration. The website terms remain the attribution and use reference recorded with every source definition. This ET does not claim that the data provides real-time intraday market information; the Snapshot as-of time is the user-triggered retrieval time.

## Constraints

- No Evidence Integration, AI Review, Decision, Presentation, morning report, scheduler, background job, UI, API, database, multiple sources, or future enhancement is included.
- ET-006 through ET-013 implementations are not modified.
- Evidence and Knowledge remain independent upstream inputs.

## Acceptance Criteria

- A manual user-triggered call retrieves bytes from the official TWSE endpoint.
- Identical valid source payloads produce the same canonical content hash and Snapshot identifier.
- Each successful Snapshot passes the existing Validation Pipeline with overall status `valid`.
- The governed package is complete and immutable through its existing Data objects.
- Failure cases fail closed without a fallback source.

## Traceability

| Requirement | Implementation evidence |
| --- | --- |
| REQ-02001 | `ManualTwseSnapshotAcquirer` uses the single official source boundary. |
| REQ-02003 | `DataRecord` retains source ID, retrieval-derived as-of time, and Snapshot reference. |
| REQ-02004 | `SourceSnapshot` records retrieval timestamp, hash, and validated status. |
| REQ-02007 | Unavailable or malformed source content raises `ContractError`; no substitute source is used. |
| REQ-02008 | Source terms reference and validation status are preserved in the governed package. |

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-07-19 | Authorized ET-014 implementation record. |

