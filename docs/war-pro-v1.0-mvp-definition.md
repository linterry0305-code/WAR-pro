# WAR Pro v1.0 — MVP Definition

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | MVP-DEF-001 |
| Version | 1.0-baseline |
| Status | Approved — Product Owner v1.0 Baseline |
| Owner | Product Owner / Chief Product Architect |
| Related document | PCA-001, DOC-000 |
| Classification | Internal product definition |

## Purpose

Define the minimum user outcome that WAR Pro v1.0 must deliver before release readiness can be reassessed.

## Scope

This is a one-page product-definition gate. It does not authorize ET-014, create an Engineering Task or Implementation Review, alter Architecture, add a feature requirement, or change the Roadmap.

## Normative Statements

1. MVP success SHALL be evaluated against the first user's completed daily workflow, not against implementation quantity.
2. A v1.0 release SHALL provide a reproducible morning brief using governed inputs and traceable output.
3. The user SHALL remain the final investment decision-maker.

## Informative Notes

This document uses the existing DOC-000 focus on Taiwan-market and ETF-focused personal research. It intentionally leaves source licensing and execution timing as open product decisions until confirmed.

## 1. First User

### Proposed definition

A Taiwan-market and ETF-focused personal investor who needs a concise pre-market research view, wants to understand uncertainty and evidence, and retains final responsibility for investment decisions.

### Product test

Can this person use WAR Pro without reading raw JSON, source code, or governance documents?

## 2. Daily Job to Be Done

Before the Taiwan market opens, the user needs to answer within roughly five minutes:

1. What happened in relevant global and Taiwan market context?
2. Which governed sources and data snapshot support the analysis?
3. What evidence supports or challenges the current research view?
4. What is unknown, missing, or uncertain?
5. What research context should the user consider before making their own decision?

## 3. Minimum Success Standard

WAR Pro v1.0 succeeds only if it can produce one repeatable, human-readable morning brief that:

- identifies the as-of time, governed data snapshot, and source status;
- clearly separates fact, evidence, inference, hypothesis, and user decision context;
- presents material supporting and opposing evidence;
- exposes data gaps, confidence limits, and unavailable information;
- is readable in about five minutes;
- does not execute trades, guarantee returns, or hide uncertainty.

## 4. Complete Five-minute Morning Brief Flow

```text
Governed current data snapshot
        ↓
Read-only Evidence Package with provenance
        ↓
Research using independent approved Knowledge
        ↓
Review / decision context
        ↓
Human-readable morning brief
        ↓
User retains final decision
```

### Minimum flow rules

- Every material output must trace back to governed evidence or be labelled as inference, assumption, hypothesis, or unknown.
- Evidence must not write back to Data.
- Knowledge must remain independent from Evidence until Research consumes both.
- Failure to obtain required governed inputs must produce an explicit unavailable or incomplete result, not an invented brief.

## v1.0 Product Baseline Freeze Rule

### Normative rule

Any proposed WAR Pro v1.0 requirement SHALL directly address one of the MVP blocking capabilities currently identified in PCA-001, or it SHALL be excluded from v1.0.

### Decision rule

- A proposal that directly enables governed production data acquisition, executable read-only Evidence Integration, or the governed end-to-end morning brief flow may be evaluated against the frozen v1.0 baseline.
- A proposal that does not directly address one of those blockers is a Future Enhancement and SHALL be considered only for v1.1 or a later product baseline.
- New end-to-end validation, user testing, or other evidence may trigger a new Release Readiness Assessment and update the identified blockers through Product Owner review.
- Engineering Task count, ADR count, and document volume SHALL NOT justify a v1.0 scope change.

### Informative note

This rule prevents feature ideas from entering v1.0 merely because they are useful or technically attractive. It does not prevent evidence-based reassessment of genuine release blockers.
## Engineering-to-Product Alignment Rule

### Normative rule

Each future WAR Pro v1.0 Engineering Task SHALL map to one identified MVP blocking capability and state the release risk it is intended to remove. A task that cannot make this mapping SHALL not enter v1.0.

### Informative note

This rule does not require one task to solve every technical detail of a blocker. It prevents technical module expansion from becoming the purpose of v1.0 work.
## Current Evidence Status

### Fact

- Data Foundation and observability capabilities are complete through ET-012.
- ET-013/ADR-0007 are pending design review and do not yet provide executable Evidence Integration.
- No approved end-to-end morning brief flow has been demonstrated in the governed implementation path.

### Inference

The proposed MVP definition supports the Hold recommendation in PCA-001 until an end-to-end user flow can be demonstrated.

### Open Questions

- Is a user-initiated morning brief acceptable for v1.0, or must v1.0 run on a fixed daily schedule?
- Which production-licensed data sources are the minimum required inputs?
- Which user-visible format is the v1.0 brief: Markdown, HTML, or another approved format?

## Constraints

- This definition must not be used to infer ET-014 authorization.
- Future dashboards, portfolio management, backtesting, automated execution, and optional analytics are outside this MVP definition.
- Any change to the first user or daily job requires Product Owner confirmation before release readiness is reassessed.

## Acceptance Criteria

- The first user, daily job, minimum success standard, and complete flow are understandable without technical context.
- The definition makes it possible to decide whether Evidence Integration is actually necessary for the MVP user journey.
- The document creates no engineering authorization or roadmap change.

## Traceability

| Source | Definition use |
| --- | --- |
| DOC-000 | Product outcome, success measures, Taiwan/ETF focus, and non-goals |
| DOC-001 | Layered flow and Evidence/Knowledge independence |
| PCA-001 | Current Release Hold evidence and currently identified blockers |

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 0.1-proposed | 2026-07-19 | Initial one-page MVP Definition for Product Owner confirmation. |
| 0.2-approved | 2026-07-19 | Approved by Product Convergence Review; awaiting Product Owner confirmation. |
| 1.0-baseline | 2026-07-19 | Product Owner accepted MVP definition and currently identified release blockers as the v1.0 product baseline. |
| 1.1-baseline | 2026-07-19 | Added Product Owner-approved v1.0 scope-freeze rule. |
| 1.2-baseline | 2026-07-19 | Added Product Owner-approved engineering-to-MVP-blocker alignment rule. |
