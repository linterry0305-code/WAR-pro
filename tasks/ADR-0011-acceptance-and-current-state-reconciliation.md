# ADR-0011 Acceptance and Current-State Reconciliation

## Document metadata

| Field | Value |
|---|---|
| Status | Accepted |
| Date | 2026-07-24 |
| Decision | ADR-0011 - Define Invalid Request Failure Receipt Representation |
| Approval basis | RCR-006; IR-042-C; IR-042-B Approved; Product Owner authorization |
| Scope | ADR lifecycle acceptance and authorization reconciliation only |

## Decision

ADR-0011 is Accepted as the authoritative, minimal amendment for `KREP_INVALID_REQUEST` receipts. It establishes a separate failure-receipt representation, privacy-safe structured findings, RFC 8785 JCS / UTF-8 / SHA-256 request fingerprinting, and a repository-owned `runtime_observed_at` that is never a substitute for caller `validation_timestamp`.

This acceptance follows the independently recorded IR-042-B review that resolved the authorization condition in IR-042-C. It does not reconstruct historical evidence or change RCR-006, IR-042-C, ADR-0009, ADR-0010, or any earlier review.

## Scope and non-authorization

- Acceptance authorizes ET-047-B only for the specified Contract/Schema amendment.
- It does not change REQ-12101..12109, Runtime, Parser, Validation Engine, API, tests, dependencies, network behavior, or release artifacts.
- ET-048 remains Blocked until ET-047-B is complete, independently reviewed, and a new preflight evaluation explicitly authorizes resumption.

## Verification

| Check | Result |
|---|---|
| ADR lifecycle alignment | ADR-0011 and ADR-INDEX state Accepted. |
| Authorization boundary | ET-047-B only; ET-048 remains Blocked. |
| Executable changes | None in this acceptance record. |