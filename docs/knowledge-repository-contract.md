# Knowledge Repository Contract

## Metadata

| Field | Value |
|---|---|
| Document ID | KREP-V02-CONTRACT-001 |
| Version | 1.2.0 |
| Status | ET-047-B invalid-request receipt amendment; Runtime remains Blocked |
| Authority | REQ-12101..12109; ADR-0009 Accepted; ADR-0010 Accepted; ADR-0011 Accepted; ET-047; ET-047-A; ET-047-B |
| Schemas | `knowledge_repository_manifest` 1.1; `request`, `receipt` 1.0; `invalid_request_receipt` 1.0; `response` 1.1 |

## Boundary and ownership

This additive internal contract is read-only. A fixed manifest is the sole authority for repository membership and selector resolution. It may bind immutable Knowledge and Source Registry identities, versions, and digests, but does not restate their content, lifecycle, citations, coverage, gaps, terms, locator, or validation semantics. Those remain owned by existing contracts and the ET-020 validation pipeline.

ET-047-A defines the manifest materialization boundary only. The sole manifest authority is the package-relative constant `war_pro/knowledge_repository/manifest.json`; a current directory, environment, caller input, scan, fallback, or network lookup MUST NOT select it. This is not a caller-selectable path or a second Registry.

Each entry declares `knowledge_artifact` exactly as `artifacts/knowledge/<knowledge_id>.json` and `source_artifact` exactly as `artifacts/source/<source_id>.json`. They are constrained locators, never identities. JSON Schema constrains their portable syntax; a future runtime MUST additionally reject an ID/path mismatch, a non-regular target, every symlink in the resolved path chain, and a target outside the static `war_pro/knowledge_repository` root. It MUST reject absolute paths, backslashes, empty components, `.` or `..`, percent-encoded separators, alternate data streams, UNC/device forms, indirect escapes, remote references, and network acquisition.

`manifest_digest` is lowercase SHA-256 over the UTF-8 bytes of RFC 8785 JSON Canonicalization Scheme (JCS) serialization of the complete parsed manifest after removing only its top-level `manifest_digest` member. All arrays retain authored order and every other member participates. A missing, duplicate, malformed, or mismatched digest, or non-JCS-canonicalizable material, fails closed. The sole omission breaks self-reference; it is not a general exclusion, defaulting, normalization, or reordering rule outside JCS.

ET-047-A defines no runtime, loader, API, registry integration, or validator integration. A future implementation must enforce these normative obligations; this amendment does not execute them.

## Selector contract

`knowledge_id` is required. `topic`, `source_id`, and date-only `effective_on` are optional exact conjunctive filters. Values compare byte-for-byte as supplied: no case folding, trimming, aliases, fuzzy matching, ranking, priority, fallback, source substitution, latest-wins, or implicit normalization is permitted.

`source_id` matches only a manifest-declared binding. When `effective_on` is supplied, the selected Knowledge record must have both date-only bounds and satisfy `effective_from <= effective_on <= effective_to`; missing or invalid bounds make it ineligible. Eligible lifecycle is exactly Knowledge `published` and Source Registry `approved`. Exactly one eligible declaration is required. Zero, multiple, overlapping, invalid, or inconsistent candidates terminate as failure.

## Terminal outcomes and errors

Every request terminates in exactly one `success` or `failure` response and always carries one receipt. Stable codes are `KREP_OK`, `KREP_INVALID_REQUEST`, `KREP_MANIFEST_UNAVAILABLE`, `KREP_MANIFEST_INVALID`, `KREP_NO_MATCH`, `KREP_AMBIGUOUS_MATCH`, `KREP_INELIGIBLE_LIFECYCLE`, `KREP_EFFECTIVE_PERIOD_INVALID`, `KREP_BINDING_INCONSISTENT`, and `KREP_VALIDATION_FAILED`.

Findings contain only code, one-based ordinal, and a bounded field name. They are ascending and consecutive by ordinal, and contain no content, absolute path, secret, environment detail, or unsupported assurance. Failure has no selected pair or validation evidence; manifest identity appears only after successful loading.

