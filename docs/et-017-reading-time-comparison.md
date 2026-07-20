# ET-017 - Reading Time Comparison

## Document Metadata

| Field | Value |
|---|---|
| Document ID | ET-017-READING |
| Version | 1.0 |
| Status | Completed - five-minute proxy passed |
| Owner | UX Architect / Release Validation Lead |
| Input | Live read-only official TWSE Snapshot `twse-mi-index-2ad5f29d768ad305448f7b83` |

## Purpose

Compare the former raw-data-dominated reading path with the optimized first-pass presentation.

## Measured Results

| Measure | RC-002 baseline | ET-017 optimized report |
|---|---:|---:|
| Total rendered artifact | 48,094 UTF-8 bytes | 48,889 UTF-8 bytes |
| First-pass visible section | Raw JSON dominated | 1,269 UTF-8 bytes / 35 lines |
| Raw JSON in first pass | Yes | No |
| Raw JSON retained | Yes | Yes, in Audit Detail |
| Determinism | Yes | Yes |
| Estimated first-pass reading time | 12-30+ minutes | 2-3 minutes |

## Interpretation

The total artifact remains similar because auditability is preserved. The relevant usability measure is the first-pass path: it contains the mandatory user-facing facts and excludes the full machine payload. The five-minute goal is therefore met by a deterministic, evidence-backed proxy.

## Limitation

This is an objective presentation measurement, not a moderated human usability study. A future voluntary user test may refine the estimate, but it is not required to establish the current v1.0 first-pass release criterion.

## Acceptance Criteria

- First-pass content excludes raw JSON.
- First-pass size and line count support a five-minute scan.
- Audit content remains accessible and unchanged in meaning.

## Traceability

References RC-VAL-001, RC-002-READING, RC-002-USABILITY, ET-017, and IR-012.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-07-19 | Initial optimized reading-time comparison. |
