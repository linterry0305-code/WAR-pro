# DR-001 ??Logical Interface Catalog

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | DR-001-B |
| Status | Approved |
| Owner | Chief Architect |
| Review type | Design Review |
| Related ADR | ADR-0002, ADR-0004, ADR-0006 |
| Related requirements | REQ-00034, REQ-00037, REQ-00040, REQ-00042, REQ-00044, REQ-00047, REQ-00050, REQ-00051 |
| Classification | Internal project specification |

## Purpose

Define the approved logical boundaries through which modules exchange information, without selecting a programming language, transport, wire format, database, or concrete schema.

## Scope

This catalog defines ownership, consumers, logical input/output, failure semantics, versioning, and security classification. It is not a REST, GraphQL, RPC, JSON Schema, or programming-language interface definition.

## Normative statements

1. A consumer SHALL use the owner module's published logical contract and SHALL NOT access that owner's internal state.
2. Every future cross-module implementation SHALL map to exactly one approved logical interface or obtain an ADR-approved exception.
3. Interface versions SHALL be explicit and backward compatibility SHALL be assessed before a change is accepted.
4. An interface SHALL report unavailable, incomplete, invalid, or unauthorized data explicitly; it SHALL NOT fabricate a result.
5. An interface SHALL declare a Stability Level: Stable, Evolving, or Experimental.

## Logical interfaces

| Interface ID | Owner | Consumers | Logical input | Logical output | Error semantics | Version / security | Stability |
| --- | --- | --- | --- | --- | --- | --- | --- |
| IF-PLT-001 Configuration Contract | platform | all modules | approved configuration request | validated configuration view | missing/invalid configuration | versioned; internal | Evolving |
| IF-PLT-002 Operational Event Contract | platform | all modules | operational event | structured audit/observability event | event delivery unavailable | versioned; internal | Evolving |
| IF-DAT-001 Data Read Contract | data | evidence; approved future consumers | identified source snapshot request | immutable, attributable logical Data view | unavailable/incomplete/invalid source data | versioned; source classification retained | Experimental |
| IF-EVD-001 Evidence Read Contract | evidence | research | evidence-set request with scope/time | traceable logical Evidence view plus coverage/conflicts | insufficient or conflicting evidence | versioned; internal | Experimental |
| IF-KNO-001 Knowledge Read Contract | knowledge | research, review | approved framework/reference request | attributed, versioned logical Knowledge view | missing, retired, or unauthorized knowledge | versioned; attribution retained | Evolving |
| IF-RES-001 Research Read Contract | research | review, decision | research-run request | traceable research claims, hypotheses, limitations | insufficient evidence/knowledge or invalid research run | versioned; internal | Experimental |
| IF-REV-001 Review Read Contract | review | decision | review package request | independent review observations, dissent, and confidence | review unavailable or incomplete | versioned; internal | Experimental |
| IF-DEC-001 Decision Read Contract | decision | presentation | approved decision request | governed decision view with rationale, risk, and limits | decision not authorized or incomplete | versioned; restricted | Experimental |

## Informative interface boundary rule

```text
Module A ??owner-published logical interface ??Module B

Never: Module A ??Module B internal storage, prompt, helper, or private state
```

## Constraints

- No concrete API endpoints, method signatures, events, schemas, tables, or serialization format are defined here.
- IF-KNO-001 does not consume Evidence; IF-EVD-001 does not consume Knowledge.
- Stability is descriptive: Stable changes only through managed compatibility review; Evolving permits planned compatible growth; Experimental may change before Gate 4, with consumer review.
- Interface contracts must not be used to circumvent layer ownership.

## Acceptance Criteria

- Each module-to-module path in the approved logical flow has a named owner-facing interface.
- Every interface identifies owner, consumer, input, output, failure semantics, versioning, and security classification.
- No interface introduces Evidence-to-Knowledge or Knowledge-to-Evidence dependency.
- Concrete contracts remain explicitly deferred to Gate 3.

## Traceability

| Requirement | Artifact section |
| --- | --- |
| REQ-00034 | Logical interfaces |
| REQ-00037 | Constraints |
| REQ-00040 | Normative statements |
| REQ-00042 | Normative statements and boundary rule |
| REQ-00044 | Acceptance Criteria |
| REQ-00047 | Normative statements and Logical interfaces |
| REQ-00050, REQ-00051 | GOV-007 referenced in Constraints |

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-07-19 | Initial DR-001 logical interface catalog. |
| 0.2 | 2026-07-19 | Added Stability Level following DR-001 comments. |
| 0.3 | 2026-07-19 | Linked interface lifecycle policy following DR-002 comments. |

