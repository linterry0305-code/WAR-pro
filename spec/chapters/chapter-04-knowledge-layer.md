# DOC-104 ??Chapter 04: Knowledge Layer

## Document Metadata

| Field | Value |
|---|---|
| Document ID | DOC-104 |
| Version | 1.0.0 |
| Status | Approved — baseline retained; deferred scope remains explicit |
| Owner | Chief Architect |
| Approver | Product Owner |
| Last updated | 2026-07-18 |
| Related documents | DOC-000, DOC-001, DOC-002, DOC-005 |

## Purpose and Scope

The Knowledge Layer stores reviewed, cited, versioned investment knowledge for later Research and Review. It provides context and methodology, not market facts or investment decisions.

## Normative Requirements

- **REQ-04001** ??Every Knowledge object shall contain a unique ID, title, category, principle, version, status, effective date, and one or more verifiable KnowledgeReferences.
- **REQ-04002** ??Knowledge without verifiable references shall not enter the approved Knowledge Repository.
- **REQ-04003** ??Knowledge references shall identify source type and enough locator information for independent verification where practical.
- **REQ-04004** ??Knowledge shall be categorised and versioned; superseded versions shall remain available for historical reproducibility.
- **REQ-04005** ??Knowledge shall not store Data, Evidence, generated market facts, or Decisions.
- **REQ-04006** ??Knowledge shall remain independent of Evidence; it may share governance metadata and source/attribution conventions only.
- **REQ-04007** ??WUZHI materials shall be represented as framework-based analytical lenses and must disclose that outputs are system-generated applications of principles, not statements by the named investors.
- **REQ-04008** ??Downstream layers may read approved Knowledge but shall not modify it.

## Informative Notes

Potential categories include value investing, quality investing, macroeconomics, valuation, accounting, ETF analysis, risk management, behavioural finance, and market structure. The current reference files are candidate inputs, not automatically approved Knowledge objects.

## Constraints

- Copyright, quotation limits, and source attribution rules must be respected when adding content.
- Knowledge source-quality ranking details are `TBD`; no hierarchy is to be implemented until approved.
- This document does not authorise a vector store, LLM prompt, schema, or review-agent implementation.

## Acceptance Criteria

- Knowledge and its citations are indivisible for approval purposes.
- WUZHI disclosure boundaries are explicit.
- Evidence-to-Knowledge dependency is prohibited without ADR.

## Traceability

Implements REQ-04001..04008; maps to OBJ-04001..04002.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0-draft | 2026-07-18 | Initial Knowledge Layer specification. |

