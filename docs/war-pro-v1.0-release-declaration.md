# WAR Pro v1.0 Release Declaration

## Document Metadata

| Field | Value |
|---|---|
| Document ID | REL-DECL-001 |
| Version | 1.0.0 |
| Status | Released |
| Release date | 2026-07-19 |
| Authority | Chief Product Architect / Release Manager / Repository Governance Authority |

## Declaration

**WAR Pro v1.0 is formally released.**

The released product is the governed, read-only path from one official TWSE data source to a validated immutable Snapshot, immutable Evidence Package, and deterministic Five-Minute Morning Report.

## Release Conditions Confirmed

| Condition | Status |
|---|---|
| Foundation, governance, Architecture, and design baselines | Complete |
| ET-006 through ET-017 | Closed |
| IR-001 through IR-012 | Approved |
| ADR-0002 through ADR-0007 | Accepted |
| RC-001 Repository Governance Closure | Pass |
| RC-002 Morning Report Usability Validation | Pass |
| Five-minute first-pass outcome | Pass: 1,269 UTF-8 bytes / 35 lines; estimated 2-3 minutes |
| Full regression | Pass: 66 tests |

## Product Scope Freeze

The v1.0 Product Baseline remains frozen. Future capabilities belong to the existing v1.1, v1.2, or v2.0 roadmap and are not part of this release.

## Repository Release Note

This declaration closed the v1.0 documentation and governance baseline. Repository publication was subsequently completed as a separate operation: `main` tracks `origin/main`, and the annotated `v0.1.0` tag identifies the released repository baseline. The product-scope declaration and the repository-publication record remain distinct.

## Repository Publication Record

| Field | Value |
|---|---|
| Verification date | 2026-07-24 |
| Primary branch | `main` |
| Remote | `origin` — `https://github.com/linterry0305-code/WAR-pro.git` |
| Released repository tag | Annotated `v0.1.0` |
| Immutable baseline commit | `434cf37c06c7f8652a28f9cda9fa30b99646c365` |
| Verified alignment | `HEAD`, `main`, `origin/main`, and `v0.1.0^{}` resolve to the immutable baseline commit. |

This record does not change the frozen product scope, architecture, API, runtime behaviour, dependencies, or release tag.

## Traceability

References REL-NOTES-001, CHANGELOG-001, ARCH-FINAL-001, CAP-SUMMARY-001, LESSONS-001, RC-001, RC-002, and the traceability matrix.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-19 | Formal WAR Pro v1.0 release declaration. |
| 1.0.1 | 2026-07-24 | Recorded the separately completed repository publication and immutable `v0.1.0` baseline. |
