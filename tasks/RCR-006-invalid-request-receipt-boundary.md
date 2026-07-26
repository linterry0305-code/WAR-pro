# RCR-006 - Invalid Request Receipt Boundary

| Field | Value |
|---|---|
| Status | Proposed — independent Contract/Schema amendment decision; no implementation authority |
| Date | 2026-07-24 |
| Trigger | ET-048 preflight: invalid requests cannot satisfy the universal-receipt schema without inventing values. |

## Problem

Every terminal result needs a receipt, while the present receipt schema requires valid `selector.knowledge_id` and caller `validation_timestamp`. Missing or invalid input must fail as `KREP_INVALID_REQUEST`, but cannot produce that receipt without fabrication, normalization, or rewrite. ET-048 remains Blocked.

## Proposed requirements

| ID | Requirement |
|---|---|
| RCR-006-A | `KREP_INVALID_REQUEST` SHALL use a distinct failure-receipt representation, retaining one receipt per terminal result without a valid selector or caller timestamp. |
| RCR-006-B | It contains only envelope/outcome/code, nullable `request_fingerprint`, ordered structured findings, and optional `runtime_observed_at`; it omits raw request/body/values, selector, caller timestamp, manifest, pair, and validation evidence. |
| RCR-006-C | Fingerprint material is the complete supplied top-level JSON object/array at the boundary, RFC 8785 JCS canonicalized with no omission, defaults, trimming, case-folding, parsing/formatting, or semantic normalization; SHA-256 of UTF-8 bytes is lowercase hex. |
| RCR-006-D | Non-JCS-canonicalizable input has `request_fingerprint: null` and a stable unavailable finding; no fallback serialization or inferred replacement is allowed. |
| RCR-006-E | Findings are stable machine-parseable `code`, one-based `ordinal`, and bounded `field` tokens only; no input is echoed. |
| RCR-006-F | `validation_timestamp` remains caller input. Missing/invalid values are findings only. Optional UTC RFC 3339 `runtime_observed_at` is repository observation time, never a substitute or repair. |

Fingerprint is correlation evidence only, not identity, integrity, freshness, privacy, replay, or validation proof. Success and representable failures retain hybrid-receipt semantics. No Runtime, test, dependency, API, network, release, historical-evidence, or `wheelhouse/` change is authorized.

## Sequence

Independent RCR-006/ADR-0011 review → ADR acceptance → ET-047-B → independent IR-042-C → ET-048 preflight re-evaluation. ET-048 remains Blocked throughout.
