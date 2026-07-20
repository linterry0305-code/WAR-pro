# DR-001 ??Module Design Cards

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | DR-001-C |
| Status | Approved |
| Owner | Chief Architect |
| Review type | Design Review |
| Related ADR | ADR-0003, ADR-0004 |
| Related requirements | REQ-00037, REQ-00041, REQ-00042, REQ-00044 |
| Classification | Internal project specification |

## Purpose

Give every logical module a concise, reviewable statement of Responsibility, Boundary, Dependencies, and Interface before implementation.

## Scope

These cards describe logical modules only. They do not authorize source-code packages, classes, databases, APIs, or executable agents.

## Normative statements

1. Every future module SHALL retain the four fields in its design card: Responsibility, Boundary, Dependencies, and Interface.
2. A module SHALL have one primary responsibility.
3. A module SHALL expose only the interfaces listed in the interface catalog unless an ADR changes the baseline.

## Module cards

### platform

- **Responsibility:** provide shared configuration, operational-event, error, logging, security-classification, and contract conventions.
- **Boundary:** does not interpret investment data or make domain decisions.
- **Dependencies:** none on domain modules; all modules may consume its shared contracts.
- **Interface:** IF-PLT-001, IF-PLT-002.

### data

- **Responsibility:** obtain, normalize, validate, timestamp, and preserve attributable source data.
- **Boundary:** does not derive investment evidence, select knowledge, or make decisions.
- **Dependencies:** platform and approved external-source boundaries only.
- **Interface:** IF-DAT-001.

### evidence

- **Responsibility:** transform approved logical Data into traceable, quality-assessed Evidence, including coverage and conflict state.
- **Boundary:** does not curate Knowledge or form research, review, or decision conclusions.
- **Dependencies:** platform and IF-DAT-001.
- **Interface:** IF-EVD-001.

### knowledge

- **Responsibility:** curate approved investment-framework knowledge, references, attribution, versions, and disclosure boundaries.
- **Boundary:** does not consume Evidence or make research, review, or decision conclusions.
- **Dependencies:** platform and approved reference-source boundaries only.
- **Interface:** IF-KNO-001.

### research

- **Responsibility:** form traceable research claims, hypotheses, and limitations from independent Evidence and Knowledge inputs.
- **Boundary:** does not issue final decisions or render reports.
- **Dependencies:** platform, IF-EVD-001, IF-KNO-001.
- **Interface:** IF-RES-001.

### review

- **Responsibility:** independently challenge or support Research using approved review frameworks, including WUZHI boundaries.
- **Boundary:** does not alter Evidence, Knowledge, or Research records and does not issue final decisions.
- **Dependencies:** platform, IF-RES-001, IF-KNO-001.
- **Interface:** IF-REV-001.

### decision

- **Responsibility:** assemble governed, risk-aware decisions from approved Research and Review outputs.
- **Boundary:** does not collect data, curate knowledge, or present user-facing reports.
- **Dependencies:** platform, IF-RES-001, IF-REV-001.
- **Interface:** IF-DEC-001.

### presentation

- **Responsibility:** render approved decision outputs to reports, dashboards, or future delivery channels.
- **Boundary:** does not recalculate analysis, change decisions, or access upstream internals.
- **Dependencies:** platform, IF-DEC-001.
- **Interface:** consumes IF-DEC-001; presentation-facing contract is TBD until a future presentation specification.

## Dependency Direction Matrix

| Module | Allowed Dependencies | Forbidden Dependencies |
| --- | --- | --- |
| platform | None | All domain modules |
| data | platform; approved external source boundaries | evidence, knowledge, research, review, decision, presentation |
| evidence | platform; IF-DAT-001 | knowledge, research, review, decision, presentation; Data internals |
| knowledge | platform; approved reference-source boundaries | data, evidence, research, review, decision, presentation; Evidence internals |
| research | platform; IF-EVD-001; IF-KNO-001 | decision, presentation; Evidence/Knowledge internals |
| review | platform; IF-RES-001; IF-KNO-001 | data, evidence, decision, presentation; Research/Knowledge internals |
| decision | platform; IF-RES-001; IF-REV-001 | data, evidence, knowledge, presentation; upstream internals |
| presentation | platform; IF-DEC-001 | data, evidence, knowledge, research, review, decision internals |
## Informative changeability check

When a future module is proposed, the DR shall ask whether it can be attached through one new contract or whether it forces changes across unrelated modules. The latter is a coupling warning.

## Constraints

- Data, Evidence, Knowledge, Research, Review, Decision, and Presentation retain their approved ownership boundaries.
- Evidence and Knowledge are independent upstream inputs to Research.
- No module may use another module's private state as a substitute for an interface.

## Acceptance Criteria

- All eight modules contain the four required fields.
- Every dependency is represented by an interface catalog entry or is explicitly marked as an approved external boundary.
- No card introduces a cyclic or bypass dependency.

## Traceability

| Requirement | Artifact section |
| --- | --- |
| REQ-00037 | Module cards |
| REQ-00041 | Normative statements and module cards |
| REQ-00042 | Dependencies and constraints |
| REQ-00044 | Acceptance Criteria |
| REQ-00046 | Dependency Direction Matrix |

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-07-19 | Initial DR-001 module design cards. |
| 0.2 | 2026-07-19 | Added Allowed and Forbidden Dependencies following DR-001 comments. |

