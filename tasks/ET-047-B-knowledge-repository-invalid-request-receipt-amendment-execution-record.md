# ET-047-B - Invalid Request Failure Receipt Contract/Schema Amendment Execution Record

## Document metadata

| Field | Value |
|---|---|
| Status | Complete ¡X ready for independent IR-042-D review |
| Date | 2026-07-24 |
| Authority | RCR-006; ADR-0011 Accepted; IR-042-C; ET-047-B |
| Scope | KREP Contract and invalid-request receipt / terminal response schemas only |
| Blocking state | ET-048 remains Blocked |

## Amendment delivered

1. Added `knowledge_repository_invalid_request_receipt` 1.0, a distinct `KREP_INVALID_REQUEST` failure-receipt schema. It requires the receipt envelope, nullable `request_fingerprint`, non-empty structured findings, and its independent contract version. It contains no selector, caller timestamp, manifest, pair, validation evidence, or raw request field.
2. Updated `knowledge_repository_response` to 1.1 with a discriminated `oneOf`: hybrid receipt for `KREP_OK` and representable non-invalid failures; invalid-request receipt only for `KREP_INVALID_REQUEST`.
3. Updated KREP Contract to 1.2.0 with the RFC 8785 JCS -> UTF-8 -> lowercase SHA-256 fingerprint boundary, the `null` / stable finding failure rule, finding vocabulary, and timestamp ownership rule.
4. Updated GOV-001 traceability to show ET-047-B complete, IR-042-D pending, and ET-048 still Blocked.

## Synthetic Contract/Schema evidence

A valid invalid-request receipt uses `KREP_INVALID_REQUEST`, a 64-character lowercase SHA-256 fingerprint or `null`, and findings such as `KREP_INVALID_REQUEST_SELECTOR_MISSING` / `selector.knowledge_id`. A valid fingerprint-unavailable case sets the fingerprint to `null` and includes `KREP_INVALID_REQUEST_FINGERPRINT_UNAVAILABLE` / `request_fingerprint`.

A receipt containing `selector`, `validation_timestamp`, a raw request field, an invalid fingerprint length, or a finding whose field token does not match its code is rejected by the new schema. A response using `KREP_INVALID_REQUEST` must use the new receipt branch and cannot contain `selected_pair`. A response using a hybrid receipt cannot represent `KREP_INVALID_REQUEST` through the 1.1 response union.

These are structural Contract/Schema examples only. No JCS implementation, Runtime fingerprint calculation, request parsing, validation, file access, or integration behavior was implemented.

## Scope boundary

No Runtime, Parser, Validation Engine, CLI, API, loader, file I/O, fixture, implementation test, Registry/Validator integration, dependency, network, requirement, commit, push, tag, or release change was performed. ET-048 remains Blocked and no preflight was run.

## Required follow-on

Submit ET-047-B to independent IR-042-D. Only an approved IR-042-D and a separate explicitly authorized preflight can reconsider ET-048; this execution record does not authorize either action.