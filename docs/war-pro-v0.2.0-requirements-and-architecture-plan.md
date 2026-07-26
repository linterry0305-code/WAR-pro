# WAR Pro v0.2.0 Requirements and Architecture Plan

## Document metadata

| Field | Value |
|---|---|
| Document ID | V02-PLAN-001 |
| Status | Draft for Architecture / Product / IR review; no implementation authorization |
| Date | 2026-07-24 |
| Release baseline | `v0.1.0^{}` / `main` / `origin/main` -> `434cf37c06c7f8652a28f9cda9fa30b99646c365` at planning inspection |
| Scope | Requirements and architecture planning only |
| Related work | ET-045; ET-039 through ET-044; IR-034 through IR-037-R1 |

## Planning baseline and constraints

WAR Pro v1.0 remains immutable. Existing v1.1 contract foundations are additive and already provide versioned Knowledge Records, Source Registry entries, validation reports, Aggregation records, and Research Records. They do not provide a Knowledge Repository or a user-operable retrieval workflow.

This plan does not change the v1.0 product path, runtime code, schemas, dependency closure, tests, APIs, release artifacts, tags, or remotes. It neither reads nor makes assertions about `wheelhouse/`; its existing local, untracked, intentionally-visible policy remains unchanged. ET-043 remains reserved exclusively for Windows `pytest-cache` environment maintenance.

### Planning observations requiring separate reconciliation

`spec/governance/traceability-matrix.md` records REQ-11801..11808 and REQ-12001..12008 as closed through IR-021 and IR-023. DOC-004 currently calls those two blocks authorized but not implemented. This is a documentation-status inconsistency, not an authorization to revise either record here. A separately scoped catalog-status reconciliation is deferred maintenance work and is not part of v0.2.

## Problem statement

The repository has governed, validated Knowledge and Source Registry contracts, but a user or downstream component cannot yet retrieve a declared immutable Knowledge version by identifier, topic, source, or effective period. The result is that the existing v1.1 foundations are validated inputs rather than an operable research-context capability.

v0.2 should close that narrow usability gap with a deterministic, read-only Knowledge Repository boundary. It must make coverage, gaps, citation, lifecycle, version, and validation state inspectable; it must not add market-data acquisition, interpretation, advice, AI, scoring, recommendations, scheduling, or an external API.

### Success criteria

1. A caller can deterministically retrieve only declared Knowledge versions through a fixed, auditable repository boundary.
2. Invalid, unsupported, ambiguous, missing, deprecated, or incompatible inputs fail closed with structured, non-sensitive findings.
3. Every returned result retains the existing Knowledge Record and Source Registry identities, versions, citations, coverage, gaps, and validation evidence.
4. The v1.0 Snapshot -> Evidence -> Morning Report path and existing v1.1 contract semantics remain unchanged.
5. The capability can be tested without network access, external data retrieval, a database, or a new runtime dependency.

## Candidate capability groups

| Candidate | User value | Architecture fit | Dependency / schema / API impact | Testability | Compatibility / migration risk | Governance complexity | Recommendation |
|---|---|---|---|---|---|---|---|
| A. Read-only Knowledge Repository | Makes existing cited Knowledge discoverable and reusable instead of document-only. | Directly implements the unbuilt Knowledge Repository named by V11-ARCH-CHARTER-001. | New additive repository/manifest contract; internal Python interface only; no v1.0 contract change. | High: fixed fixtures and deterministic queries. | Low: no migration if the first store is fixture/file-backed and versioned. | Medium: lifecycle, immutability, provenance, and error receipts need review. | Must Have. |
| B. Source Registry resolver and admission boundary | Lets retrieval prove the linked source record and lifecycle state rather than treating citations as free text. | Reuses the existing ET-019 Source Registry and ET-020 validation boundary. | Reuses existing contracts; no new network interface. | High: valid, retired, mismatched, and missing-pair fixtures. | Low: additive; must not alter source semantics. | Medium. | Must Have, as part of A rather than a separate system. |
| C. Manual research-context assembly | Lets a user select a validated Knowledge/Source pair and receive a factual, coverage-aware context receipt. | Fits the charter's manual-before-scheduled rule and Research's read-only boundary. | New additive receipt contract only if A/B prove stable; no API. | High: deterministic fixture tests. | Medium: avoid duplicating Research Record or Presentation rules. | Should Have, after the repository boundary. |
| D. Approved external source adapters and historical/macro/news ingestion | Expands attributable context. | Roadmap-aligned, but needs source approval, fresh provenance evidence, and Data-boundary design. | New source contracts, adapters, data lifecycle, and likely compatibility review. | Medium; external failure modes increase evidence burden. | Medium to high. | High. | Deferred to the existing v1.1 theme. |

