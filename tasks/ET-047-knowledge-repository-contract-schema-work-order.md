# ET-047 - Knowledge Repository Contract / Schema Work Order

| Field | Value |
|---|---|
| Status | Authorized - pending execution and independent IR-042 review |
| Date | 2026-07-24 |
| Version target | v0.2.0 |
| Prerequisites | ADR-0009 Accepted; REQ-12101..12109 authorized and registered; IR-041 completed |
| Scope | Contract and schema design only; no product implementation authority |
| Follow-on status | ET-048 remains unauthorized pending ET-047 completion and IR-042 approval |

## Purpose

Define the versioned, machine-verifiable contract boundary for the bounded file-backed, read-only Knowledge Repository approved by ADR-0009. The work SHALL translate REQ-12101..12109 into deterministic request, response, selector, receipt, error, and validation contracts without creating runtime behavior.

## Inputs

- REQ-12101 through REQ-12109 in `spec/04-requirements-catalog.md`.
- ADR-0009, including its accepted selector, lifecycle, receipt-ownership, no-network, and fail-closed decisions.
- `spec/governance/traceability-matrix.md` and GOV-003 as the authorized traceability baseline.
- Existing Knowledge, Source Registry, and validation contracts only as authoritative reference boundaries; their semantics SHALL NOT be duplicated or redefined.

## In scope

1. Knowledge Repository Contract describing responsibilities, versioning, inputs, outputs, ownership, compatibility, and prohibited behavior.
2. Request Schema and Selector Contract, including exact `knowledge_id`, optional exact `topic`, manifest-bound exact `source_id`, and date-only `effective_on` semantics.
3. Response Schema for successful and fail-closed terminal outcomes.
4. Receipt Schema for the ADR-0009 hybrid receipt model, including field ownership and reference-versus-snapshot boundaries.
5. Error Contract with deterministic result codes and ordered, non-sensitive findings.
6. Validation Rules that specify contract-level structural and semantic validation, including fail-closed behavior.
7. JSON Schema artifacts and Contract Documentation that make the defined contracts independently verifiable.
8. Requirement-to-contract traceability for every REQ-12101..12109.

## Required design rules

- **Fail-closed:** invalid input, missing or invalid manifest evidence, zero or multiple eligible matches, overlapping effective periods, incomplete date bounds for date-filtered selection, invalid lifecycle, inconsistent bindings, and validation failure SHALL produce a terminal failure outcome; no fallback is allowed.
- **Deterministic:** selectors are exact; output ordering, error/result codes, and findings order must be specified. Ranking, priority, latest-wins, fuzzy matching, implicit normalization, and arbitrary selection are prohibited.
- **Single Source of Truth:** the manifest owns membership and selector resolution; Knowledge, Source Registry, and Validation Report contracts remain authoritative for their own domain semantics. The receipt is additive evidence, not a content archive or a second truth source.
- **No network:** the contract SHALL neither require nor permit network acquisition or refresh during resolution or validation.
- **Privacy and portability:** receipts and errors SHALL NOT carry source content, absolute paths, secrets, sensitive environment data, or unsupported claims of completeness, currentness, compatibility, or zero vulnerabilities.
- **Compatibility:** existing v0.1 contracts and their versions remain unchanged. Any new schema must state its own versioning and compatibility policy.

## Deliverables

- Knowledge Repository Contract.
- Request Schema.
- Response Schema.
- Receipt Schema.
- Selector Contract.
- Error Contract.
- Validation Rules.
- JSON Schema artifacts.
- Contract Documentation, including field ownership, examples limited to synthetic/non-runtime data, compatibility rules, and REQ-12101..12109 traceability.
- ET-047 execution record stating evidence, boundaries, and verification outcomes.

## Explicitly out of scope

- Runtime behavior, file I/O, manifest loading, repository implementation, fixtures, or tests of an implementation.
- Knowledge/Source Registry integration, Validation/Validator integration, ResearchBuilder integration, API/UI/CLI work, database work, external sources, scheduling, or network access.
- Changes to existing domain contracts, schemas, runtime, code, dependencies, configuration, tests, or release artifacts.
- Product release, commit, push, tag, or publication.
- Any `wheelhouse/` listing, reading, hashing, inference, modification, or operational action.
- ET-048 execution or authorization.

## Acceptance criteria

1. Every REQ-12101..12109 is explicitly covered by one or more contract clauses and traceability references, with no unsupported requirement added.
2. All contract and schema decisions are consistent with accepted ADR-0009, including exact selectors, closed inclusive effective-date intervals, default lifecycle eligibility, hybrid receipts, no-network operation, and fail-closed handling.
3. Request, response, receipt, selector, and error contracts define required/optional fields, types, constraints, ownership, terminal outcomes, and deterministic ordering where applicable.
4. The contract prevents a second source of truth and does not duplicate or redefine Knowledge, Source Registry, or Validation Report semantics.
5. JSON Schema artifacts validate successfully against their declared draft/version and include valid/invalid contract examples or equivalent schema-level evidence.
6. Error and receipt models exclude prohibited sensitive content and unsupported assurances.
7. Contract Documentation records compatibility/versioning rules and clearly distinguishes contract design from unimplemented runtime behavior.
8. No product implementation, code, runtime, API, dependency, test, release, commit, push, tag, or publication occurs.
9. `git diff --check` and relevant Markdown/JSON Schema hygiene checks pass.

## IR-042 review checklist

- Confirm the actual Repository baseline and that ADR-0009 remains the accepted architecture authority.
- Verify full, unique REQ-12101..12109 coverage and consistency with the Requirements Catalog and Traceability Matrix.
- Verify selector, lifecycle, effective-period, ambiguity, receipt-ownership, and failure semantics conform to ADR-0009.
- Verify fail-closed, deterministic, no-network, and Single Source of Truth rules are explicit and testable at the contract level.
- Validate JSON Schema syntax, declared draft/version, cross-schema references, and required constraints.
- Confirm receipt and error schemas neither duplicate authoritative domain content nor expose prohibited data or unsupported guarantees.
- Confirm compatibility/versioning promises preserve v0.1 contracts.
- Confirm ET-047 did not implement runtime behavior or alter code, integration, API, release artifacts, or `wheelhouse/`.
- Confirm verification evidence is proportionate to schema/document changes and that any non-run regression is accurately disclosed.

## Completion boundary

ET-047 is complete only after the listed contract/schema deliverables and acceptance criteria are met. ET-048 remains blocked until IR-042 independently approves ET-047 and a separate implementation Work Order is explicitly authorized.