## Hybrid receipt and response

The receipt snapshots selector, caller timestamp, outcome, result code, manifest identity/version/digest, selected immutable pair references on success, and repository findings. It references immutable Knowledge / Source / Validation Report IDs, versions and digests only. It never copies content or claims completeness, currentness, compatibility, integrity, privacy, or zero vulnerabilities.

Success contains `KREP_OK`, one selected immutable pair and validation evidence whose status is `valid`. Representable failures use the same hybrid receipt with a non-OK code, no partial selected pair, and no validation evidence. No fallback or partial success exists.

## Invalid-request failure receipt

`KREP_INVALID_REQUEST` is the sole exception to hybrid-receipt representation. Its response MUST use `knowledge_repository_invalid_request_receipt` 1.0 and MUST NOT include a selector, caller `validation_timestamp`, manifest, selected pair, validation evidence, raw request, raw value, path, secret, or environment datum. This preserves one receipt per terminal response without copying, repairing, normalizing, or inventing untrusted input.

`request_fingerprint` is lowercase SHA-256 of UTF-8 bytes from RFC 8785 JCS canonical serialization of the complete supplied top-level JSON object or array. No field is omitted and no defaulting, trimming, case folding, parsing, formatting, or semantic normalization occurs. Canonical bytes are not retained. If the supplied top-level value cannot be JCS canonicalized, `request_fingerprint` MUST be `null` and findings MUST include `KREP_INVALID_REQUEST_FINGERPRINT_UNAVAILABLE` for `request_fingerprint`; no fallback serialization is allowed.

Findings contain only a stable code, one-based ordinal, and bounded field token. The permitted codes are `KREP_INVALID_REQUEST_SELECTOR_MISSING`, `KREP_INVALID_REQUEST_SELECTOR_INVALID`, `KREP_INVALID_REQUEST_TIMESTAMP_MISSING`, `KREP_INVALID_REQUEST_TIMESTAMP_INVALID`, and `KREP_INVALID_REQUEST_FINGERPRINT_UNAVAILABLE`. Ordinals are strictly ascending and consecutive; a future Runtime enforces this semantic rule. `runtime_observed_at`, when emitted, is a repository-generated UTC RFC 3339 observation time. It is not caller input and MUST NOT substitute for, repair, or normalize `validation_timestamp`.

## Validation and compatibility

Schemas use JSON Schema Draft 2020-12 and independent IDs. Schema validation is structural only. Exact comparison, lifecycle, date interval, unique match, digest verification, fixed-path, artifact reference equality and filesystem safety, no-network, and ET-020 validation are normative future implementation obligations and must fail closed; ET-047-A does not execute them.

These artifacts are additive `new-contract` 1.0 contracts. Existing v1.0/v1.1 schemas and meanings remain unchanged. An incompatible revision requires a new schema ID/version and migration decision. Rollback is removal of these artifacts only.

## Requirement traceability

| Requirement | Contract coverage |
|---|---|
| REQ-12101 | Versioned request, response, receipt, manifest schemas; read-only boundary. |
| REQ-12102 | Fixed manifest membership/binding; immutable ID/version/digest references; ID-bound artifact locators. |
| REQ-12103 | Exact selector, strict closed period, lifecycle eligibility, exactly-one/no-fallback rules. |
| REQ-12104 | Success requires referenced ET-020 `valid` evidence; validation semantics are not duplicated. |
| REQ-12105 | Hybrid receipt ownership, immutable references and non-duplication. |
| REQ-12106 | Fixed manifest path, constrained artifact references, closed-path/no-network and digest-verification obligations. |
| REQ-12107 | Stable terminal codes, deterministic findings, no partial success. |
| REQ-12108 | Additive boundary; existing contracts remain source of truth. |
| REQ-12109 | Draft 2020-12 schemas, structural examples, compatibility and rollback rules. |
