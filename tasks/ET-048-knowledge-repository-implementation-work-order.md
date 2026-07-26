# ET-048 - Knowledge Repository Implementation Work Order

| Field | Value |
|---|---|
| Status | Authorized — preflight gate pending |
| Date | 2026-07-24 |
| Version target | v0.2.0 |
| Prerequisites | REQ-12101..12109 authorized; ADR-0009 Accepted; ET-047 completed; IR-042 Approved |
| Scope | Bounded file-backed, read-only Knowledge Repository implementation and tests |

## Purpose

Implement the ET-047 Knowledge Repository Contract without changing that contract, ADR-0009, existing Knowledge or Source Registry contracts, or v1.0 behavior. The implementation must resolve only fixed-manifest declarations, invoke the existing `KnowledgeValidationPipeline`, and emit one deterministic hybrid receipt for every terminal outcome.

## Authorized implementation scope

1. Load one fixed, repository-controlled manifest; reject caller-supplied paths, traversal, symlink escape, remote references, scanning, mutation, and network activity.
2. Validate request, manifest, response, and receipt data against the published ET-047 schemas.
3. Resolve exact, conjunctive selectors and inclusive effective-date eligibility from the authoritative Knowledge and Source Registry records.
4. Require exactly one manifest-declared, published/approved pair; fail closed for invalid input, unavailable or invalid manifest, invalid period, ineligible lifecycle, inconsistent binding, zero matches, and multiple matches.
5. Invoke `KnowledgeValidationPipeline` exactly once for the selected pair and produce a hybrid receipt for success and failure.
6. Add focused contract and implementation tests, including deterministic ordering, no-network operation, path rejection, no partial success, and read-only behavior.

## Preflight gate

Before creating runtime code, confirm the published Contract/Schema specifies all data needed to implement the required file-backed boundary without adding semantics:

- the one fixed manifest location;
- the declared, constrained repository-relative locations for each immutable Knowledge and Source Registry artifact;
- the canonical byte material and serialization rule used to verify `manifest_digest` without a self-referential hash.

If any item is absent, implementation SHALL stop fail-closed. The execution record must identify the gap and request a separate RCR/ADR/Contract-Schema amendment. ET-048 must not add undocumented fields, infer paths, select caller paths, invent a digest algorithm, or create a second Registry.

## Explicitly out of scope

- Requirement expansion, ADR-0009 changes, Contract/Schema changes, ResearchBuilder integration, API/UI/CLI work, network access, persistence beyond the fixed local artifacts, dependency changes, release work, and `wheelhouse/` operations.
- Commit, push, tag, or publication.

## Acceptance criteria

1. Runtime behavior conforms to every applicable clause in `docs/knowledge-repository-contract.md` and ADR-0009.
2. No implementation-defined Contract semantics are introduced.
3. Existing `KnowledgeValidationPipeline` remains the authority for Knowledge/Source validation semantics.
4. Focused tests demonstrate deterministic terminal outcomes and fail-closed behavior.
5. `pip check`, focused tests, full regression, JSON Schema validation, and `git diff --check` pass before IR-043 submission.

## IR-043 review checklist

- Verify all preflight inputs were Contract-authorized before runtime implementation began.
- Verify exact selector, effective period, lifecycle, validation, receipt, and error behavior against REQ-12101..12109 and ADR-0009.
- Verify no second Registry, network dependency, Contract drift, mutation, caller-selected path, or partial success was introduced.
- Verify focused and regression evidence, schema checks, and diff hygiene.
