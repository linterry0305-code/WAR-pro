# ADR-0011 - Define Invalid Request Failure Receipt Representation

| Field | Value |
|---|---|
| Status | Accepted |
| Date | 2026-07-24 |
| Related work | RCR-006; ET-048 preflight; proposed ET-047-B |
| Amendment relationship | Narrows only the invalid-request receipt contradiction in KREP 1.1; ADR-0009 and ADR-0010 otherwise remain unchanged. |

## Decision

Adopt a separate, versioned failure-receipt schema branch solely for `KREP_INVALID_REQUEST`. It contains receipt envelope, `failure`, result code, nullable `request_fingerprint`, ordered structured findings, and optional `runtime_observed_at`; it omits selector, caller timestamp, manifest, pair, and validation evidence.

Fingerprint is lowercase SHA-256 over UTF-8 RFC 8785 JCS bytes of the complete supplied top-level JSON object/array, without field omission or semantic transformation. Non-canonicalizable input yields `null` plus a stable unavailable finding; it never falls back to stringification. Raw request/payload/values, secrets, paths, and environment data are prohibited. Findings use only stable code, ordinal, and bounded field token. `runtime_observed_at` is a distinct repository-generated UTC RFC 3339 observation time, never a caller timestamp substitute.

## Alternatives

| Alternative | Decision | Reason |
|---|---|---|
| Separate failure-receipt schema | Recommended | Represents invalid state explicitly while preserving one receipt per terminal result. |
| Nullable selector/request-context union in hybrid receipt | Rejected | Weakens hybrid receipt semantics and confuses untrusted with valid selector data. |
| Fingerprint plus structured findings | Included | Privacy-safe correlation without raw payload retention. |
| Echo input, invent defaults, normalize, or omit receipt | Rejected | Leaks input or violates exact-input/fail-closed/universal-receipt rules. |
| Generic stringification hash | Rejected | Implementation-dependent and ambiguous. |

## Consequences

ET-047-B is authorized to amend Contract and receipt/response schemas with a discriminated union, stable finding vocabulary, timestamp ownership, and synthetic examples. Request/manifest schemas, Runtime, integrations, dependencies, and ET-048 are not authorized. ET-048 remains Blocked until ET-047-B is complete, independently reviewed, and a new preflight explicitly authorizes resumption.
