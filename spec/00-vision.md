# DOC-000 ??WAR Pro Vision

## Document Metadata

| Field | Value |
|---|---|
| Document ID | DOC-000 |
| Version | 1.0.0 |
| Status | Approved — baseline retained; deferred scope remains explicit |
| Owner | Product Owner |
| Approver | Product Owner |
| Effective date | TBD |
| Last updated | 2026-07-18 |
| Classification | Internal |
| Related documents | DOC-001, DOC-002 |

## Purpose

WAR Pro (Wisdom Analysis & Research Professional) is an evidence-driven investment research platform for Taiwan-market and ETF-focused personal research. It helps the user understand market conditions, research assets, identify uncertainty, and retain an auditable research history. It is not a price-prediction or guaranteed-profit system.

## Vision

Provide a daily investment research workflow in which every material conclusion can be traced to verified evidence and approved knowledge, while the user retains final investment responsibility.

## Mission

Reduce information noise and improve the consistency, transparency, and reviewability of investment research.

## Scope

The first product outcome is a morning investment brief generated from governed data, evidence, knowledge, research, review, decision, and presentation layers.

Initial focus:

- Taiwan equities and ETFs.
- Global market context relevant to Taiwan markets.
- Evidence-first research and the WUZHI Review Committee.
- Human-readable, traceable research outputs.

## Non-goals

WAR Pro shall not:

- Guarantee returns or predict prices with certainty.
- Place trades or automate transactions.
- Present simulated investor viewpoints as the actual opinions of real people.
- Treat unverified rumours, social posts, or generated text as facts.
- Replace the user's investment judgment.

## Informative Notes

WAR Pro may later support other presentation formats or research domains, but those possibilities do not expand the approved v1 Foundation scope.

## Success Measures

The initial release is successful when it can produce a reproducible morning brief that:

1. identifies its data snapshot and source status;
2. distinguishes facts, evidence, inference, hypothesis, and decision;
3. exposes material supporting and opposing evidence;
4. shows data gaps and confidence limits; and
5. is readable in approximately five minutes.

## Normative Statements

- **REQ-00001** ??WAR Pro shall operate as a research assistant and shall not represent its output as personalised financial advice or a guarantee of performance.
- **REQ-00002** ??The user shall remain responsible for all investment decisions.
- **REQ-00003** ??Every material conclusion shall be traceable to governed evidence and approved knowledge, or be explicitly labelled as an assumption, inference, hypothesis, or unknown.
- **REQ-00004** ??The initial product scope shall prioritise the morning investment brief before dashboards, portfolio management, backtesting, mobile applications, or automated trading.

## Constraints

- Product scope expansion requires a specification update and approval before implementation.
- Investment data licensing and source terms must be checked before a source is used in production.
- The five-investor committee is a framework-based review mechanism, not impersonation or attribution of current views to real persons.

## Acceptance Criteria

- Vision, scope, non-goals, success measures, and product boundaries are explicit.
- All normative statements have stable Requirement IDs.
- DOC-001 and DOC-002 can reference this document without duplicating its product intent.

## Traceability

| Requirement | Downstream specification |
|---|---|
| REQ-00001 | DOC-001 禮3, DOC-105 |
| REQ-00002 | DOC-001 禮3, DOC-105 |
| REQ-00003 | DOC-001 禮6, DOC-103, DOC-104, DOC-105 |
| REQ-00004 | DOC-001 禮4, DOC-105 |

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0-draft | 2026-07-18 | Initial formal vision baseline. |



