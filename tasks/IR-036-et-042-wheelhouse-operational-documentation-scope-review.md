# IR-036 Review Package — ET-042 Wheelhouse Operational-Documentation Scope Review

| Field | Value |
|---|---|
| Review | IR-036 |
| Engineering task | ET-042 |
| Date | 2026-07-24 |
| Review type | Architecture, governance, and release-scope review |
| Decision | Approved |
| Closure recommendation | ET-042 may be marked Closed |
| Release baseline | `HEAD`, `main`, `origin/main`, and annotated `v0.1.0^{}` resolve to `434cf37c06c7f8652a28f9cda9fa30b99646c365` |

## Scope

Review whether ET-042 correctly decides the required scope of a future wheelhouse operational guide, using repository documentation and governance records only. This review does not inspect, list, hash, infer, or change any `wheelhouse/` entry or file.

## Evidence Reviewed

| Evidence | Review finding |
|---|---|
| Git references and repository status | `HEAD`, `main`, `origin/main`, and `v0.1.0^{}` resolve to the stated immutable v0.1.0 baseline; `main` tracks `origin/main`. The work tree contains the known post-release documentation changes, untracked ET/IR records, and the pre-existing untracked `wheelhouse/` directory. |
| `tasks/ET-042-wheelhouse-operational-documentation-scope-decision.md` | Defines a documentation-scope decision only, names the evidence boundary, required guide topics, non-goals, risks, and escalation rules. |
| `docs/et-026-s2-manifest-and-wheelhouse-install-record.md` | Establishes the historical offline-install procedure, target/marker considerations, and local-untracked-visible Git policy. It also identifies multi-interpreter rebuild guidance as an operational-documentation need. |
| `tasks/ET-030-wheelhouse-asset-governance-decision.md` and `tasks/IR-025-et-030-wheelhouse-asset-governance-review.md` | Establish and approve the local, untracked, intentionally visible policy and require separate authorization for storage, tracking, ignore-rule, rebuild, or retention changes. |
| `adr/ADR-0008-json-schema-runtime-validation.md` and `requirements-et026.txt` | Provide the accepted dependency boundary: exact pins, hash verification, binary-only controls, official-source discipline, and platform/interpreter considerations. |
| `tasks/ET-039-post-release-phase-1-baseline-and-backlog.md` | Reserves ET-042 for this scope decision and reserves ET-043 for Windows pytest-cache environment maintenance. |
| `tasks/ET-041-dependency-security-and-freshness-evidence-renewal-plan.md` | Treats dependency/hash changes and wheelhouse rebuilds as separately governed change triggers. |
| `.gitignore` | Contains no `wheelhouse/` rule; ET-042 does not modify it. |

Historical documents above are reviewed as records of prior decisions and evidence. IR-036 does not independently re-verify any historic wheel inventory, file hash, compatibility result, or offline-install execution.

## Findings

1. **Evidence boundary is adequate.** ET-042 bases its decision on tracked or already-present repository records and explicitly prohibits content-level wheelhouse access. This review likewise excluded `wheelhouse/` from all evidence collection.
2. **A separate operational guide is justified.** The existing records establish policy and preserve implementation-era procedures, but no single current operator-facing document defines the controlled lifecycle, use boundary, evidence capture, and escalation path. The ET-026 S2 marker/rebuild observation makes this documentation need concrete without asserting a current asset state.
3. **The proposed guide scope is complete.** ET-042 requires purpose and authority, responsibilities, permitted offline use, compatibility, lifecycle, offline-install procedure, evidence/provenance retention, version-control relationship, and exceptions/escalation. These cover the requested minimum areas without silently authorizing a change.
4. **Repository policy remains unchanged.** The controlling relationship remains: `requirements-et026.txt` tracked; `wheelhouse/` local, untracked, uncommitted, and intentionally visible; `.gitignore` unchanged. No exception is approved by this review.
5. **Scope boundaries are effective.** ET-042 neither authorizes nor introduces a product, API, schema, runtime, dependency, test, CI, remote, tag, or release change. It also does not create the future guide itself.

## Architecture and Governance Review

The decision strengthens the operational boundary around an existing local artifact without changing the dependency or runtime architecture. It correctly separates:

- the tracked, hash-pinned requirements input and historical evidence;
- the local, untracked operational asset; and
- any future action that would rebuild, move, retain externally, track, ignore, distribute, or otherwise change that asset.

This separation preserves the immutable v0.1.0 release baseline and prevents documentation from becoming implicit authorization for dependency, artifact, or release changes. The required fail-closed and escalation rules are proportionate: ambiguous provenance, unsupported target, hash mismatch, stale evidence, or any Git-treatment/storage request must stop and receive a separately authorized ET and IR; an ADR/RCR remains required when the architecture or dependency boundary changes.

## Risk Assessment

| Risk | Rating | Assessment and control |
|---|---|---|
| Local artifact misrepresented as portable or release-ready | R3 | The future guide must confine it to the approved local offline-install role and require target confirmation plus separate release authorization. |
| Rebuild or use diverges from pins, hashes, markers, or binary-only controls | R2 if attempted; R3 at this documentation stage | ET-042 requires a separate implementation/change task, authoritative manifest, fresh evidence, and IR before action. |
| Asset is hidden or accidentally versioned | R3 | Current visible-untracked policy is retained; `.gitignore` and Git-treatment changes require separate approval. |
| Historical evidence is presented as current verification | R3 | IR-036 records the historical-evidence boundary and requires dated evidence for a future operational action. |

No R1 or currently actionable R2 finding is created by ET-042 because it performs no asset or dependency operation.

## Verification

| Check | Result |
|---|---|
| Release references | Pass — `HEAD`, `main`, `origin/main`, and `v0.1.0^{}` all resolve to `434cf37c06c7f8652a28f9cda9fa30b99646c365`; `v0.1.0` is an annotated tag. |
| Branch and upstream | Pass — current branch is `main`; upstream is `origin/main`. |
| ET-042 existence and scope | Pass — ET-042 exists as a single untracked Markdown task record; its stated scope and non-goals match this review. |
| Wheelhouse access boundary | Pass — no IR-036 evidence command read, listed, hashed, or modified `wheelhouse/` contents. |
| `.gitignore` policy | Pass — no `wheelhouse/` rule exists and no `.gitignore` change is present. |
| `git diff --check` | Pass. |
| IR-036 trailing-whitespace check | Pass. |
| Full regression | Not rerun — ET-042 and IR-036 are documentation-only records; no executable code, dependency, manifest, runtime, schema, test, or test configuration changed. Earlier regression evidence is historical only and is not restated as a new execution. |

## Decision

**Approved.** ET-042 is a properly bounded documentation-scope and governance decision. It relies on documented policy rather than wheelhouse-content inspection, demonstrates a sufficient need for a formal operational guide, preserves the local/untracked/intentionally-visible policy, and leaves all product and release boundaries unchanged.

**ET-042 may be marked Closed.** This approval does not authorize creating the guide or performing any wheelhouse operation.

## Follow-up

Allocate **ET-044 — Wheelhouse Operational Guide Authoring** as a separately scoped, documentation-only work order. It must implement the ET-042 required guide scope, preserve all current Git and artifact restrictions, and continue to prohibit reading or modifying `wheelhouse/` unless a later explicit implementation work order authorizes access.

**ET-043 remains reserved exclusively for Windows pytest-cache environment maintenance** and is not used or renumbered by this decision.
