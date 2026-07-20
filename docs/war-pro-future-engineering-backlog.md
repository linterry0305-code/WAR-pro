# WAR Pro — Suggested Future Engineering Backlog

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | FUT-BACKLOG-001 |
| Version | 1.0 |
| Status | Planning only — no ET identifiers or authorization created |
| Owner | Chief Product Architect / Chief Software Architect |
| Related Roadmap | ROADMAP-001 |

## Purpose

Translate the Product Roadmap into small, reviewable future work packages without creating Engineering Tasks or changing the current project baseline.

## Scope

Each entry is a suggested future work package. It has no ET number, no implementation authority, and no approved schedule.

## Normative Statements

1. A future work package SHALL be authorized only after product and design review at the time it is proposed.
2. A package SHALL remain within one product capability and declare its downstream dependency impact.
3. No package below is part of WAR Pro v1.0.

## Informative Notes

Work-package names are descriptive placeholders, deliberately not ET identifiers.

## Suggested Backlog

| Suggested future work package | Capability | Intended output | Dependency | Priority | Suggested version |
| --- | --- | --- | --- | --- | --- |
| Curated Knowledge Contract | Knowledge Layer | Approved Knowledge record and citation contract | Source-citation policy | High | v1.1 |
| Approved Source Adapter Pattern | Multi-source | Reusable, governed source-adapter boundary | Source approval policy | High | v1.1 |
| Macro Source Integration Design | Macro Data | Official macro input design and contract | Adapter pattern | High | v1.1 |
| News Attribution Boundary | News | Licensed/attributed event input design | Source approval policy | Medium | v1.1 |
| Historical Dataset Governance | Historical Analysis | Retention, lineage, and time-series query design | Multi-source | Medium | v1.1 |
| Scheduled Delivery Design | Scheduler | Opt-in scheduling/failure boundary | Stable report lifecycle | Low | v1.1 |
| Grounded Analysis Contract | AI Analysis | Evidence/Knowledge-grounded analysis rules | Knowledge + Evidence | High | v1.2 |
| Five-Lens Review Contract | Five Wisdom Engine | Independent lens and disagreement format | Knowledge + AI Analysis | High | v1.2 |
| Explainable Score Specification | Scoring | Factor/provenance/calibration specification | Historical Analysis | Medium | v1.2 |
| Holdings and Exposure Contract | Portfolio | Private holdings and exposure model | Secure user-input policy | Medium | v1.2 |
| Risk Scenario Specification | Risk Control | Risk metrics and scenario disclosure | Portfolio + Historical | High | v1.2 |
| Public Research API Design | API | Versioned controlled-access API contract | Stable public contracts | Medium | v1.2 |
| Read-only Web Research View | Web UI | Nontechnical user research flow | API/local presentation decision | Medium | v1.2 |
| Research Dashboard Design | Dashboard | Governed dashboard data/view model | Historical + API | Medium | v1.2 |
| Consent-based LINE Channel | LINE Bot | Opt-in notification/query boundary | API + scheduler | Low | v1.2 |
| Explainable Decision Record | Decision Engine | Evidence-backed decision-support contract | AI + Five Wisdom + Score + Risk | High | v2.0 |
| Recommendation Guardrail Policy | Recommendation Engine | Suitability, disclosure, and approval controls | Decision + Risk | Low | v2.0 |
| Bias-controlled Backtest Contract | Backtesting | Reproducible strategy evaluation framework | Historical + Score | High | v2.0 |
| Strategy Definition Registry | Strategy Library | Versioned strategy metadata and lifecycle | Backtesting | Medium | v2.0 |
| Auditable Agent Handoff Design | Agent Collaboration | Agent roles, contracts, audit, and failure boundaries | Stable Research/Decision contracts | Low | v2.0 |

## Constraints

This backlog does not change Architecture, add a feature, create an ET, or authorize development.

## Acceptance Criteria

- Each requested future capability maps to one suggested, unnumbered work package.
- Each package has a stated dependency, priority, and suggested version.

## Traceability

References ROADMAP-001 and the v1.0 Frozen Product Baseline.

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-07-19 | Initial planning-only future backlog. |
