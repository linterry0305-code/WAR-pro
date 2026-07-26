# ET-046 - Knowledge Repository Discovery and Requirement/ADR Authorization Package

| Field | Value |
|---|---|
| Status | Completed - discovery and authorization preparation only; ready for IR-039 review |
| Date | 2026-07-24 |
| Baseline inspected | `HEAD`, `main`, `origin/main`, and `v0.1.0^{}` -> `434cf37c06c7f8652a28f9cda9fa30b99646c365` |
| Branch / upstream | `main` tracking `origin/main` |
| Scope | Discovery, Boundary Specification, and requirement/ADR authorization proposal; no implementation authorization |

## Scope

- Verify the release baseline and safely inspect tracked working-tree state with `git status --short --untracked-files=no`.
- Discover reusable Knowledge, Source Registry, validation, and governance foundations.
- Create the Boundary Specification, discovery/authorization package, and a Proposed ADR.
- Classify REQ-12101..12109 without registering them in DOC-004 or GOV-001.

## Discovery findings

1. KNO-V11-001, KSR-V11-001, and KNO-V11-PIPE-001 provide immutable identity, source governance, and deterministic pair validation, but none provides membership, manifest resolution, or retrieval.
2. `knowledge_id` and exact `topic` are available existing fields. `source_id` is available only in the Source Registry; the existing Knowledge-to-Source relationship is canonical-locator matching. The manifest must therefore declare the pair rather than infer it.
3. `effective_from` and `effective_to` exist but are optional and have no approved missing-bound/end-point query policy.
4. A repository receipt can be additive only if its field ownership is mapped to existing authorities; it cannot duplicate Knowledge or Validation Report semantics.
5. The bounded file-backed option preserves v1.0 and keeps retrieval outside `ResearchBuilder`; no generic repository is justified.

## Boundary decisions

The proposed boundary is recorded in `docs/knowledge-repository-boundary-specification.md`. It defines fixed-manifest membership, read-only declared-path loading, one authoritative validation invocation, deterministic receipts/findings, no-network behavior, and fail-closed handling. It explicitly prohibits scanning, caller paths, mutation, source acquisition, ranking, interpretation, persistence, public APIs, and any `wheelhouse/` operation.

## Requirement and ADR recommendation

- Ready for formal RCR preparation: REQ-12101, REQ-12102, REQ-12104, REQ-12106, REQ-12107, REQ-12108, and REQ-12109.
- Still requiring a product/architecture decision before final RCR wording: REQ-12103 (selector, effective-period, lifecycle, and ambiguity semantics) and REQ-12105 (receipt responsibility matrix).
- ADR-0009 is created as **Proposed** only. It does not authorize requirements, schemas, runtime work, or ET-047.

## Open questions

1. Effective-date matching for missing bounds and inclusive endpoints.
2. Default eligible lifecycle states and any explicit override policy.
3. Exact topic matching/case policy and manifest binding for `source_id`.
4. Receipt field ownership, snapshot/reference treatment, and error-code namespace.
5. Fixed-path normalization and symlink handling across supported platforms.

## Non-goals

- No code, API, schema, runtime, dependency, test, manifest, receipt, fixture, catalog, traceability, release, tag, push, or commit change.
- No formal registration of REQ-12101..12109.
- No ET-047 work and no use or renumbering of ET-043.
- No reading, listing, hashing, inferring, or modification of `wheelhouse/`.

## Deliverables

- `docs/knowledge-repository-boundary-specification.md`
- `docs/knowledge-repository-discovery-and-authorization-package.md`
- `adr/ADR-0009-propose-bounded-file-backed-knowledge-repository.md`
- `adr/ADR-INDEX.md` (ADR-0009 registered as Proposed)
- This ET record.

## Verification

| Check | Result |
|---|---|
| Baseline alignment | Pass - all four references resolve to `434cf37c06c7f8652a28f9cda9fa30b99646c365`. |
| Safe working-tree inspection | Pass - only `git status --short --untracked-files=no` was used; two pre-existing tracked document modifications were observed. |
| REQ-12101..12109 catalog/traceability absence | Pass - candidate IDs remain absent from DOC-004 and GOV-001. |
| Markdown hygiene / cross references | Pass - `git diff --check`, trailing-whitespace, and cited-artifact existence checks passed. |
| Regression | Not run: this ET changes Markdown governance/planning documents only, with no executable code, schema, dependency, configuration, test, or release artifact change. |

## IR recommendation

Submit **IR-039 - ET-046 Knowledge Repository Discovery and Requirement/ADR Authorization Review**. IR-039 should approve only the discovery evidence, Boundary Specification, and proposed authorization path. It must not treat ADR-0009 or REQ-121xx as accepted/registered, and must not authorize ET-047 until the RCR/ADR decisions are formally approved.
