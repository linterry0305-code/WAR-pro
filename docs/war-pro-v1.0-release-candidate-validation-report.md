# WAR Pro v1.0 — Release Candidate Validation Report

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | RC-VAL-001 |
| Version | 1.0 |
| Status | Released ? WAR Pro v1.0 |
| Owner | Chief Software Architect / Product Architect |
| Product baseline | MVP-DEF-001 (Frozen) |
| Validation date | 2026-07-19 |

## Purpose

Assess the implemented WAR Pro v1.0 path against the frozen MVP: official data acquisition, governed Snapshot, read-only Evidence Package, and deterministic Morning Report.

## Scope

This report validates existing implementation and documents only. It creates no Engineering Task, Implementation Review, feature, Architecture change, ADR change, or code change.

## Normative Statements

1. Release Candidate validation SHALL distinguish technical execution evidence from product-usability evidence.
2. A release SHALL not be recommended while an MVP blocking condition lacks evidence.
3. Legacy artifacts outside the governed v1.0 execution path SHALL be identified rather than silently treated as governed.

## Informative Notes

The end-to-end report was generated from a live read-only official-source call. This verifies the current path at one point in time; it does not guarantee future external source availability.

## Validation Matrix

| Validation area | Evidence | Result |
| --- | --- | --- |
| End-to-end flow | TWSE → GovernedSnapshot → EvidencePackage → MorningReport executed successfully | PASS |
| Snapshot validation | Live Snapshot Validation status `valid` | PASS |
| Provenance | Snapshot ID, Source, acquisition time, content hash, and contract versions carried into Evidence and Report | PASS |
| Evidence boundary | Valid-Snapshot gate, immutable package, coverage/gaps, no Data write path | PASS |
| Morning Report boundary | Matching provenance required; deterministic pure render; no input mutation | PASS |
| Determinism | Same live Snapshot and Evidence produced equal Report objects | PASS |
| Regression | 65 tests passed | PASS |
| Governed Schema contracts | 9 active Data/Evidence/Presentation schemas parse and have governance metadata | PASS |
| Legacy Schema inventory | 5 root-level legacy schemas parse but lack `$schema`/`$id` governance metadata | OBSERVATION — excluded from v1.0 path |
| Architecture runtime boundary | Static audit found no Knowledge, Decision, Committee, Reports, AI, or network import in new Evidence/Presentation modules | PASS |
| Product five-minute usability | ET-017 first-pass view measured 1,269 UTF-8 bytes / 35 lines; raw JSON excluded from first pass | PASS |
| Governance document consistency | RC-001 alignment completed | PASS |

## End-to-End Evidence

| Field | Observed result |
| --- | --- |
| Source | `SRC-TWSE` |
| Snapshot | `twse-mi-index-2ad5f29d768ad305448f7b83` |
| Validation | `valid` |
| Evidence Package | `evidence-package-twse-mi-index-2ad5f29d768ad305448f7b83` |
| Morning Report | `morning-report-twse-mi-index-2ad5f29d768ad305448f7b83` |
| Determinism | `True` |
| Report size | 48,094 UTF-8 bytes |

## Remaining Governance Step

1. **IR-012 approval.** ET-017 supplies objective first-pass usability evidence and has no architecture impact. Formal review approval is required before the Release Candidate is declared ready.

## Constraints

- This report does not change the Frozen Product Baseline.
- The 5 legacy schemas are not adopted into the v1.0 governed path by this report.
- No recommendation is made to add AI, scoring, recommendation, or any Roadmap capability to v1.0.

## Acceptance Criteria

- The whole governed path has been executed against an official live source.
- Schema, provenance, validation, regression, architecture, and product-scope findings are separately reported.
- Any release blocker is evidence-based and explicit.

## Traceability

| Source | Validation use |
| --- | --- |
| ET-014 | Governed Snapshot input evidence. |
| ET-015 | Read-only Evidence Package evidence. |
| ET-016 | Morning Report output evidence. |
| MVP-DEF-001 | Five-minute first-user release standard. |
| MVP-BCR-001 | Existing blocker-based product baseline. |

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-07-19 | Initial Release Candidate validation. |

| 1.1 | 2026-07-19 | RC-001 governance closure reflected; governance blocker removed. |

| 1.2 | 2026-07-19 | RC-002 usability review confirmed the remaining blocker is presentation usability only. |

| 1.3 | 2026-07-19 | ET-017 usability evidence reflected; only IR-012 approval remains. |

| 1.4 | 2026-07-19 | IR-012 Approved; Release Candidate promoted to WAR Pro v1.0. |
