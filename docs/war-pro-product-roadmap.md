# WAR Pro — Product Roadmap

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | ROADMAP-001 |
| Version | 1.0 |
| Status | Planning only — no implementation authorization |
| Owner | Chief Product Architect / Chief Software Architect |
| Related baseline | WAR Pro v1.0 Product Baseline (Frozen) |

## Purpose

Place approved future product themes into a staged roadmap without altering the v1.0 Architecture or adding any capability to the frozen v1.0 scope.

## Scope

This document plans v1.1, v1.2, and v2.0 only. It is not a requirement, Engineering Task, Implementation Review, ADR, or authorization.

## Normative Statements

1. A Roadmap item SHALL not enter v1.0 unless it directly resolves a currently accepted v1.0 release blocker through a separate Product Owner decision.
2. Every future item SHALL undergo product definition, architecture/design review, authorization, implementation review, and release validation before delivery.
3. Recommendation capability SHALL remain decision-support only and require explicit risk, suitability, and governance review before implementation.

## Informative Notes

Version placement indicates suggested dependency order, not a delivery promise. Each release may be split further after product validation.

## Release Themes

| Version | Theme | Product outcome |
| --- | --- | --- |
| v1.1 | Broader governed research inputs | Users can inspect more attributable sources and historical context without automated investment judgment. |
| v1.2 | Interpretable research workspace | Users can combine governed data, Knowledge, personal holdings, risk context, and controlled AI assistance. |
| v2.0 | Validated decision-support platform | Users can test strategies and receive guarded, explainable decision-support workflows. |

## Capability Roadmap

| Capability | Product purpose | Architecture position | Dependencies | Suggested future work-package split | Priority | Version |
| --- | --- | --- | --- | --- | --- | --- |
| Knowledge Layer | Provide curated, cited investment-framework material | Independent Knowledge → future Research | Source curation, citation/version policy | Knowledge contracts; curated records; reference validation | High | v1.1 |
| Multi-source | Expand beyond one official source without hidden substitution | Data source adapters → governed Snapshot | Source approval; source contracts; provenance policy | Source selection; adapter per source; merged Snapshot design | High | v1.1 |
| Macro Data | Add attributable macro context | Data → Evidence / Research | Multi-source; official macro source approval | Macro source contract; adapter; freshness policy | High | v1.1 |
| News | Add attributable event context | Data/Content boundary → Evidence | Source licensing; source reliability policy | News source approval; normalized event records; freshness handling | Medium | v1.1 |
| Historical Analysis | Enable factual time-series inspection | Data analytics / future Research input | Historical retention; multi-source where needed | Historical storage design; query contract; integrity checks | Medium | v1.1 |
| Scheduler | Deliver approved manual flow on a defined schedule | Orchestration / Presentation trigger | Stable report lifecycle; observability | Schedule policy; job boundary; failure notification design | Low | v1.1 |
| AI Analysis | Assist with explicitly sourced interpretation | Research Layer | Evidence + Knowledge; AI disclosure/evaluation policy | Analysis contract; grounded-output controls; evaluation suite | High | v1.2 |
| Five Wisdom Engine | Apply five distinct frameworks transparently | Research / Review Layer | Knowledge Layer; AI Analysis; disclosure boundary | Lens inputs; independent reviews; consensus/disagreement presentation | High | v1.2 |
| Scoring | Compare governed opportunities consistently | Quant / Research Layer | Historical Analysis; validated factor specification | Score definition; factor provenance; calibration tests | Medium | v1.2 |
| Portfolio | Relate research to user-held positions | Portfolio Layer | Secure user inputs; risk model | Portfolio contract; holdings import; exposure view | Medium | v1.2 |
| Risk Control | Surface concentration, drawdown, and scenario limits | Risk Layer | Portfolio; Historical Analysis; factor policy | Risk metric definition; scenario contract; disclosure tests | High | v1.2 |
| API | Provide controlled programmatic access | API boundary | Stable public contracts; authorization design | API contract; auth model; error/rate-limit policy | Medium | v1.2 |
| Web UI | Make research usable without technical steps | Presentation / Web client | API or approved local presentation boundary | User flows; read-only views; accessibility and privacy tests | Medium | v1.2 |
| Dashboard | Offer trend, portfolio, and research overview | Presentation / Dashboard | Historical Analysis; API; Portfolio | Dashboard data contract; widgets; observability | Medium | v1.2 |
| LINE Bot | Send opted-in concise alerts/queries | Channel adapter | API; scheduler/notification policy; consent | Bot contract; opt-in/opt-out; message templates | Low | v1.2 |
| Decision Engine | Produce explainable decision-support records | Decision Layer | AI Analysis; Five Wisdom; Scoring; Risk Control | Decision record contract; evidence threshold; uncertainty policy | High | v2.0 |
| Recommendation Engine | Present guarded possible actions, not guarantees | Decision-support Presentation | Decision Engine; Risk Control; suitability review | Recommendation policy; explanation; safety/approval gates | Low | v2.0 |
| Backtesting | Evaluate defined strategies against historical data | Strategy / Analytics Layer | Historical Analysis; Scoring; retention quality | Backtest contract; bias controls; performance metrics | High | v2.0 |
| Strategy Library | Store validated, versioned strategy definitions | Strategy Layer | Backtesting; governance/version policy | Strategy metadata; versioning; approval and deprecation | Medium | v2.0 |
| Agent Collaboration | Coordinate specialized research agents | Agent Orchestration | Stable Research/Decision contracts; observability | Agent roles; handoff contract; audit trail; failure containment | Low | v2.0 |

## Dependencies and Ordering

```text
v1.1: Knowledge + Multi-source + Macro/News + Historical
          ↓
v1.2: AI Analysis + Five Wisdom + Scoring + Portfolio/Risk + Product Interfaces
          ↓
v2.0: Decision Support + Backtesting + Strategy Library + Agent Collaboration
```

Scheduler, API, Web UI, Dashboard, and LINE Bot are delivery channels or interfaces. They must consume stable contracts and must not bypass Data, Evidence, Research, or Decision governance.

## Constraints

- No Roadmap item is authorized by its presence here.
- v1.0 remains frozen and does not absorb these items.
- The Roadmap does not authorize recommendation, automated trading, or financial advice.

## Acceptance Criteria

- Every requested capability appears once with purpose, Architecture position, dependencies, work-package split, priority, and version.
- Dependencies are ordered before dependent capability delivery.
- No v1.0 scope expansion is implied.

## Traceability

References MVP-DEF-001, RC-VAL-001, REL-READY-001, and ARC-CONS-001.

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-07-19 | Initial post-v1.0 Roadmap planning. |
