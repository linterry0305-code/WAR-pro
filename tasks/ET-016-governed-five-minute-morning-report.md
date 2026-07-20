# ET-016 — Governed End-to-End Five-Minute Morning Report

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | ET-016 |
| Version | 1.0 |
| Status | Closed — IR-011 Approved |
| Owner | Chief Software Architect |
| Related MVP blocker | #3 — Governed End-to-End Five-Minute Morning Report |
| Allowed inputs | ET-014 `GovernedSnapshot`; ET-015 `EvidencePackage` |

## Purpose

Resolve MVP Blocking Capability #3 with a pure read-and-render Morning Report that exposes governed facts, coverage, gaps, and Candidate List availability without creating analysis or recommendation capability.

## Scope

ET-016 adds only `war_pro.presentation`, the Morning Report contract, focused tests, compliance documents, traceability, and IR-011 material.

## Normative Statements

1. The renderer SHALL read only a valid `GovernedSnapshot` and matching `EvidencePackage`.
2. The renderer SHALL fail closed when validation is invalid or provenance differs.
3. It SHALL render fixed factual sections: Source Information, Market Overview, Evidence Coverage, Gaps and Limitations, and Candidate List.
4. It SHALL generate deterministic output for identical inputs.
5. It SHALL not mutate inputs or create an excluded capability.

## Informative Notes

Market Overview renders the supplied factual record in canonical JSON rather than summarizing or interpreting it. Candidate List is shown only when the Snapshot record explicitly identifies itself as `candidate_list`.

## Constraints

No AI, WUZHI, Knowledge, Decision, recommendation, ranking, scoring, summary, scheduler, job, UI, API, database, multi-source, cache, write-back, ET-014, ET-015, Data Foundation, or ADR change is included.

## Acceptance Criteria

- Required report metadata, factual market content, Evidence coverage, gaps, and Candidate List state are present.
- Invalid/mismatched inputs fail closed.
- Snapshot and Evidence remain unchanged.
- Repeated matching inputs produce identical reports.
- Focused and full regression tests pass.

## Traceability

| Source | ET-016 response |
| --- | --- |
| MVP-B3-SCOPE-001 | Implements only the pure read-and-render Morning Report boundary. |
| ET-014 | Supplies governed Snapshot/source facts. |
| ET-015 | Supplies Evidence coverage and gaps. |
| MVP-DEF-001 | Provides the first-user human-readable morning artifact. |

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-07-19 | Initial ET-016 implementation record. |

