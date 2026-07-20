# DOC-002 ??WAR Pro Engineering Standards

## Document Metadata

| Field | Value |
|---|---|
| Document ID | DOC-002 |
| Version | 1.1.0 |
| Status | Approved — baseline retained; deferred scope remains explicit |
| Owner | Chief Architect |
| Approver | Product Owner |
| Effective date | TBD |
| Last updated | 2026-07-19 |
| Classification | Internal |
| Related documents | DOC-000, DOC-001, DOC-003 to DOC-105 |

## 1. Purpose

This document defines the mandatory engineering governance for WAR Pro specifications, Engineering Tasks (ET), implementation, tests, review, and release work.

## 2. Scope

These standards apply to every formal document, requirement, schema, implementation artefact, test, review, ADR, RFC, and release artefact in WAR Pro.

## 3. Normative Language

`shall` indicates a mandatory rule. `should` indicates a recommended practice. `may` indicates an allowed option. Informative examples are not requirements.

## 4. Specification-first Delivery

- **REQ-00005** ??No implementation shall begin without an approved requirement and an authorised ET.
- **REQ-00006** ??Requirements shall have stable identifiers and shall not be reassigned to a different meaning.
- **REQ-00007** ??Every formal artefact shall declare document metadata, purpose, scope, normative and informative content, constraints, acceptance criteria, traceability, and revision history where applicable.
- **REQ-00008** ??Missing requirements or source information shall be recorded as `TBD`, `Blocked`, or `Missing Specification`; implementers shall not infer them.

## 5. Traceability

- **REQ-00009** ??Each approved requirement shall map, when applicable, to specification, object, schema, implementation, test, and review entries.
- **REQ-00010** ??An implementation without a linked requirement and test shall not pass its Definition of Done.
- **REQ-00011** ??Material outputs shall record the versions of applicable source artefacts.

## 6. Change Governance

- **REQ-00012** ??Each standard shall have one authoritative definition and a version history.
- **REQ-00013** ??Changes to a baseline document shall undergo impact assessment before approval.
- **REQ-00014** ??Breaking changes shall require a major version and a migration plan.
- **REQ-00015** ??Removed standards or fields shall be deprecated before removal unless an approved emergency decision states otherwise.
- **REQ-00016** ??Architecture conflicts shall be proposed through an ADR; implementation work shall not directly alter the Master Architecture.

## 7. Document and Requirement Control

- **REQ-00017** ??Formal documents shall use unique Document IDs and version identifiers.
- **REQ-00018** ??Requirement identifiers shall use the approved ranges: `REQ-00xxx` Governance, `REQ-01xxx` Architecture, `REQ-02xxx` Data, `REQ-03xxx` Evidence, `REQ-04xxx` Knowledge, and `REQ-05xxx` Foundation Integration.
- **REQ-00019** ??Documents shall state whether text is Normative or Informative when ambiguity is possible.

## 8. Engineering Tasks and Definition of Done

- **REQ-00020** ??Every ET shall declare Inputs, Outputs, Dependencies, Deliverables, Acceptance Criteria, Definition of Done, Missing Specifications, ADR status, and Traceability entries.
- **REQ-00021** ??An ET with unresolved blocking Missing Specifications shall not be marked complete.
- **REQ-00022** ??ET completion requires objective acceptance evidence, review evidence, and the appropriate Stage Gate approval.

## 9. Stage Gates

| Gate | Name | Authorisation |
|---|---|---|
| Gate 0 | Architecture Baseline Approval | ET-000 and ET-001 preparation |
| Gate 1 | Governance and Architecture Foundation Approval | ET-002, ET-003, ET-004 specification work |
| Gate 2 | Foundation Contract Approval | Approved Object Catalog, Logical Contracts, Acceptance Criteria, and ET-005 specification work; Concrete Schemas remain prohibited until Gate 3 |
| Gate 3 | Implementation Authorization | Production implementation work |
| Gate 4 | Integration Approval | Release-candidate work |
| Gate 5 | Release Approval | Publication or deployment |

- **REQ-00023** ??Production code, databases, schemas, APIs, and frontend work are prohibited before Gate 3 approval.
- **REQ-00024** ??Work shall not cross an unapproved Stage Gate.

## 10. Data and AI Safety Boundaries

