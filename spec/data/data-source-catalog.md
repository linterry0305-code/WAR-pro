# Data Source Catalog

## Document Metadata

| Field | Value |
|---|---|
| Document ID | DATA-001 |
| Version | 1.1.0 |
| Status | Approved for the ET-014 v1.0 source boundary |
| Owner | Data Layer |
| Approver | Product Owner |
| Last updated | 2026-07-19 |
| Related documents | DOC-102, DOC-005, ET-002, ET-014 |

## Purpose and Scope

Define the candidate-source register and the one production-eligible source approved for the WAR Pro v1.0 Minimum Viable Snapshot. This catalog does not authorize additional endpoints, sources, or automatic scheduling.

## Normative Source Register

| Source ID | Provider | Intended domain | Endpoint | Terms / attribution reference | v1.0 status |
|---|---|---|---|---|---|
| SRC-TWSE | Taiwan Stock Exchange OpenAPI | Taiwan listed-market daily index snapshot | `https://openapi.twse.com.tw/v1/exchangeReport/MI_INDEX` | `https://www.twse.com.tw/en/terms/use.html` | Approved for ET-014 manual Minimum Viable Snapshot |
| SRC-TPEX | Taipei Exchange | OTC market data | TBD | TBD | Blocked — not in v1.0 ET-014 |
| SRC-MOPS | Market Observation Post System | Revenue, filings, disclosures | TBD | TBD | Blocked — not in v1.0 ET-014 |
| SRC-FRED | Federal Reserve Economic Data | US macroeconomic series | TBD | TBD | Blocked — not in v1.0 ET-014 |
| SRC-CB-TW | Taiwan official central-bank source | Exchange-rate / monetary context | TBD | TBD | Blocked — not in v1.0 ET-014 |

- ET-014 SHALL call only `SRC-TWSE` and only the registered endpoint.
- Every result SHALL retain Source ID, endpoint, retrieval timestamp, canonical content hash, terms reference, and validation status.
- A source failure SHALL be surfaced and SHALL NOT trigger a fallback source.

## Informative Notes

TWSE's official OpenAPI portal presents the API as an integration service. The associated website terms remain the recorded use and attribution reference. The current endpoint provides a daily market-index dataset; it is not represented as a replacement for real-time market data.

## Constraints

- No credentials, web scraping, endpoint alternatives, source substitution, or unverified automation is included.
- The remaining candidates are still `Blocked` and cannot be used in v1.0 without a future product decision and governed authorization.

## Acceptance Criteria

- The v1.0 source has an unambiguous provider, endpoint, and terms reference.
- The catalog distinguishes the approved single-source boundary from blocked candidates.
- Source failure remains visible and fails closed.

## Traceability

Implements REQ-02001, REQ-02004, REQ-02007, and REQ-02008; references OBJ-02004 and ET-014.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0-draft | 2026-07-19 | Initial candidate source register. |
| 1.1.0 | 2026-07-19 | Approved SRC-TWSE official OpenAPI as the single ET-014 manual Minimum Viable Snapshot source. |

