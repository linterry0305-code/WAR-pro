# ET-017 - Morning Report Presentation Optimization

## Document Metadata

| Field | Value |
|---|---|
| Document ID | ET-017 |
| Version | 1.0 |
| Status | Closed ? IR-012 Approved |
| Owner | Chief Software Architect / Product Architect / UX Architect |
| Related MVP condition | Five-Minute Morning Report usability |
| Inputs | Existing ET-014 GovernedSnapshot and ET-015 EvidencePackage |

## Purpose

Optimize Morning Report presentation so the first-user reading pass is compact and navigable, while preserving the existing governed facts and audit detail.

## Scope

Presentation renderer and focused tests only. No Data, Evidence, Schema, contract, provenance, validation, or Architecture change.

## Normative Statements

1. The renderer SHALL remain read-only and deterministic.
2. The first-pass report SHALL contain Quick Facts, fixed Contents, factual Market Overview, Coverage, Gaps, and Candidate List state.
3. Raw JSON, content hash, versions, identifiers, provenance, and detailed gap text SHALL be retained in Audit Detail rather than dominate the first pass.
4. Candidate List SHALL be rendered once from a supplied candidate-list payload and SHALL not be ranked or interpreted.
5. The renderer SHALL add no analysis, inference, recommendation, AI summary, Knowledge, Decision, scoring, or new data.

## Constraints

No Snapshot, Evidence Package, JSON Schema, contract, Data Foundation, Compatibility, Validation, Classification, Architecture, API, UI, database, scheduler, or background job change is included.

## Acceptance Criteria

- First-pass output excludes raw JSON.
- Audit Detail retains full raw source record and provenance facts.
- Matching inputs produce equal reports.
- Candidate-list inputs render deterministically without duplicate first-pass payload output.
- Focused and full regression tests pass.

## Traceability

- `ET-016`: preserves the governed read-and-render boundary.
- `RC-002-USABILITY`: resolves the identified presentation issue.
- `MVP-DEF-001`: supports the five-minute first-user outcome.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-07-19 | ET-017 completion record created. |
