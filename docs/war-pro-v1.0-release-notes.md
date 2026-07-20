# WAR Pro v1.0 Release Notes

## Document Metadata

| Field | Value |
|---|---|
| Document ID | REL-NOTES-001 |
| Version | 1.0.0 |
| Status | Released |
| Release date | 2026-07-19 |
| Owner | Chief Product Architect / Release Manager |

## Release Summary

WAR Pro v1.0 is released as a governed, read-only Morning Report workflow for a first user: official TWSE data -> validated immutable Snapshot -> immutable Evidence Package -> deterministic Morning Report.

## Included Capabilities

- Manual official TWSE acquisition and reproducible governed Snapshot.
- Contract validation, integrity verification, compatibility governance, and reporting.
- Immutable, provenance-preserving Evidence Package with Coverage and Gap declarations.
- Deterministic, fail-closed, read-only Morning Report.
- Five-minute first-pass presentation: Quick Facts, Contents, factual tables, Coverage and Gap tags, Candidate List state, and separate Audit Detail.

## Quality Evidence

- 66 full regression tests passed.
- Official-source end-to-end validation passed.
- Report provenance and validation remain visible.
- First-pass report measured 1,269 UTF-8 bytes / 35 lines; full audit detail remains available without obstructing the initial reading path.

## Exclusions

v1.0 intentionally excludes AI analysis, Five Wisdom, Knowledge, Decision, Recommendation, ranking, scoring, scheduler, UI, API, database, multi-source, portfolio, risk control, backtesting, and agent collaboration.

## Traceability

References ET-006 through ET-017, IR-001 through IR-012, RC-001, RC-002, and REL-DECL-001.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-19 | Initial WAR Pro v1.0 release. |