## Recommended v0.2 scope

### Must Have

- A versioned, read-only Knowledge Repository contract and a fixed local manifest/catalog describing admissible Knowledge and Source Registry artifacts.
- Deterministic lookup by `knowledge_id`, topic, source identity, and effective period, with an explicit ambiguity rule.
- Mandatory validation of every candidate Knowledge/Source pair through the existing validation boundary before it is returned.
- A structured repository receipt that exposes identity, requested selector, selected immutable versions, validation outcome, citations, coverage/gaps, and deterministic findings.
- Closed-path loading, no network I/O, fail-closed errors, focused tests, compatibility evidence, and full-regression evidence.

### Should Have

- A manual, read-only research-context assembly command/service using repository receipts, only after its contract and non-duplication boundary are approved.
- A small fixture corpus showing published, deprecated, retired, invalid, missing, and ambiguous cases.

### Deferred / out of scope

- Source acquisition, adapters, persistence/database, search index/vector store, scheduler, web/API, authentication, AI, Five Wisdom, scoring, portfolio/risk, decision/recommendation, backtesting, and automated action.
- Any mutation of Knowledge or Source Registry lifecycle, hidden source substitution, generic merged market model, or changes to Data, Evidence, Presentation, Aggregation, or Research contract semantics.
- Dependency changes, `wheelhouse/` operations, and ET-043.

## Proposed requirement group

`REQ-12101..12109` is unused in the inspected Markdown specifications and is the proposed next additive block. These are **planning identifiers only** until a separate requirement-change authorization registers them in DOC-004 and GOV-001. They do not modify or supersede REQ-110xx..120xx.

| ID | Intent | Acceptance criteria | Evidence | Non-goals | Compatibility expectation |
|---|---|---|---|---|---|
| REQ-12101 | Define a versioned read-only repository contract. | Fixed contract ID/version, declared inputs/outputs, no mutation operation. | Contract, schema, tests, IR. | Database or CRUD service. | No existing contract field changes. |
| REQ-12102 | Admit only declared immutable Knowledge/Source pairs. | Manifest references fixed identities/versions and rejects duplicates or undeclared paths. | Manifest fixtures and negative tests. | Discovering arbitrary files. | Existing content hashes remain authoritative. |
| REQ-12103 | Provide deterministic selector lookup. | Same catalog and selector yield the same ordered result or the same failure. | Ordering/ambiguity tests. | Relevance ranking or semantic search. | Additive internal interface only. |
| REQ-12104 | Validate before return. | Existing validation pipeline reports `valid`; all other outcomes fail closed. | Validator integration tests. | Reimplementing validation. | ET-020 semantics remain the source of truth. |
| REQ-12105 | Preserve attribution and limitations. | Returned receipt contains immutable IDs, versions, citations, coverage, gaps, and validation evidence. | Receipt contract/tests. | Interpretation or trust scoring. | No rewriting upstream artifacts. |
| REQ-12106 | Enforce closed-path/no-network behavior. | Only fixed repository-relative paths load; network construction is blocked in tests. | Path and no-network tests. | Remote fetch or caller-selected files. | Preserves ADR-0008 closed-path policy. |
| REQ-12107 | Fail closed with deterministic observability. | Missing, invalid, retired, unsupported, and ambiguous requests emit stable codes/findings with no sensitive paths. | Error matrix/tests. | Silent fallback or repair. | Existing error contracts unchanged. |
| REQ-12108 | Preserve v1.0 and existing v1.1 boundaries. | No modification to frozen v1.0 path; no second validation, Research, or Presentation rule source. | Impact assessment, diff review, regression. | Integration into Morning Report. | Existing contract versions remain supported. |
| REQ-12109 | Prove release-safe compatibility. | Focused suite, full regression, schema validation, and documented rollback/compatibility result pass. | ET/IR evidence. | Data migration. | Additive rollback is removal of v0.2 artifacts only. |

