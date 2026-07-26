# IR-042-D - ET-047-B Contract/Schema Amendment Review

## Decision

**Approved.** ET-047-B implements ADR-0011 within its Contract/Schema-only authorization.

## Review findings

- KREP Contract 1.2.0 defines the dedicated `KREP_INVALID_REQUEST` receipt without retaining or repairing an invalid selector or caller timestamp.
- The response schema 1.1 discriminates the hybrid receipt from the invalid-request receipt; the latter carries only the bounded fingerprint and findings evidence authorized by ADR-0011.
- Fingerprinting is explicitly RFC 8785 JCS, UTF-8, then lowercase SHA-256. Canonicalization failure is represented by `null` plus the stable fingerprint-unavailable finding.
- The amendment does not modify Runtime, parser, validation pipeline, CLI, API, dependencies, or release artifacts.

## Verification

| Check | Result |
|---|---|
| Draft 2020-12 meta-validation and local `$ref` validation | Pass |
| Valid and invalid synthetic receipt/response cases | Pass |
| `pip check` | Pass |
| `git diff --check` | Pass |

## Authorization outcome

ET-047-B is closed. Its amendment-review gate is complete. ET-048 remains blocked until a separate Resume Preflight verifies this approval and explicitly authorizes Runtime work.

## Non-changes
