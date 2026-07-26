# ET-047-B - Knowledge Repository Invalid Request Receipt Contract/Schema Amendment Work Order

| Field | Value |
|---|---|
| Status | Complete ¡X pending independent IR-042-D review |
| Prerequisites | RCR-006 approved; ADR-0011 Accepted; independent decision-package review recorded |
| Scope | Amend KREP Contract and Knowledge Repository receipt/response schemas only |
| Blocks | ET-048 remains Blocked until this work and independent IR-042-C complete |

## Authorized changes after approval

1. Publish versioned `KREP_INVALID_REQUEST` failure-receipt schema with envelope, nullable fingerprint, structured findings, and optional observation time.
2. Amend response schema with an unambiguous receipt union: hybrid receipt for representable results and failure receipt only for `KREP_INVALID_REQUEST`.
3. Publish exact RFC 8785 JCS / UTF-8 / SHA-256 material, inclusion/exclusion, unavailable-material, and no-normalization rules.
4. Define stable missing/invalid/fingerprint-unavailable finding codes and bounded field tokens; distinguish caller timestamp from repository observation time.
5. Add RCR-006/ADR-0011 traceability and synthetic Contract/Schema examples.

## Explicit exclusions

No Runtime, file I/O, implementation, fixture, implementation test, integration, API, dependency, network behavior, commit, push, tag, release, raw request retention, defaults, partial pair, or historical-evidence creation. No change to REQ-12101..12109, ADR-0009, ADR-0010, manifest/request schemas, Registry/Validation contracts, or valid-request selector/lifecycle/effective-period behavior.

## Acceptance criteria

- Missing/invalid selector and timestamp each yield one schema-valid, privacy-safe receipt with no copied/fabricated data.
- Canonicalizable JSON produces exact JCS/UTF-8/SHA-256 fingerprint; unsupported top-level input produces the explicit unavailable representation.
- Findings are deterministic, ordered, machine-parseable, bounded, and non-sensitive.
- One terminal result, no partial success, deterministic/fail-closed/no-network/Single Source of Truth remain intact.
- Diff/whitespace/cross-reference/traceability and JSON Schema syntax/meta-schema/$ref plus synthetic cases pass.

IR-042-C is the independent decision-package review and is complete. ET-047-B requires its own independent amendment review after execution. ET-048 remains Blocked before, during, and after this work order until that review and a new preflight evaluation explicitly authorize a resume.
