# Knowledge Repository Discovery and Requirement/ADR Authorization Package

## Document metadata

| Field | Value |
|---|---|
| Document ID | KREP-V02-DISCOVERY-001 |
| Version | 0.1.0-proposed |
| Status | Discovery complete; authorization proposal only |
| Related work | ET-046; IR-038; ADR-0009 (Proposed) |
| Baseline inspected | `v0.1.0^{}` / `main` / `origin/main` -> `434cf37c06c7f8652a28f9cda9fa30b99646c365` |

## Discovery conclusion

The repository contains implemented, versioned Knowledge Record, Source Registry Entry, and deterministic pair-validation foundations, but no repository membership contract, manifest, receipt, or retrieval workflow. A bounded file-backed repository is therefore a new additive capability rather than a refactor of existing runtime behavior. Its responsibility can be isolated cleanly from `ResearchBuilder` and from the frozen v1.0 path.

## Reusable foundations

| Existing authority | Reuse | Boundary that remains unchanged |
|---|---|---|
| KNO-V11-001 / `knowledge_record.schema.json` | Knowledge identity, version, lifecycle, references, coverage, gaps, effective dates, and content hash. | Does not authorize retrieval or repository membership. |
| KSR-V11-001 / source Registry schema | Source identity, lifecycle, canonical locator, terms, verification, and metadata hash. | Does not fetch or expose source content. |
| KNO-V11-PIPE-001 / `KnowledgeValidationPipeline` | Read-only pair validation and deterministic ordered findings. | Does not resolve selectors or repair inputs. |
| KNO-V11-REPORT-001 | Versioned validation-report shape and statuses. | Does not become a repository receipt. |
| ADR-0006 / ADR-0008 | ADR lifecycle, compatibility governance, closed local runtime/schema behavior. | Does not authorize a new manifest, receipt, or implementation. |

## Field mapping and discovery findings

| Proposed selector / output | Existing evidence | Conclusion |
|---|---|---|
| `knowledge_id` | KNO-V11-001 defines stable immutable `knowledge_id` and `version`. | Ready for a manifest selector. |
| Exact `topic` | Knowledge schema defines a string `topic`, but no normalization, taxonomy, or ranking rule. | Exact-match-only is feasible; normalization must stay out of v0.2 unless separately authorized. |
| `source_id` | Source Registry has `source_id`; Knowledge references use locator matching, not `source_id`. | A manifest must declare the approved pair; no inference from arbitrary records is allowed. |
| Effective period | Knowledge schema has optional `effective_from` and `effective_to`; no normative missing-bound or endpoint semantics exist. | Not ready for a formal acceptance criterion until an explicit selection policy is chosen. |
| Citation, coverage, gaps | Authoritative in Knowledge Record. | Receipt may preserve/refer to them but cannot redefine them. |
| Validation state and findings | Authoritative in the Validation Report. | Repository must invoke ET-020 and require `valid`; it cannot duplicate checks. |

## Risks and required controls

| Risk | Rating | Control before implementation |
|---|---|---|
| Effective-date and lifecycle default ambiguity | R2 | RCR-approved decision table with examples and fail-closed cases. |
| Receipt duplicates existing record semantics | R2 | Field-level responsibility matrix and versioned receipt contract review. |
| Source identity is inferred from unapproved artifacts | R2 | Manifest-declared pair binding only; no directory scan or fallback. |
| Fixed paths behave inconsistently across platforms | R2 | ET-048 fixture evidence for normalization, traversal, symlink, and blocked-network behavior. |
| Candidate IDs are treated as approved requirements | R2 | Keep them out of DOC-004 and GOV-001 until RCR approval. |

## Requirement authorization recommendation

### Ready to enter the formal RCR package

`REQ-12101`, `REQ-12102`, `REQ-12104`, `REQ-12106`, `REQ-12107`, `REQ-12108`, and `REQ-12109` have a bounded intent, observable acceptance direction, and a clear existing authority. Their final normative wording must preserve the Boundary Specification.

### Requires a decision before formal requirement baseline

| Candidate | Blocking discovery decision | Recommendation |
|---|---|---|
| REQ-12103 | Exact topic semantics; manifest-to-`source_id` binding; effective-date inclusivity and absent-bound behavior; ambiguity result. | Keep as a proposed RCR item, but do not approve its final wording until the decision table is accepted. |
| REQ-12105 | Receipt field ownership and whether fields are embedded snapshots or authoritative references. | Keep as a proposed RCR item, but do not approve its final wording until the responsibility matrix is accepted. |

### Authorization sequence

1. Product Owner and Architecture Review decide the four open selector/lifecycle questions and approve or revise ADR-0009.
2. Submit one RCR that contains the refined REQ-12101..12109 baseline, impact assessment, proposed specification targets, and DOC-004/GOV-001 registration plan.
3. Only after RCR approval, update authoritative requirements, catalog, traceability, and the ADR status as appropriate.
4. Only after those document changes are reviewed may ET-047 define the manifest/receipt contract and schemas. ET-048 implementation remains unauthorized.

## Non-goals

No production code, manifest, receipt schema, fixture corpus, API, database, search, network access, source acquisition, dependency change, test change, ResearchBuilder integration, or release work is authorized by this package.

## Traceability

KREP-V02-BOUNDARY-001; V02-PLAN-001; V11-ARCH-CHARTER-001; KNO-V11-001; KSR-V11-001; KNO-V11-PIPE-001; KNO-V11-REPORT-001; GOV-003; ADR-0006; ADR-0008.
