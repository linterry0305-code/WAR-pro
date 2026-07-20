# Review Package Standard

## Document Metadata

| Field | Value |
|---|---|
| Document ID | GOV-006 |
| Version | 1.0.0 |
| Status | Approved |
| Owner | Chief Architect |
| Approver | Product Owner |
| Effective date | 2026-07-19 |
| Related documents | ADR-0003, GOV-005, DOC-002 |

## Purpose and Scope

Define the mandatory submission package for significant AR, DR, and IR reviews.

## Normative Package Contents

Every significant review submission shall include:

1. Completion Report;
2. Updated Documents;
3. Architecture Impact statement, including `None` when applicable;
4. ADR reference or explicit `No ADR required`;
5. Open Issues;
6. Self Review; and
7. Authorization Request stating the next requested action.

Starting with DR-002, design artifacts in a Design Review package shall also state: Design Decision, Alternatives Considered, and Impact Analysis.

## Informative Notes

The package may additionally include diagrams, prototypes, test reports, benchmarks, threat models, or migration notes when appropriate to the review level.

## Constraints

An incomplete Review Package may be reviewed for feedback but shall not receive final authorisation.

## Acceptance Criteria

- Review submissions contain all mandatory contents.
- Review level and requested authorisation are explicit.

## Traceability

Implements REQ-00039 and REQ-00045; supports REQ-00020 through REQ-00022.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-19 | Initial review-package standard. |
| 1.1.0 | 2026-07-19 | Added Design Traceability fields effective DR-002. |