## Architecture options

### Option A — bounded file-backed repository with manifest (recommended)

Components: a fixed repository manifest; immutable Knowledge and Source Registry artifacts; a repository loader/query service; existing ET-020 validation pipeline; and a repository receipt formatter. The loader may consume only repository-relative declared paths. The query service is a narrow internal interface, not a public API.

Data flow: selector -> manifest -> declared pair -> existing validator -> deterministic receipt or fail-closed finding. Knowledge and Source Registry remain independent inputs; returned data is read-only. Error handling uses stable codes and ordered findings. Tests use a local fixture corpus, blocked network construction, path-injection cases, and regression.

Schema strategy: add a versioned manifest/receipt schema only after ET-046 authorizes the requirement baseline. Reuse Knowledge, Source Registry, and Validation Report schemas unchanged. Compatibility is additive; a v0.2 consumer is optional and no data migration is needed.

### Option B — embed lookup logic in `ResearchBuilder` (rejected)

This minimizes new files but couples storage/selection to the Research boundary and risks duplicating validation and provenance rules. It also turns a reusable repository concern into an implicit Research behavior. It violates the charter's component separation and makes later API/UI work harder to govern.

### Option C — generic repository for all future content (rejected/deferred)

A generic repository could eventually host Knowledge, market data, news, and strategy records. However, it would prematurely unify domains with different provenance, lifecycle, licensing, retention, and validation semantics. The v1.1 charter explicitly directs source-specific contracts before a generic merged model. This option has the highest migration and governance cost.

## Architecture decision draft

**ADR draft: Adopt a bounded, file-backed, read-only Knowledge Repository for v0.2.**

Decision: Subject to ET-046 authorization, implement Option A as an additive internal boundary. Reuse existing Knowledge Record, Source Registry, and validation contracts unchanged. The new manifest is the sole selection index; no other module may infer or scan repository membership. The repository may not fetch, mutate, rank, interpret, or persist content.

Consequences: v0.2 obtains an operable manual research-input capability with low dependency and migration risk. Future adapters, a database, search, API, scheduler, and user interface remain separate decisions. A versioned manifest or receipt schema requires compatibility review; existing schemas must not be repurposed.

### Reuse and single-source rules

- Reuse the existing Knowledge Record, Source Registry, validation-report, Aggregation, and Research contracts; do not copy their structural or semantic rules.
- The ET-020 validation pipeline remains the only authority for Knowledge/Source validity.
- The manifest is the only authority for repository membership and selector resolution; it must not become a second source for citation, lifecycle, coverage, gap, hash, or source semantics.
- `war_pro/data`, `war_pro/evidence`, and `war_pro/presentation` are prohibited areas. `war_pro/research` may consume a receipt only after a separate interface review; it must not absorb repository responsibilities.

### Risks requiring discovery/spikes

