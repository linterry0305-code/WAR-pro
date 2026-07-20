# ET-004 — Knowledge Layer Specification Finalization

## Document Metadata

| Field | Value |
|---|---|
| Document ID | ET-004 |
| Version | 1.0.0-draft |
| Status | Closed ? Foundation & Governance completed |
| Owner | Lead Engineer |
| Approver | Product Owner |
| Effective date | 2026-07-19 |
| Related documents | GATE-001, DOC-104, KNO-001 to KNO-003 |

## Purpose and Scope

Formalise Knowledge object boundaries, citations, versioning, and WUZHI disclosure rules. This ET does not curate Knowledge content or implement a repository or committee.

## Normative Scope

ET-004 shall preserve the independence of Knowledge from Evidence and prohibit unsupported attribution to named investors.

## Informative Notes

The five existing `references/skill-*.md` files are left untouched. Their contents require future source verification and curation before becoming approved Knowledge.

## Inputs

| Input | Status |
|---|---|
| GATE-001 | Available |
| DOC-104 Knowledge Layer | Available |
| DOC-005 Object Catalog | Available |
| DOC-003 Glossary | Available |

## Outputs

Approved-for-review Knowledge contract, citation/versioning policy, and WUZHI disclosure boundary; no executable artefacts.

## Dependencies

- Gate 1 Approval Record.
- ET-000 governance baseline and ET-001 architecture baseline.
- No dependency on ET-003 Evidence Layer.

## Deliverables

| Deliverable | Location | Status |
|---|---|---|
| Knowledge Layer Contract | `spec/knowledge/knowledge-contract.md` | Complete draft |
| Reference and Versioning Policy | `spec/knowledge/knowledge-reference-versioning-policy.md` | Complete draft |
| WUZHI Disclosure Boundary | `spec/knowledge/wuzhi-disclosure-boundary.md` | Complete draft |
| Completion Report | `tasks/ET-004-completion-report.md` | Complete draft |

## Constraints

- No Knowledge repository, vector store, schema, database, API, prompt, review agent, production code, ET-005, or ET-006.
- No Evidence dependency or change to Architecture.
- No automatic promotion of reference files to approved Knowledge.

## Acceptance Criteria

1. Knowledge requires citations and versioning.
2. Knowledge, Data, Evidence, and Decisions remain separated.
3. WUZHI disclosure prevents impersonation and unsupported attribution.
4. No prohibited implementation artefact exists.

## Definition of Done

- All listed deliverables pass document-structure review.
- Evidence/Knowledge independence remains explicit.
- No ADR is required or any required ADR is approved.
- Deferred source ranking and curation work is marked `TBD`.

## Traceability

Implements REQ-04001 through REQ-04008.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0-draft | 2026-07-19 | Initial ET-004 task document. |
