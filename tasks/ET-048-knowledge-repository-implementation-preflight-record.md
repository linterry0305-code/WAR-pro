# ET-048 - Knowledge Repository Implementation Preflight Record

| Field | Value |
|---|---|
| Status | Blocked — Contract/Schema amendment required |
| Date | 2026-07-24 |
| Work order | ET-048 |
| Baseline inspected | `434cf37c06c7f8652a28f9cda9fa30b99646c365` on `main` / `origin/main` / `v0.1.0` |

## Result

ET-048 must not create runtime code yet. The currently published ET-047 Contract and schemas do not specify all semantics required to implement the authorized file-backed boundary without independently changing the Contract.

## Evidence

1. `docs/knowledge-repository-contract.md` requires a future implementation to use a fixed repository-relative location and to verify a manifest digest, but does not name that location or define the digest material/serialization rule.
2. `schemas/knowledge/knowledge_repository_manifest.schema.json` admits only immutable pair identifiers, versions, and hashes. Its `additionalProperties: false` rule excludes the constrained repository-relative locations needed to load the declared Knowledge and Source Registry artifacts.
3. The same schema requires `manifest_digest`, but does not define whether it hashes raw bytes or canonical serialized data, nor how its own field is excluded from the material. Hashing the entire file is self-referential; choosing an exclusion/canonicalization rule in ET-048 would add Contract behavior.
4. `docs/knowledge-repository-boundary-specification.md` explicitly records manifest hash rule, exact path normalization, and symlink policy as design decisions. ET-047 did not publish those decisions into the Contract/Schema.

## Fail-closed decision

The implementation will not infer a path, add unmodeled manifest fields, use caller-provided paths, skip digest verification, or invent a digest algorithm. Any of those actions would breach the ET-048 Work Order and the approved Contract boundary.

## Required next governance action

Create a separate RCR/ADR/Contract-Schema amendment package that explicitly defines:

1. the fixed package-relative manifest location;
2. manifest entry fields for constrained, normalized relative Knowledge and Source Registry artifact paths;
3. path normalization and symlink-escape rejection rules;
4. the deterministic `manifest_digest` material and serialization/canonicalization rule; and
5. compatible schema, Contract, traceability, and test updates.

After that amendment is independently approved, ET-048 can resume from this preflight gate without reinterpreting the Contract.

## Non-changes

No runtime, schema, Contract, ADR, dependency, API, test, release, or `wheelhouse/` change was made. No commit, push, tag, or publication was performed.
