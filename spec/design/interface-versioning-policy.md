# Interface Versioning Policy

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | GOV-007 |
| Status | Approved |
| Owner | Chief Architect |
| Related ADR | ADR-0006 |
| Related requirements | REQ-00047, REQ-00050, REQ-00051, REQ-00052 |

## Purpose

Define how WAR Pro's logical interfaces evolve without silently breaking their approved consumers.

## Scope

This policy applies to logical interfaces in the Interface Catalog and future Concrete interface contracts. It does not choose an API style, transport, schema language, or code-level versioning mechanism.

## Normative Statements

1. Each interface SHALL have a Stability Level and an explicit version.
2. Before Gate 3, an interface may be recorded as planned `0.x`; production version identifiers begin only with authorized implementation.
3. Backward-compatible additive or clarifying change SHALL increment the minor version.
4. A Breaking Change SHALL increment the major version and require: consumer identification, impact analysis, migration/deprecation plan, Design Review, and updated traceability.
5. A change is Breaking if it changes a required contract element on which an approved consumer depends, including input, output, semantics, error behavior, security classification, or compatibility promise.
6. Deprecated behavior SHALL identify its replacement, affected consumers, retirement condition, and planned removal review.
7. Interface Stability does not override compatibility duties: `Experimental` still requires consumer impact assessment.

## Informative Notes

Stability answers how likely an interface is to change; versioning records what change occurred. A Stable interface may still receive a major version change when a justified Breaking Change is approved.

## Design Decision

Use shared logical semantic versioning and an explicit deprecation path, instead of independent ad hoc version labels per module.

## Alternatives Considered

| Alternative | Decision | Reason |
| --- | --- | --- |
| No version until APIs are externally exposed | Rejected | Internal consumers also require controlled evolution. |
| Independent per-module conventions | Rejected | Makes cross-module compatibility difficult to audit. |
| Shared logical versioning policy | Selected | Gives consumers a predictable compatibility signal. |

## Impact Analysis

A compatible addition should generally change only the interface owner and the consumer that elects to use it. A Breaking Change requires review of all catalogued consumers, related tests after Gate 3, and any affected Decision/Review artifacts.

## Constraints

- No Concrete Schema, API endpoint, transport protocol, or code implementation is defined.
- This policy does not approve any interface implementation before Gate 3.

## Acceptance Criteria

- The policy defines stability, versioning, compatibility, breaking change, and deprecation.
- The Interface Catalog references this policy and records stability for every interface.

## Traceability

| Requirement | Artifact section |
| --- | --- |
| REQ-00047 | Normative Statements |
| REQ-00050 | Normative Statements |
| REQ-00051 | Normative Statements |
| REQ-00052 | Acceptance Criteria |

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-07-19 | Initial DR-002 comment response. |

