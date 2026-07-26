# RCR-005 / ADR-0010 - Manifest Amendment Decision Package

| Field | Value |
|---|---|
| Status | Ready for independent review |
| Decision scope | Contract/Schema amendment decision only |
| Inputs | ET-047 Contract/Schema; ADR-0009; ET-048 preflight record; RCR-005 |
| Output | Recommended amendment boundary and a separately authorized ET-047-A work order |

## Gap-to-decision traceability

| ET-048 preflight gap | RCR-005 requirement | ADR-0010 decision | Future amendment artifact |
|---|---|---|---|
| No fixed manifest authority location | RCR-005-A | Exact package-relative constant | Contract + manifest schema metadata/description |
| No safe Knowledge/Source artifact references | RCR-005-B | Two ID-bound portable artifact references and closed filesystem policy | Manifest schema + Contract validation rules |
| Self-referential, non-canonical digest | RCR-005-C | SHA-256 over JCS with top-level digest excluded | Contract + manifest schema description/examples |

## Risk assessment

| Risk | Rating | Mitigation |
|---|---|---|
| Runtime chooses an authority from its environment | R1 | One package-relative contract constant; no discovery or override. |
| A reference escapes the repository or becomes a local identity | R1 | Exact ID-derived syntax, lexical rejection, root containment, regular-file requirement, and reject-all-symlink-chain policy. |
| Digest validates a differently interpreted manifest | R1 | RFC 8785 JCS, UTF-8, SHA-256, and a single named exclusion. |
| Amendment changes previously accepted selector/receipt semantics | R2 | Explicitly retain ADR-0009 and REQ-12101..12109; scope is materialization only. |
| Contract change leaks into ET-048 without review | R1 | ET-047-A and a new independent IR are mandatory; ET-048 stays blocked. |

## Compatibility, migration, and rollback boundary

The amendment is additive and versioned. It may supersede only the unimplemented KREP manifest 1.0 Contract/Schema artifacts through explicit amendment links; it must not alter existing Knowledge, Source Registry, validation, request, response, receipt, selector, or error semantics. Because no runtime or manifest instance has been created, there is no data migration. Rejection or rollback removes the proposed amendment artifacts only and leaves ET-048 blocked.

## Conformance conditions for the future amendment

The amendment must show all of the following before it may be approved:

- a unique amendment relationship to RCR-005 and ADR-0010;
- exact representation of the fixed manifest location and the two ID-bound references;
- an unambiguous JCS/SHA-256 exclusion rule;
- no conflict with ADR-0009 or REQ-12101..12109;
- no requirement, runtime, dependency, API, network, or release change; and
- Contract/Schema-only validation evidence, including synthetic digest and invalid-reference examples.

## Recommendation

Approve RCR-005 and ADR-0010 for the limited purpose of authorizing ET-047-A. Do not accept or execute ET-048. A future review must independently verify the amended Contract/Schema before ET-048 can leave its preflight gate.