- **REQ-00025** ??Generated text shall not be treated as a fact without governed source support.
- **REQ-00026** ??Deterministic calculations and data transformations shall be separated from generated explanation or inference.
- **REQ-00027** ??When required evidence is missing, invalid, stale, or conflicting beyond specified tolerance, the relevant component shall disclose the limitation or stop rather than fabricate a conclusion.

## 10A. Review Maturity and Implementation Baseline

- **REQ-00033** ??The project shall complete Architecture Milestone A2 before business-logic implementation begins.
- **REQ-00034** ??Logical interfaces shall identify owner, consumer, inputs, outputs, error semantics, versioning, and security classification without choosing a transport or wire format.
- **REQ-00035** ??Logical data design shall remain technology-neutral until Gate 3 authorises Concrete Schema and physical design work.
- **REQ-00036** ??A2 shall define configuration, testing, logging, error handling, security, and build strategies before Gate 3 is requested.
- **REQ-00037** ??A2 shall preserve Data/Evidence/Knowledge ownership and Evidence/Knowledge independence.
- **REQ-00038** ??Gate 3 may be requested only after a Design Review of A2 is approved.
- **REQ-00039** ??Significant AR, DR, and IR submissions shall include the mandatory Review Package defined in GOV-006.
- **REQ-00040** ??Every cross-module interaction shall have an approved, technology-neutral logical interface contract before implementation.
- **REQ-00041** ??Each module design shall declare Responsibility, Boundary, Dependencies, and Interface.
- **REQ-00042** ??Module dependencies shall be explicit and directional and shall not bypass an approved layer boundary.
- **REQ-00043** ??Design Reviews shall record Change Impact; the preferred impact of a new module is changes to two or fewer existing modules, as a non-binding health indicator.
- **REQ-00044** ??DR-001 and later equivalent Design Review submissions shall include logical repository/package rules, interface catalog, module design cards, and Change Impact assessment.
- **REQ-00045** ??Starting with DR-002, design artifacts shall state Design Decision, Alternatives Considered, and Impact Analysis.
- **REQ-00046** ??Module design shall distinguish Allowed Dependencies and Forbidden Dependencies.
- **REQ-00047** ??Logical interfaces shall declare Stability Level: Stable, Evolving, or Experimental.
- **REQ-00048** ??A Gate 3 Implementation Baseline Review shall map all A2 design areas to approved technology-neutral artifacts before authorization is requested.
- **REQ-00049** ??ADRs shall declare lifecycle status as Proposed, Accepted, Superseded, or Deprecated; Accepted ADRs remain authoritative until explicitly changed.
- **REQ-00050** ??Logical interfaces shall declare version and compatibility policy before their production implementation is approved.
- **REQ-00051** ??A Breaking Change shall require major-version increment, consumer impact analysis, migration/deprecation plan, Design Review, and traceability update.
- **REQ-00052** ??Gate 3 authorization shall be requested through a separate review package with explicit entrance evidence and a narrow authorization boundary.
## 11. Constraints

- Detailed test thresholds, runtime, deployment target, database technology, API policy, and approver identities are `TBD` and remain blocked until a later approved specification.
- This document establishes governance only; it does not authorise production implementation.

## 12. Acceptance Criteria

- Standards define document control, requirement control, traceability, change governance, ET requirements, gates, and safety boundaries.
- Every normative statement is represented in DOC-004.
- No requirement contradicts DOC-000 or DOC-001.

## 13. Traceability

| Requirement range | Source | Downstream use |
|---|---|---|
| REQ-00005..00008 | 蝳? | ET-000, all ETs |
| REQ-00009..00011 | 蝳? | Traceability matrix and review |
| REQ-00012..00016 | 蝳? | Baseline change governance |
| REQ-00017..00019 | 蝳? | Formal documents and catalog |
| REQ-00020..00024 | 蝳??? | ET and Gate governance |
| REQ-00025..00027 | 蝳?0 | Data, Evidence, Knowledge, future Research |

## 14. Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0-draft | 2026-07-18 | Initial engineering governance baseline. |
| 1.1.0-draft | 2026-07-19 | Added A2 and AR/DR/IR governance via ADR-0003. |
| 1.2.0-draft | 2026-07-19 | Added Interface First and Change Impact governance via ADR-0004. |
| 1.3.0-draft | 2026-07-19 | Added Design Traceability, dependency direction, interface stability, and Gate 3 review governance via ADR-0005. |
| 1.4.0-draft | 2026-07-19 | Added ADR lifecycle, interface versioning, and Gate 3 authorization governance via ADR-0006. |




