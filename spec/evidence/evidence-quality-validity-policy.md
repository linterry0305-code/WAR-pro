# Evidence Quality and Validity Policy

## Document Metadata

| Field | Value |
|---|---|
| Document ID | EVD-002 |
| Version | 1.0.0 |
| Status | Approved — baseline retained; deferred scope remains explicit |
| Owner | Evidence Layer |
| Approver | Product Owner |
| Last updated | 2026-07-19 |
| Related documents | DOC-103, EVD-001, DATA-002, DATA-003 |

## Purpose and Scope

Define the conceptual distinction between Evidence quality, interpretation confidence, freshness, and validity. It does not set numeric scores or decay formulas.

## Normative Policy

- Evidence quality shall evaluate completeness, freshness, source reliability, consistency, and explainability.
- Confidence shall express confidence in the interpretation of the observation; it shall not be substituted for source quality.
- Validity shall indicate whether Evidence remains active, stale, expired, or unknown under a future approved category policy.
- Evidence shall preserve original observation and provenance even if it becomes stale or expires.
- A downstream consumer shall be able to identify a quality limitation, confidence limitation, or validity limitation independently.

## Informative Notes

Candidate validity windows may vary by market price, institutional flow, financial statement, monthly revenue, macro event, or news item. Specific lifetimes, weighting, decay formulas, and confidence caps are `TBD`.

## Constraints

- No numeric scoring formula, weight, historical backtest, or threshold is approved by this policy.
- Stale evidence shall not be silently presented as current.

## Acceptance Criteria

- Quality, confidence, and validity are non-overlapping concepts.
- The policy supports time-sensitive evidence without overwriting historical facts.

## Traceability

Implements REQ-03003, REQ-03005 through REQ-03007, and REQ-03009.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0-draft | 2026-07-19 | Initial Evidence quality and validity policy. |

