# RCR-005 - Knowledge Repository Manifest Amendment Requirements

| Field | Value |
|---|---|
| Status | Proposed — independent amendment decision; no implementation authorization |
| Date | 2026-07-24 |
| Version target | v0.2.0 |
| Trigger | ET-048 preflight gate in `tasks/ET-048-knowledge-repository-implementation-preflight-record.md` |
| Amends | KREP-V02-CONTRACT-001 / ET-047 Contract and manifest schema only after independent approval |
| Does not amend | REQ-12101..12109, ADR-0009, existing Knowledge/Source Registry contracts |

## Purpose

Resolve the three Contract omissions that prevent an implementation from loading a fixed manifest without inventing runtime semantics: the manifest authority location, constrained artifact references, and a non-self-referential manifest digest.

## Proposed amendment requirements

| ID | Requirement |
|---|---|
| RCR-005-A | The sole manifest authority SHALL be the package-relative file `war_pro/knowledge_repository/manifest.json`. It is an exact contract constant, not a working-directory, environment-variable, installation-path, discovery, or caller-supplied value. |
| RCR-005-B | Each manifest entry SHALL declare `knowledge_artifact` and `source_artifact` as portable repository references, never as identities. Each value SHALL be exactly `artifacts/knowledge/<knowledge_id>.json` or `artifacts/source/<source_id>.json` respectively. The implementation SHALL reject absolute paths, backslashes, empty components, `.` or `..`, percent-encoded separators, alternate streams, UNC/device forms, any mismatch to the declared ID, any non-regular file, and every symlink in the resolved path chain. |
| RCR-005-C | `manifest_digest` SHALL be lowercase SHA-256 of the UTF-8 bytes of RFC 8785 JSON Canonicalization Scheme (JCS) serialization of the complete manifest object after removing only its top-level `manifest_digest` member. Arrays retain authored order; no other member is omitted, defaulted, normalized, or reordered outside JCS. Missing, duplicate, malformed, or mismatched digest material fails closed. |

## Compatibility and boundary

This is an additive v0.2 amendment. It does not alter selector, effective-period, lifecycle, exact-match, fail-closed, hybrid-receipt, no-network, or Single Source of Truth semantics already authorized by REQ-12101..12109 and ADR-0009. Artifact paths locate bytes only; the existing immutable ID, version, hash, and validation contracts remain authoritative for domain identity and semantics.

## Required decision and review sequence

1. Independently review RCR-005 and ADR-0010.
2. If approved, execute the separately scoped ET-047-A Contract/Schema amendment work order.
3. Independently review the resulting Contract/Schema amendment.
4. Only then may ET-048 be reconsidered at its preflight gate. ET-048 remains blocked throughout this sequence.

## Non-changes

No runtime, tests, fixtures, dependencies, network behavior, API, release artifact, existing requirement text, or existing ADR is changed by this RCR. No historical evidence is recreated.
