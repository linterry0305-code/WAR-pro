# Knowledge Layer Contract

## Document Metadata

| Field | Value |
|---|---|
| Document ID | KNO-001 |
| Version | 1.0.0 |
| Status | Approved — baseline retained; deferred scope remains explicit |
| Owner | Knowledge Layer |
| Approver | Product Owner |
| Last updated | 2026-07-19 |
| Related documents | DOC-104, DOC-005, ET-004 |

## Purpose and Scope

Define the logical contract for governed investment knowledge. It defines Knowledge and KnowledgeReference objects conceptually; it does not authorise a repository, vector store, prompt, or executable retrieval system.

## Normative Contract

### Inputs

Knowledge candidates may originate from cited books, official publications, academic work, primary investor writings, or other verifiable materials that comply with applicable rights and attribution requirements.

### Outputs

| Output | Minimum logical attributes |
|---|---|
| Knowledge | ID, title, category, principle, explanation, version, status, effective date, reference list |
| KnowledgeReference | ID, source type, title, author or organisation where known, locator, verification status, attribution notes |

### Approval Rules

- Knowledge without one or more verifiable KnowledgeReferences shall not be approved.
- Knowledge shall be read-only to downstream consumers.
- Knowledge shall not contain market facts, Evidence, generated market claims, or Decisions.
- Superseded Knowledge shall remain available with status and version history for reproducibility.

## Informative Notes

Potential categories include value investing, quality investing, macroeconomics, valuation, accounting, ETF analysis, risk management, behavioural finance, and market structure. Concrete citation format, source-quality values, and retrieval design are `TBD`.

## Constraints

- No Knowledge may be represented as the current view of an identified real person without a direct, dated source.
- No source text may be reproduced beyond applicable copyright limits.
- No concrete schema, vector store, LLM prompt, or review-agent implementation is authorised.

## Acceptance Criteria

- Knowledge and citation requirements are indivisible.
- Output boundaries preserve separation from Data, Evidence, and Decisions.
- All unselected source-quality and implementation details remain `TBD`.

## Traceability

Implements REQ-04001 through REQ-04005 and REQ-04008; maps to OBJ-04001 and OBJ-04002.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0-draft | 2026-07-19 | Initial logical Knowledge contract. |

