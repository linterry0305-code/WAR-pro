# ADR-0010 - Define the Knowledge Repository Manifest Materialization Boundary

## Document metadata

| Field | Value |
|---|---|
| Document ID | ADR-0010 |
| Status | Accepted |
| Date | 2026-07-24 |
| Related work | RCR-005; ET-047-A; ET-048 preflight gate |
| Amendment relationship | Narrows the unimplemented manifest-location, reference, and digest details left open by ADR-0009; ADR-0009 remains Accepted and otherwise unchanged. |

## Context

ET-047 published the Knowledge Repository Contract and manifest schema, but correctly did not invent file-materialization rules. ET-048 preflight found that a loader cannot safely choose a location, dereference artifacts, or verify a digest without changing that Contract. This ADR decides only those missing details.

## Decision

Adopt all of the following together.

1. **Manifest location:** the sole manifest is `war_pro/knowledge_repository/manifest.json`, addressed relative to the packaged repository root. No environment, current directory, caller input, scanning, fallback, or network lookup may affect that location.
2. **Restricted reference model:** each entry declares the two exact portable references `artifacts/knowledge/<knowledge_id>.json` and `artifacts/source/<source_id>.json`. They are constrained locators, not stable identities. A runtime must reject malformed syntax, absolute or platform-specific paths, traversal, an ID/path mismatch, a non-regular target, and any symlink in the path chain; it must also reject any resolved target outside the static `war_pro/knowledge_repository` root.
3. **Digest rule:** `manifest_digest` is SHA-256 over the UTF-8 RFC 8785 JCS serialization of the manifest object with only the top-level `manifest_digest` property removed. This sole exclusion breaks the self-reference. Array order remains semantically significant; every other member participates.

## Alternatives considered

| Concern | Alternative | Decision | Reason |
|---|---|---|---|
| Location | Current working directory, environment setting, or discovery | Rejected | Execution environment would silently select authority. |
| Location | Caller-supplied manifest path | Rejected | Breaks fixed-membership and closed-path boundaries. |
| References | Arbitrary repository-relative paths | Rejected | Leaves traversal and identity confusion to implementation. |
| References | Content embedded in the manifest | Rejected | Duplicates authoritative contracts and turns the manifest into a second truth source. |
| Escape protection | Resolve symlinks and allow an in-root result | Rejected | The intermediate/link policy is harder to audit and can be vulnerable to replacement races. |
| Digest | Hash raw manifest bytes | Rejected | Formatting becomes identity and `manifest_digest` self-reference remains unsolved. |
| Digest | Exclude digest and use implementation-defined JSON formatting | Rejected | Equivalent manifests could hash differently across implementations. |
| Digest | RFC 8785 JCS with only digest excluded | Recommended | Portable deterministic material with an explicit, minimal exclusion. |

## Consequences

- A future runtime has exactly one manifest and cannot discover a different one.
- The schema will add two constrained reference fields; runtime validation retains cross-field ID/path equality and filesystem safety because JSON Schema alone cannot prove them.
- Digest verification is reproducible, excludes no content other than the self-referential field, and failure is terminal.
- This is additive to KREP 1.0. The amendment must receive a new Contract/Schema version and IDs before implementation.

## Migration and rollback

No manifest or runtime exists yet, so migration is a Contract/Schema replacement before ET-048 resumes. If the amendment review fails, remove only the new amendment artifacts; retain ET-047 1.0 and the ET-048 blocked record. No v1.0 artifact, historical record, requirement text, or ADR-0009 decision is rewritten.

## Non-authority

This Accepted ADR authorizes only the separately scoped ET-047-A Contract/Schema amendment. It grants no runtime, fixture, implementation test, integration, dependency, release, or ET-048 authority. ET-048 remains blocked until ET-047-A and its independent amendment review have both completed.
