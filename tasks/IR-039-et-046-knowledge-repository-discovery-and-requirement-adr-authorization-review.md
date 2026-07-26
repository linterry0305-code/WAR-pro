# IR-039 - ET-046 Knowledge Repository Discovery and Requirement/ADR Authorization Review

## Document metadata

| Field | Value |
|---|---|
| Status | Approved with authorization boundaries |
| Review type | Architecture, Technical Lead, Requirements, ADR, and Governance Review |
| Date | 2026-07-24 |
| Reviewed ET | ET-046 - Knowledge Repository Discovery and Requirement/ADR Authorization Package |
| Baseline verified | `HEAD`, `main`, `origin/main`, and `v0.1.0^{}` -> `434cf37c06c7f8652a28f9cda9fa30b99646c365` |
| Branch / upstream | `main` / `origin/main` |
| Decision scope | Discovery and authorization-path review only; no formal requirement or implementation approval |

## Evidence reviewed

- `tasks/ET-046-knowledge-repository-discovery-and-requirement-adr-authorization-package.md`
- `docs/knowledge-repository-boundary-specification.md`
- `docs/knowledge-repository-discovery-and-authorization-package.md`
- `adr/ADR-0009-propose-bounded-file-backed-knowledge-repository.md`
- `adr/ADR-INDEX.md`
- KNO-V11-001, KSR-V11-001, KNO-V11-PIPE-001, KNO-V11-REPORT-001
- GOV-003, ADR-0006, ADR-0008, V02-PLAN-001, and IR-038

The tracked working tree was inspected only with `git status --short --untracked-files=no`. It showed ET-046's tracked ADR Index update plus the pre-existing modifications to the v1.0 release declaration and DOC-004. No untracked path was enumerated; no `wheelhouse/` path or content was read, listed, hashed, modified, or inferred.

## Findings

1. **The discovery conclusion is supported.** Existing contracts provide immutable Knowledge identity, Source Registry governance, and deterministic pair validation, but do not provide membership, fixed-path loading, selector resolution, repository receipts, or a retrieval workflow.
2. **The proposed boundary is proportionate.** The repository is restricted to manifest-declared immutable pairs, one validation invocation, read-only receipt assembly, deterministic outcomes, and fail-closed errors. It excludes scanning, caller-selected paths, network access, persistence, mutation, ranking, interpretation, public APIs, generic repositories, and v1.0 changes.
3. **Single-source responsibility is preserved.** The manifest is limited to membership and selector resolution; Knowledge Record, Source Registry Entry, and Validation Report retain their existing semantic authority. `ResearchBuilder` remains outside the lookup and validation boundary.
4. **ADR-0009 is correctly non-authoritative.** It is indexed as Proposed and expressly does not authorize requirements, contracts, schemas, runtime work, or ET-047.
5. **Candidate requirements remain correctly unregistered.** REQ-12101 through REQ-12109 are absent from DOC-004 and GOV-001. No requirement was silently made normative through planning documentation.
6. **Two decisions remain material.** Effective-period/lifecycle/ambiguity semantics and receipt field ownership are not defined by existing contracts. ET-046 records them honestly rather than inventing behavior; they must be decided in the RCR/ADR approval stage.

## Requirement authorization review

| Candidate group | Review result | Gate |
|---|---|---|
| REQ-12101, 12102, 12104, 12106, 12107, 12108, 12109 | Suitable for formal RCR drafting. | Final wording and registration require RCR approval under GOV-003. |
| REQ-12103 | Not ready for final normative wording. | Approve an explicit selector decision table first: exact topic, source binding, effective-date bounds, lifecycle eligibility, and ambiguity outcome. |
| REQ-12105 | Not ready for final normative wording. | Approve a receipt responsibility matrix before defining a receipt contract or schema. |

## Governance decision

**Approved with authorization boundaries.**

- **ET-046 may be marked Closed.** Its discovery, Boundary Specification, candidate classification, and Proposed ADR comply with the authorized scope.
- **ADR-0009 remains Proposed.** This review does not accept or supersede it.
- **REQ-12101..12109 remain candidates.** This review does not register them in authoritative requirements, DOC-004, or GOV-001.
- **ET-047 and ET-048 remain unauthorized.** Neither contract/schema work nor implementation may begin on this decision alone.

## Required next authorization

Create a dedicated RCR/ADR decision package that resolves the two outstanding decisions and, if approved, formally authorizes the refined REQ-12101..12109 baseline plus its catalog/traceability updates. Only that approval may unlock ET-047 planning; it does not by itself unlock ET-048 implementation.

## Verification

| Check | Result |
|---|---|
| `HEAD`, `main`, `origin/main`, `v0.1.0^{}` alignment | Pass - all resolve to `434cf37c06c7f8652a28f9cda9fa30b99646c365`. |
| Branch / upstream | Pass - `main` tracks `origin/main`. |
| Safe working-tree inspection | Pass - used `git status --short --untracked-files=no`. |
| `git diff --check` | Pass. |
| ET-046 / IR-039 Markdown trailing whitespace | Pass. |
| Cross-reference existence | Pass. |
| REQ-12101..12109 absence from DOC-004 / GOV-001 | Pass. |
| Regression | Not run. The ET and review are Markdown-only governance work with no executable, schema, dependency, configuration, test, or release-artifact changes. |

## Follow-up

Next proposed work order: **RCR-004 / ADR-0009 Decision Package - Knowledge Repository Requirement Baseline Authorization**. It must remain documentation-only and must not implement ET-047 or alter runtime behavior.