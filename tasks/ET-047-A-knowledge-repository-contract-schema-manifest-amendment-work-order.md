# ET-047-A - Knowledge Repository Contract/Schema Manifest Amendment Work Order

| Field | Value |
|---|---|
| Status | Complete — ready for independent IR-042-B review |
| Prerequisites | RCR-005 and ADR-0010 approved; independent decision-package review recorded |
| Scope | Amend KREP-V02-CONTRACT-001 and `knowledge_repository_manifest` schema only |
| Blocks | ET-048 remains blocked until this work is completed and independently reviewed |

## Authorized changes after approval

1. Publish a versioned Contract amendment that names `war_pro/knowledge_repository/manifest.json` as the sole manifest authority.
2. Version the manifest schema and add `knowledge_artifact` / `source_artifact` fields constrained to the exact ID-bound reference model in ADR-0010.
3. Publish normative reference validation, symlink rejection, root-containment, regular-file, and no-network obligations.
4. Publish the RFC 8785 JCS, UTF-8, SHA-256, and top-level `manifest_digest` exclusion rule.
5. Add amendment traceability to RCR-005 and ADR-0010 and contract-level synthetic schema/digest examples.

## Explicit exclusions

- No runtime, file I/O, loader, repository implementation, integration, fixture, implementation test, API, dependency, network behavior, commit, push, tag, or release.
- No change to REQ-12101..12109, ADR-0009, existing Knowledge/Source/Validation contracts, selector behavior, effective period, lifecycle eligibility, receipt ownership, or error semantics.
- No retroactive evidence creation.

## Acceptance criteria

- The amended Contract/Schema defines all three ET-048 preflight gaps without implementation interpretation.
- The two artifact references cannot represent absolute paths, traversal, an ID mismatch, platform-specific escape forms, or a symlink/indirect escape.
- `manifest_digest` has exactly one self-reference exclusion and deterministic canonical material.
- Amendment links are explicit and do not conflict with ADR-0009 or REQ-12101..12109.
- `git diff --check`, Markdown whitespace, cross-reference, and Contract/Schema validation checks pass.

## Required follow-on review

The resulting amendment requires a new independent Contract/Schema amendment IR. ET-048 MUST remain blocked before, during, and after this work order until that IR explicitly authorizes a new preflight evaluation.