| Risk | Discovery ET evidence needed before implementation |
|---|---|
| Existing contracts cannot express effective-period selection without a semantic ambiguity. | Field-level selector mapping and examples against existing contract fields; no invented field. |
| A receipt duplicates Research Record or Validation Report semantics. | Responsibility matrix comparing each proposed receipt field with authoritative contract owners. |
| Manifest path rules create traversal or platform inconsistency. | Fixed-path prototype with path-normalization, symlink policy, and blocked-network tests. |
| Published/deprecated/retired lifecycle handling lacks a product choice. | Product decision matrix for query defaults and explicit override behavior. |

## Execution plan

ET-043 is deliberately absent: it remains reserved. ET-045 is the next available planning number. Each implementation task requires a separately approved predecessor and its own IR gate.

| Phase | ET | Goal / scope | Deliverables | Verification | Dependencies / IR gate |
|---|---|---|---|---|---|
| Discovery / Architecture | ET-045 | Record v0.2 problem, options, proposed requirements, and release plan. Non-goal: implementation or requirement authorization. | This plan and ET-045 record. | Markdown hygiene, references, unused-ID check. | None; IR-038 reviews planning only. |
| Discovery / Authorization | ET-046 | Run selector, receipt, lifecycle, and responsibility-matrix spikes; request formal requirement/ADR approval if evidence supports it. Non-goal: production repository. | RCR/ADR package, field mapping, risk decisions. | Contract-source comparison; no code beyond disposable discovery only if explicitly authorized. | IR-039; depends on IR-038 approval. |
| Contract / Schema | ET-047 | Define versioned manifest and receipt contracts and compatibility policy. Non-goal: existing-contract modification or public API. | Specifications, schemas, GOV-001/DOC-004 updates after approval. | Schema syntax, ID uniqueness, compatibility matrix. | IR-040; depends on ET-046 authorization. |
| Implementation | ET-048 | Implement bounded loader/query service with declared fixed paths. Non-goal: remote access, mutation, database, indexing, or `wheelhouse/`. | Internal module, fixture corpus, focused tests. | No-network, path, deterministic lookup, negative tests. | IR-041; depends on ET-047. |
| Integration | ET-049 | Integrate existing validator and create repository receipt. Non-goal: duplicate validation or modify Research/Presentation. | Validation adapter, receipt, error matrix, tests. | Validation reuse proof, deterministic findings, compatibility tests. | IR-042; depends on ET-048. |
| Optional usability | ET-050 | Add manual research-context assembly only if ET-049 shows a distinct non-duplicating boundary. | Approved command/service and docs, or a recorded deferral. | Manual-flow fixtures, no-network, no-v1.0-impact evidence. | IR-043; depends on ET-049 and Product Owner confirmation. |
| Integration / Release | ET-051 | Consolidate regression, compatibility, traceability, security/freshness evidence, and rollback evidence. | Release candidate review package. | Focused tests, full regression, `pip check`, schema checks, diff hygiene. | IR-044; depends on completed in-scope ETs. |
| Release readiness | ET-052 | Make a v0.2 release recommendation only; no publication action. | Release readiness declaration/checklist. | All gates below and clean approved scope. | IR-045 / explicit Release Manager approval. |

## v0.2 release gate

Release readiness is met only when all approved in-scope requirements have GOV-001 traceability, each implementation ET has an approved IR, contracts/schemas have version and compatibility evidence, no frozen v1.0 contract changes exist, no network or unauthorized source access occurs, focused and full regression pass, `pip check` and `git diff --check` pass, dependency-security/freshness evidence meets ET-041 cadence or has an explicitly accepted risk, and rollback is documented and exercised as applicable. Tagging, pushing, and GitHub release creation remain separate, explicitly authorized operations.

## Traceability

V11-ARCH-CHARTER-001; ROADMAP-001; `docs/war-pro-future-engineering-backlog.md`; KNO-V11-001; ET-018 through ET-028 / IR-013 through IR-023; ET-039 through ET-044; IR-034 through IR-037-R1; ADR-0008; DOC-004; GOV-001.
