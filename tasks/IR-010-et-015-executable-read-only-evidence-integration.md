# IR-010 — ET-015 Executable Read-only Evidence Integration

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | IR-010 |
| Version | 1.0 |
| Status | Approved — ET-015 Closed |
| Owner | Chief Software Architect |
| Related task | ET-015 |
| Related MVP blocker | #2 — Executable Read-only Evidence Integration |
| Related ADR | ADR-0007 (Accepted) |

## Purpose

Request implementation review of ET-015's controlled valid-Snapshot-to-Evidence conversion.

## Scope

Review only the new `war_pro.evidence` package, Evidence Package contract, focused tests, boundary report, traceability, and completion report.

## Normative Statements

1. IR-010 SHALL confirm that ET-015 resolves only MVP Blocking Capability #2.
2. IR-010 SHALL confirm valid-Snapshot gating, immutability, provenance, coverage, gaps, and deterministic output.
3. IR-010 SHALL confirm read-only Data usage and complete Knowledge decoupling.
4. IR-010 SHALL confirm no prohibited capability is introduced.

## Informative Notes

ET-015 does not make WAR Pro v1.0 releasable by itself; the end-to-end morning-brief blocker remains independent.

## Constraints

IR-010 must not be interpreted as authorization for AI, Knowledge integration, Research, Decision, Morning Report, UI, scheduling, persistence, API, or multi-source work.

## Review Package

| Required item | Evidence |
| --- | --- |
| Completion Report | ET-015-REPORT |
| Boundary Compliance Report | ET-015-BOUNDARY-001 |
| New implementation | `war_pro/evidence/models.py`, `war_pro/evidence/generator.py` |
| Contract | `schemas/evidence/evidence_package.schema.json` |
| Architecture Impact | None |
| ADR | No ADR change required; ADR-0007 is consumed as accepted boundary |
| Open issues | DEV-001 remains non-blocking; end-to-end morning-brief capability remains a separate MVP blocker |
| Self Review | ET-015-REPORT |
| Test Results | ET-015 5 passed; full regression 59 passed |

## Acceptance Criteria

- Only valid `GovernedSnapshot` input is accepted.
- Provenance contains Snapshot ID, Source, acquisition time, source-contract version, and content hash.
- Coverage and gaps are explicit, stable, and non-analytical.
- Input Snapshot and output Evidence Package are immutable.
- Repeated input yields the same Evidence Package.
- No forbidden module dependency or capability is introduced.

## Traceability

See ET-015-REPORT, ET-015-BOUNDARY-001, MVP-B2-SCOPE-001, ADR-0007, and the ET-015 trace extension in GOV-001.

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-07-19 | Initial IR-010 submission. |

