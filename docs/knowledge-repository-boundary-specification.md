# Knowledge Repository Boundary Specification

## Document metadata

| Field | Value |
|---|---|
| Document ID | KREP-V02-BOUNDARY-001 |
| Version | 0.1.0-proposed |
| Status | Discovery specification; not an implementation or contract authorization |
| Owner | Knowledge Architecture Owner |
| Related work | ET-046; ADR-0009 (Proposed); V02-PLAN-001 |

## Purpose

Define the proposed boundary for a narrow, internal Knowledge Repository. Its sole job is to select declared immutable Knowledge Record and Source Registry Entry versions from a fixed local manifest, validate the selected pair, and return an auditable read-only result.

## Ownership and responsibilities

| Owner | Responsibility | Not responsible for |
|---|---|---|
| Knowledge Repository | Membership selection, deterministic selector resolution, fixed-path loading, validation invocation, and repository receipt assembly. | Content creation, lifecycle changes, source acquisition, ranking, interpretation, or persistence. |
| Knowledge Record contract | Knowledge identity, version, lifecycle, citation, coverage, gaps, and content integrity. | Repository membership or query behavior. |
| Source Registry contract | Source identity, terms, lifecycle, and governance metadata. | Fetching content or repository membership. |
| ET-020 validation pipeline | Pair validity and deterministic validation findings. | Selector resolution, manifest ownership, or input repair. |
| Future Research boundary | Optional consumption of an approved receipt after separate review. | Repository lookup, validation duplication, or source substitution. |

## Allowed inputs and outputs

### Allowed inputs

- One repository-controlled, versioned manifest at a fixed package-relative path.
- Manifest-declared package-relative artifact paths only.
- A selector limited to `knowledge_id`, exact `topic`, `source_id`, and an optional effective date, subject to the unresolved rules below.
- A caller-supplied, timezone-aware validation timestamp.

### Allowed outputs

- A read-only repository receipt containing the requested selector, selected immutable identifiers and versions, the authoritative validation report or its referenced material, citations, coverage, gaps, and deterministic repository findings.
- A deterministic fail-closed result for a missing, undeclared, invalid, unsupported, retired, ambiguous, or incompatible request.

The receipt is an envelope and reference surface. It must not restate, transform, or become authoritative for Knowledge, Source Registry, or Validation Report semantics.

## Forbidden behaviors

- Scan directories, discover arbitrary files, accept caller-controlled paths, follow an unapproved symlink, or load an undeclared artifact.
- Fetch from a network, resolve a remote schema, construct a network client, cache remote content, or persist a result.
- Create, mutate, approve, retire, deprecate, repair, substitute, rank, interpret, score, recommend, or merge Knowledge or Source Registry records.
- Bypass or duplicate the ET-020 validation pipeline.
- Read from or write to Data, Evidence, Presentation, the frozen v1.0 path, or `wheelhouse/`.
- Add a public API, database, search index, scheduler, AI capability, or generic cross-domain repository.

## Failure model: fail closed

The repository returns a success receipt only when exactly one manifest-declared Knowledge/Source pair is selected and ET-020 reports `valid`. Every other condition returns an ordered, stable, non-sensitive finding set and exposes no partial success:

| Condition | Required result |
|---|---|
| Missing selector, no match, or unsupported selector | Fail closed; no fallback. |
| Multiple eligible matches | Fail closed; report ambiguity; no arbitrary ordering choice. |
| Manifest parse, identity/version, path, hash, or pair mismatch | Fail closed; do not repair or discover an alternative. |
| Knowledge or Source lifecycle outside the approved query policy | Fail closed until a separately approved override rule exists. |
| ET-020 report other than `valid` | Fail closed while preserving the authoritative report/finding references. |
| Unsupported contract or manifest version | Fail closed; do not negotiate versions dynamically. |

## Manifest boundary

The manifest is the sole authority for repository membership and selector resolution. It may declare only immutable pair identity/version and fixed repository-relative paths plus the minimum selector index needed for deterministic resolution. It must not become a second authority for citation, coverage, gaps, lifecycle truth, validation outcome, source terms, or content hashes. Those meanings remain in their existing contracts.

The manifest schema, its hash rule, exact path normalization, symlink policy, selector matching, effective-date inclusivity, and lifecycle defaults remain open design decisions for ET-047 only after RCR/ADR approval.

## Receipt boundary

A receipt is a new additive, versioned result contract proposed for ET-047. It may identify the request, selected pair, manifest version, validation invocation, and references to authoritative facts. It shall preserve identifiers, versions, citations, coverage, gaps, and validation evidence without copying them into a second semantic source of truth. A field-level responsibility matrix is mandatory before receipt schema authorization.

## Validator boundary

The repository invokes `KnowledgeValidationPipeline` once for the selected in-memory pair and treats `overall_status == valid` as the sole admission result. The pipeline remains read-only, deterministic, and authoritative for contract, reference, citation, coverage, gap, compatibility, and Source Registry validation. The repository may add only its own membership/selector/path findings; it must neither change validation findings nor recreate validation rules.

## ResearchBuilder boundary

`ResearchBuilder` is not a repository dependency and may not perform lookup, loading, manifest resolution, or validation duplication. A future manual research-context flow may consume a receipt only through a separately approved interface review, must preserve its provenance boundary, and must not make the repository an implicit Research behavior.

## Compatibility promise

The proposed capability is additive and internal. It must not change v1.0 Data -> Evidence -> Presentation behavior, any existing Knowledge/Source/Validation schema, their published contract versions, dependencies, or identified consumer behavior. Before release, a compatibility matrix and rollback evidence must show that removing v0.2 repository artifacts leaves existing contracts and v1.0 behavior unchanged.

## Future extension boundary

External acquisition, adapters, databases, vector/search indexes, APIs, UI, scheduling, mutation workflows, lifecycle administration, AI, scoring, decision-making, and cross-domain generic repositories are separate future decisions. No such capability is implied by this boundary specification.

## Open questions

1. Does an effective-date selector match an absent `effective_from`/`effective_to`, and are endpoints inclusive?
2. What exact lifecycle set is eligible by default: published only, or an explicitly requested reviewed/deprecated state?
3. How does a source selector bind to an existing record when Knowledge references use locator matching rather than `source_id`?
4. Which receipt fields are values, snapshots, or references, and which existing contract owns each meaning?
5. What fixed-path normalization and symlink policy works consistently on supported Windows and non-Windows environments?

## Traceability

V11-ARCH-CHARTER-001; KNO-V11-001; KSR-V11-001; KNO-V11-PIPE-001; KNO-V11-REPORT-001; ADR-0006; ADR-0008; V02-PLAN-001; ET-046.
