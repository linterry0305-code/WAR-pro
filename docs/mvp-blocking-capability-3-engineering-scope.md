# WAR Pro v1.0 — MVP Blocking Capability #3 Engineering Scope

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | MVP-B3-SCOPE-001 |
| Version | 1.0 |
| Status | Engineering authorization preparation — not authorized for implementation |
| Owner | Chief Software Architect |
| Related product baseline | MVP-DEF-001 |
| Related MVP blocker | #3 — Governed End-to-End Five-Minute Morning Report |
| Allowed inputs | ET-014 `GovernedSnapshot`; ET-015 `EvidencePackage` |
| Related architecture | Read → Render boundary only |

## Purpose

Define the minimum engineering scope required for the first user to read a governed, human-readable, five-minute morning report built only from an existing Snapshot and Evidence Package. This report is a factual rendering artifact, not an analysis, recommendation, or decision product.

## Scope

This is an authorization-preparation document only. It does not create an Engineering Task or Implementation Review, and it does not create a renderer, report contract, template, UI, API, database, scheduler, or any executable artifact.

## Informative Notes

"Five-minute" is a usability target: the report should be concise enough to scan before the market session. It is not permission to automatically summarize, infer, prioritize, score, or omit known gaps. When an input does not contain a required section, the report must state that it is unavailable.

## First-user Morning Report Need

The first user needs one trustworthy screen or document that answers:

1. What exact governed Snapshot is being shown?
2. When was it acquired, which source produced it, and did it pass validation?
3. What factual market content exists in the Snapshot?
4. What factual Evidence coverage is available from that Snapshot?
5. What data is missing, unsupported, or intentionally excluded?
6. Is a Candidate List present in the supplied Snapshot, or unavailable?

The user does not need an AI opinion, five-investor discussion, ranking, target price, or action recommendation to complete this MVP step.

## Morning Report Responsibility Boundary

| Component | Minimum responsibility | Explicit boundary |
| --- | --- | --- |
| Governed Snapshot | Provides source identity, acquisition/as-of time, content hash, validation state, and raw factual records | Is not changed, filtered, ranked, or revalidated. |
| Evidence Package | Provides immutable Evidence items, coverage declaration, gap declaration, and contract version | Is not changed, interpreted, or supplemented. |
| Future Morning Report Renderer | Reads the two approved inputs and renders their declared facts in a fixed structure | Does not analyse, infer, summarize, score, recommend, retrieve, validate, or persist. |
| Future user | Reads the report and keeps investment judgment | Is not given a system-generated recommendation. |

## Input Definition

### Required Snapshot facts

The renderer SHALL read and display, without alteration:

- Source ID and source name.
- Registered endpoint or source provenance reference when supplied in the Snapshot record.
- Snapshot ID.
- Acquisition/as-of time (the existing ET-014 retrieval time).
- Content hash.
- Snapshot status and supplied Validation overall status/version.
- Factual market data records exactly as supplied, subject only to stable formatting for display.

### Required Evidence facts

The renderer SHALL read and display, without alteration:

- Evidence Package ID and contract version.
- Evidence item provenance: Snapshot ID, Source, acquisition time, source-contract version, content hash, record ID, and record type.
- Coverage `covered` and `not_covered` declarations.
- Gap declarations including their codes and descriptions.

### Candidate List rule

A Candidate List MAY be rendered only when an input Snapshot contains a record explicitly identified as an already-existing candidate list. The renderer SHALL preserve source order and labels. It SHALL not create, filter, rank, score, or infer candidates. If no such record exists, it SHALL render `Candidate List: unavailable in this Snapshot`.

## Output Definition

The future output SHALL be one stable, human-readable Morning Report artifact with this fixed section order:

1. Report identity: report contract version and Snapshot ID.
2. Source Information: source, endpoint/provenance, acquisition/as-of time, content hash, and validation status.
3. Market Overview: factual Snapshot records only, with no interpretation.
4. Evidence Coverage: Evidence Package ID, contract version, covered and not-covered declarations.
5. Gaps and Limitations: all supplied Evidence gaps and unavailable inputs.
6. Candidate List: supplied only when explicitly present; otherwise explicit unavailability.

The output must not add a generated-current timestamp. Its displayed timestamp SHALL be the supplied Snapshot acquisition time, so the same input yields the same report.

## Normative Statements

