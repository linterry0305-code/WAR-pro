# ET-039 - Post-Release Phase 1: v0.2.0 Development Baseline and Backlog

| Field | Value |
|---|---|
| Status | Completed - planning and documentation only |
| Work type | Post-release architecture review / release baseline reconciliation |
| Verification date | 2026-07-24 |
| Release baseline | Annotated `v0.1.0` -> `434cf37c06c7f8652a28f9cda9fa30b99646c365` |
| Scope | No feature, API, runtime, dependency, schema, or behaviour change |

## Verified Release Baseline

The following references resolve to the same commit:

| Reference | Resolved commit |
|---|---|
| `HEAD` | `434cf37c06c7f8652a28f9cda9fa30b99646c365` |
| `main` | `434cf37c06c7f8652a28f9cda9fa30b99646c365` |
| `origin/main` | `434cf37c06c7f8652a28f9cda9fa30b99646c365` |
| `v0.1.0^{}` | `434cf37c06c7f8652a28f9cda9fa30b99646c365` |

`v0.1.0` itself is an annotated tag object; the dereferenced commit above is the release baseline. The only working-tree entry is the pre-existing untracked `wheelhouse/` directory.

## Architecture Review

`v0.1.0` is the immutable release baseline. Future work must begin from `main` and must not rewrite the tag or reinterpret its historical evidence. The current post-release work changes documentation only; it does not alter the governed layer boundaries, the frozen v1.0 path, public interfaces, package dependencies, or test behaviour.

The existing v1.1/v1.2/v2.0 product roadmap remains the authoritative source for product capability sequencing. For a potential `v0.2.0`, the safe scope is release-maintenance and governance clarification only. It must not be represented as an implementation authorization for a roadmap capability.

## Documentation and Repository Policy Review

| Area | Finding | Decision |
|---|---|---|
| README | Contains no release, branch, or contribution workflow claim requiring correction. | No change. |
| CONTRIBUTING / development workflow | No `CONTRIBUTING` or standalone development-process file exists. Existing governance records already define the controlled workflow. | No new file. |
| Release declaration | Its former repository note predated the completed Git publication. | Update `REL-DECL-001` only. |
| `wheelhouse/` | ET-026 S2 and ET-030 define it as local, untracked, uncommitted, and intentionally visible. | Keep `.gitignore` unchanged. |

## Post-Release Backlog

These are candidates only. Their identifiers reserve planning order; none authorizes implementation, a release, a new tag, an API change, or a behaviour change.

| Order | Candidate | Impact | Risk | Effort | Evidence-based rationale and prerequisite |
|---|---|---|---|---|---|
| ET-039 | Post-release baseline and release-record reconciliation | High | Low | Small | Complete in this record. It reconciles the released Git baseline with `REL-DECL-001` without changing the product. |
| ET-040 | Requirements-catalog registration-gap decision for REQ-116xx and REQ-117xx | High | Medium | Medium | `spec/04-requirements-catalog.md` records this as an open governance item and says historical closed-task baselines must not be rewritten. Define an approved reconciliation approach before editing any requirement record. |
| ET-041 | Dependency-security and freshness evidence renewal plan | High | Medium | Medium | ET-026 records dated advisory evidence; IR-027 says current vulnerability and outdated-dependency status is unverified without an approved scanner and advisory dataset. First decide authority, tooling, and evidence requirements; do not download or install under this candidate. |
| ET-042 | Wheelhouse operational-documentation scope decision | Medium | Low | Small | ET-026 S2 identifies multi-interpreter rebuild guidance as an operational-documentation need. Any retention, rebuild, tracking, ignore-rule, or storage change remains a separate authorized task. |
| ET-043 | Windows pytest-cache environment maintenance | Low | Low | Small | `DEV-001` records the non-blocking unwritable `.pytest_cache` condition. Isolate it from product work and verify that a repair cannot affect project artefacts. |

## Recommended v0.2.0 Roadmap

1. Complete ET-039 as the clean development baseline.
2. Decide ET-040 before any requirement-catalog normalization, because the source record explicitly protects closed-task history.
3. Scope and authorize ET-041 separately if renewed dependency-security evidence is required; it must not silently alter the dependency closure.
4. Treat ET-042 and ET-043 as independent maintenance items. Neither is a prerequisite for product capability development unless its own review establishes one.
5. Any product capability remains on the existing v1.1/v1.2/v2.0 roadmap and requires its own product, architecture, implementation, review, and release gates.

## Constraints

- Do not modify `v0.1.0`, force-push `main`, create a tag, or publish a release as part of this phase.
- Do not modify runtime code, schemas, tests, dependencies, API contracts, or product behaviour.
- Do not add `wheelhouse/` to `.gitignore` or version control without a separately authorized work order.

## Traceability

References `docs/war-pro-v1.0-release-declaration.md`, `docs/et-026-s2-manifest-and-wheelhouse-install-record.md`, `tasks/ET-030-wheelhouse-asset-governance-decision.md`, `tasks/IR-025-et-030-wheelhouse-asset-governance-review.md`, `spec/04-requirements-catalog.md`, `spec/governance/development-environment-backlog.md`, `docs/war-pro-product-roadmap.md`, and `docs/war-pro-future-engineering-backlog.md`.
