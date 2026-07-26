# ADR-0010 Acceptance and Current-State Reconciliation

## Document metadata

| Field | Value |
|---|---|
| Status | Accepted |
| Date | 2026-07-24 |
| Decision | ADR-0010 - Define the Knowledge Repository Manifest Materialization Boundary |
| Approval basis | RCR-005 Approved; IR-042-A Approved; Product Owner direction |
| Scope | ADR lifecycle acceptance and index reconciliation only |

## Decision

ADR-0010 is Accepted as the authoritative amendment to the unimplemented manifest materialization boundary. It fixes the sole package-relative manifest location, the two ID-bound artifact locators, and the RFC 8785 JCS/UTF-8/SHA-256 digest rule with only the top-level `manifest_digest` excluded.

The ADR Index is updated to the same Accepted state. This record does not rewrite RCR-005, IR-042-A, ADR-0009, or any historical review evidence.

## Scope and non-authorization

- Acceptance authorizes only ET-047-A''s Contract/Schema amendment.
- It does not change REQ-12101..12109, ADR-0009, runtime, file I/O, tests, dependencies, API, or release artifacts.
- ET-048 remains Blocked until ET-047-A receives independent IR-042-B approval and a new preflight evaluation explicitly authorizes a resume.

## Verification

| Check | Result |
|---|---|
| ADR lifecycle alignment | ADR-0010 and ADR-INDEX state Accepted. |
| Authorization boundary | ET-047-A only; ET-048 remains Blocked. |
| Executable changes | None in this acceptance record. |
