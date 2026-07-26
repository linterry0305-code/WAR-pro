# ADR-0009 Acceptance and Current-State Reconciliation

## Document metadata

| Field | Value |
|---|---|
| Status | Accepted |
| Date | 2026-07-24 |
| Decision | ADR-0009 - Adopt a Bounded File-backed Knowledge Repository |
| Approval basis | Product Owner direction and Architecture Review recorded through IR-041 |
| Requirements baseline | REQ-12101..12109 in DOC-004 v1.9.0 and GOV-001 |
| Scope | ADR lifecycle and current-state reconciliation only |

## Decision

ADR-0009 is accepted as the architecture decision for the bounded file-backed, read-only Knowledge Repository. The accepted decision adopts the fixed-manifest boundary, exact deterministic selector and eligibility rules, existing validation reuse, hybrid receipt ownership, no-network operation, and fail-closed outcomes set out in RCR-004.

This acceptance recognizes that REQ-12101..12109 were registered by GOV-003 after the original proposal records were created. The original RCR-004 and proposed ADR wording remains historical evidence of its then-current candidate state. This record and ADR-0009 v1.0.0 establish the current authoritative state without rewriting that history.

## Known Governance Boundary

No standalone Repository file for IR-040 exists. GOV-003 cites the supplied explicit approval by identifier, and IR-041 records this as a Known Governance Boundary. This acceptance neither fabricates nor backdates an IR-040 artifact, and no document may claim that such a Repository-resident record exists.

## Scope and non-authorization

- The requirements baseline is authorized; no Contract, Schema, Runtime, API, code, test, dependency, or release artifact is changed.
- ET-047 is not authorized by this acceptance. It may be proposed only through a separate Contract / Schema Work Order.
- ET-048 remains blocked.
- ET-053 remains independent maintenance scope.

## Verification

| Check | Result |
|---|---|
| Baseline alignment | `HEAD`, `main`, `origin/main`, and `v0.1.0^{}` resolve to `434cf37c06c7f8652a28f9cda9fa30b99646c365`. |
| ADR lifecycle | ADR-0009 and ADR-INDEX both state Accepted. |
| Current-state consistency | ADR-0009 identifies REQ-12101..12109 as registered in DOC-004 v1.9.0. |
| Authorization boundary | ET-047 and ET-048 remain unauthorized. |
| Regression | Not run; this is a Markdown-only governance decision with no executable change. |

## Follow-up

Prepare a separate ET-047 Contract / Schema Work Order. Its scope must be limited to the accepted REQ-12101..12109 and ADR-0009 boundaries, and it must receive independent review before implementation proceeds.