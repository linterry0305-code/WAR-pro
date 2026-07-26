# ET-047-A - Knowledge Repository Contract/Schema Manifest Amendment Execution Record

## Document metadata

| Field | Value |
|---|---|
| Status | Complete — ready for independent IR-042-B review |
| Date | 2026-07-24 |
| Authority | RCR-005; ADR-0010 Accepted; IR-042-A Approved; ET-047-A |
| Scope | KREP-V02-CONTRACT-001 and `knowledge_repository_manifest` schema amendment only |
| Blocking state | ET-048 remains Blocked |

## Amendment delivered

1. The Contract fixes the sole manifest authority at `war_pro/knowledge_repository/manifest.json` and rejects every alternate selection mechanism.
2. Manifest-schema 1.1 adds required `knowledge_artifact` and `source_artifact` fields with portable, ID-shaped reference syntax. The Contract retains the runtime-only cross-field equality, regular-file, symlink-chain, and root-containment obligations that JSON Schema cannot prove.
3. The Contract defines `manifest_digest` exactly once: remove only the top-level `manifest_digest`, serialize the complete remainder with RFC 8785 JCS, encode as UTF-8, then calculate lowercase SHA-256.

## Synthetic Contract/Schema evidence

A structurally valid manifest entry uses `knowledge_id` `knw-value-001` with `knowledge_artifact` `artifacts/knowledge/knw-value-001.json`, and `source_id` `ksrc-book-001` with `source_artifact` `artifacts/source/ksrc-book-001.json`. A structurally invalid entry uses `artifacts/knowledge/../knw-value-001.json`; the schema rejects it. A syntactically valid but mismatched `knowledge_artifact` is also invalid under the Contract''s future runtime equality rule.

For digest material, a parsed manifest object containing `manifest_digest` is copied with that one top-level member removed. No entry, array, version, identity, or other member is omitted. RFC 8785 JCS determines member serialization; UTF-8 bytes of that result are the only SHA-256 input. This is contract evidence, not a runtime digest calculation or a materialized manifest.

## Scope boundary

No runtime, loader, file I/O, materialized manifest, artifact access, fixture, implementation test, Registry/Validator integration, API, dependency, network behavior, requirement change, commit, push, tag, or release action was performed. No action authorizes ET-048 to resume.

## Traceability

REQ-12101, REQ-12102, REQ-12106, RCR-005, ADR-0010, ET-047-A, and GOV-001. REQ-12103 through REQ-12105 and REQ-12107 through REQ-12109 remain unchanged; the amendment does not reinterpret them.

## Required follow-on

Submit this amendment to independent IR-042-B. ET-048 MUST remain Blocked regardless of this execution record until that review approves the amended Contract/Schema and a new preflight evaluation authorizes resumption.