1. A Morning Report SHALL accept only a Snapshot with validation status `valid` and an Evidence Package that references the same Snapshot ID, source ID, and content hash.
2. The renderer SHALL fail closed when input provenance does not match, an input is invalid, or a required factual field is absent; it SHALL render an explicit unavailable/error state rather than repair or infer content.
3. The renderer SHALL be deterministic: identical Snapshot and Evidence Package input SHALL produce byte-identical output under the same report contract version.
4. Rendering SHALL preserve input ordering where an input has defined order; otherwise it SHALL use an explicitly documented stable order.
5. Every displayed fact SHALL be traceable to one of the two supplied inputs.
6. The renderer SHALL show Coverage and Gap declarations even when this makes the report less positive or less complete.
7. The renderer SHALL not modify Snapshot, Evidence, Knowledge, Data, Validation, Compatibility, Classification, Summary, or any source system.
8. The renderer SHALL not perform AI analysis, five-investor analysis, decision-making, recommendation, scoring, ranking, prompt construction, auto-summary, scheduling, background work, UI, API, database, multi-source aggregation, cache, or write-back.

## Explicit v1.0 Exclusions

- AI/LLM calls, natural-language interpretation, sentiment, prediction, or generated explanations.
- WUZHI views, Knowledge use, committee output, Decision Engine, trading recommendation, price target, or portfolio action.
- Selection, ranking, filtering, scoring, or invention of a Candidate List.
- Data acquisition, validation, retry, source fallback, Evidence regeneration, mutation, or persistence.
- Scheduler, notification, background job, UI, dashboard, API, database, cache, multi-source join, or export workflow.

## Acceptance Criteria

- Valid matching Snapshot and Evidence inputs render all six fixed report sections.
- Every displayed item can be traced to Snapshot or Evidence data.
- Coverage, gaps, unavailable sections, and invalid/mismatched input are visible rather than inferred away.
- Candidate List is rendered only when it already exists in the Snapshot; otherwise a fixed unavailable declaration is rendered.
- Repeated rendering produces byte-identical output for identical inputs.
- Input Snapshot and Evidence Package remain unchanged after rendering.
- Focused tests cover input matching, provenance, fixed ordering, coverage/gaps, candidate-list absence/presence, immutability, determinism, and prohibited-content absence.
- Full regression and an implementation review pass.

## Definition of Done

MVP Blocking Capability #3 is resolved only when an acceptance demonstration shows that:

1. A first user provides or selects an already governed valid Snapshot and its matching Evidence Package without preparing raw JSON or source code.
2. The system renders a concise, human-readable report in the fixed section order.
3. The report identifies source, time, validation state, Snapshot ID, content hash, and report/Evidence contract versions.
4. Market Overview contains only supplied factual records.
5. Evidence Coverage and all declared Gaps are visible.
6. Candidate List is either an unchanged supplied input list or explicitly unavailable.
7. Invalid or mismatched inputs fail closed with an explicit report state.
8. Repeated rendering of the same inputs produces exactly the same artifact.
9. The renderer changes neither input and introduces none of the excluded capabilities.
10. Focused tests, full regression, and implementation review confirm the boundary.

## Constraints

- This document does not authorize implementation.
- No existing ET, ADR, Architecture, Snapshot, Evidence Package, or Data Foundation artifact is modified.
- Any future implementation must map only to MVP Blocking Capability #3; any content beyond factual read-and-render is out of WAR Pro v1.0 scope.

## Traceability

| Source | Use in this scope |
| --- | --- |
| MVP-DEF-001 | First-user five-minute morning-report outcome and v1.0 scope freeze. |
| MVP-BCR-001 | Blocking Capability #3 release risk. |
| ET-014 / GovernedSnapshot | Sole source of Snapshot facts and source-status data. |
| ET-015 / EvidencePackage | Sole source of evidence coverage and gap facts. |
| MVP-B2-SCOPE-001 | Read-only, provenance, and no-inference Evidence principles. |

## Recommendation

**A new, separately authorized Engineering Task is required.**

No existing component renders the two governed inputs into the fixed, deterministic, human-readable report described above. The future task must be limited to a pure read-and-render contract and must not absorb any excluded analysis, Recommendation, UI, scheduling, or data-management capability.

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-07-19 | Initial engineering-scope definition for MVP Blocking Capability #3. |
