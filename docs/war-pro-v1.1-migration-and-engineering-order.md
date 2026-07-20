# WAR Pro v1.1 - Migration Plan and Recommended Engineering Order

## Document Metadata

| Field | Value |
|---|---|
| Document ID | V11-MIGRATION-ORDER-001 |
| Version | 0.1 |
| Status | Planning baseline - no implementation authorization |
| Owner | Technical Roadmap Owner |

## Purpose

Set a safe, dependency-aware v1.1 planning order while preserving WAR Pro v1.0 operation.

## Migration Plan

| Phase | Outcome | Compatibility control |
|---|---|---|
| A. Contracts and source policy | Knowledge contract, source registry policy, domain glossary. | Additive documents only; v1.0 untouched. |
| B. Read-only knowledge foundation | Versioned curated Knowledge retrieval design and validation. | No v1.0 runtime dependency. |
| C. Source-domain pilots | One approved historical, macro, and/or news adapter at a time. | Each source retains its own Snapshot/provenance. |
| D. Cross-source readiness | Explicit aggregation and freshness policy only if product need is proven. | No silent merge or source substitution. |
| E. Scheduled delivery readiness | Scheduler design after stable manual flows and observability evidence. | Scheduler triggers approved interfaces only. |

## Dependency and Parallelization

| Work area | Prerequisites | Parallelizable with | Must wait for |
|---|---|---|---|
| Knowledge Contract | glossary and citation/version policy | Source Registry policy | Knowledge Repository design |
| Knowledge Repository design | Knowledge Contract | Historical/Macro/News source policy | Knowledge implementation authorization |
| Source Registry policy | source approval and terms policy | Knowledge Contract | Source Adapter design |
| Historical Adapter design | Source Registry and historical source selection | Macro or News Adapter design | Any scheduler design |
| Macro Adapter design | Source Registry and macro source selection | Historical or News Adapter design | Any scheduler design |
| News Adapter design | Source Registry and news licensing/freshness policy | Historical or Macro Adapter design | Any scheduler design |
| Multi-source aggregation design | At least two stable source-domain contracts | Knowledge Repository design | Adapter validation evidence |
| Scheduler design | stable manual lifecycle, observability, failure policy | none recommended initially | all selected manual flows stable |

## Recommended Work Packages (Not Engineering Tasks)

These are planning labels only. They do not create ETs or authorize implementation.

| Priority | Work package | Product purpose | Depends on |
|---|---|---|---|
| High | WP-V11-001 Knowledge Contract & Curation Policy | Establish what can be trusted as Knowledge. | Existing glossary/version governance. |
| High | WP-V11-002 Source Registry & Source Approval Policy | Make multi-source provenance explicit. | Data source policy. |
| High | WP-V11-003 Knowledge Repository Design Review | Define read-only, versioned retrieval. | WP-V11-001. |
| Medium | WP-V11-004 Historical Source Pilot Design | Add factual time context. | WP-V11-002. |
| Medium | WP-V11-005 Macro Source Pilot Design | Add attributable macro context. | WP-V11-002. |
| Medium | WP-V11-006 News Source Pilot Design | Add licensed, attributable event context. | WP-V11-002. |
| Medium | WP-V11-007 Multi-source Aggregation Design | Decide whether and how multiple Snapshots may be viewed together. | At least two source pilots. |
| Low | WP-V11-008 Scheduler Design Review | Automate only an already-stable manual workflow. | Manual flow evidence and observability. |

## Last-to-Complete Rule

Scheduler is deliberately last. It magnifies failures, freshness errors, and licensing mistakes; it must not be used to discover unresolved data or contract problems.

## Constraints

No work package is an ET or implementation authorization. v1.0 remains frozen. No AI, Decision, Recommendation, Five Wisdom, or Scoring is included.

## Acceptance Criteria

- The order clearly identifies prerequisites, parallel work, and final work.
- No planned component requires a v1.0 breaking change.
- Scheduler is not planned before stable manual flows.

## Traceability

References V11-ARCH-CHARTER-001, V11-KNOWLEDGE-SPEC-001, ROADMAP-001, and ADR-0004.

## Revision History

| Version | Date | Change |
|---|---|---|
| 0.1 | 2026-07-19 | Initial migration and planning order. |
