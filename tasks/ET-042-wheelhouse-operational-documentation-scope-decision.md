# ET-042 — Wheelhouse Operational Documentation Scope Decision

| Field | Value |
|---|---|
| Status | Completed — ready for IR review |
| Work type | Documentation-scope and governance decision |
| Date | 2026-07-24 |
| Release baseline | `HEAD`, `main`, `origin/main`, and annotated `v0.1.0^{}` resolve to `434cf37c06c7f8652a28f9cda9fa30b99646c365` |
| Scope | Repository documentation, policy, and reference analysis only; no `wheelhouse/` inspection or change |

## Objective

Determine the minimum operational-documentation scope required to govern the repository's already-established local `wheelhouse/` policy. This task defines what future operational documentation must cover; it does not create, rebuild, validate, retain, relocate, publish, track, ignore, or inspect a wheelhouse.

## Repository State and Evidence Boundary

At review time, `HEAD`, `main`, `origin/main`, and `v0.1.0^{}` all resolved to the immutable v0.1.0 release commit `434cf37c06c7f8652a28f9cda9fa30b99646c365`. `main` tracks `origin/main`.

The working tree already contained post-release governance work: modified `docs/war-pro-v1.0-release-declaration.md` and `spec/04-requirements-catalog.md`; untracked ET-039 through ET-041 and IR-034/IR-035 task records; and the pre-existing untracked `wheelhouse/` directory. ET-042 adds only this task file.

This decision deliberately uses only tracked and already-present repository documentation, policies, task records, and references. No command listed, enumerated, read, hashed, or otherwise inspected any `wheelhouse/` directory entry or file. Earlier records that describe historical wheelhouse facts are cited only as historical documentation; ET-042 does not independently re-verify them.

## Documented Role and Authoritative References

| Evidence source | Relevant documented role |
|---|---|
| `requirements-et026.txt` | Version-controlled exact/hash-pinned installation input; documents binary-only and offline install controls. |
| `docs/et-026-s1-supply-chain-and-wheelhouse-record.md` | Defines the designed offline-install procedure and its platform/interpreter boundary. |
| `docs/et-026-s2-manifest-and-wheelhouse-install-record.md` | Records the operational result: local, untracked offline-install material; tracked requirements are the reproducible specification; `.gitignore` intentionally remains unchanged. It identifies multi-interpreter rebuild guidance as an operational-documentation need. |
| `tasks/ET-030-wheelhouse-asset-governance-decision.md` and `tasks/IR-025-et-030-wheelhouse-asset-governance-review.md` | Establish and approve the current local/untracked/visible policy; require a separate work order before any storage, tracking, ignore-rule, rebuild, or retention change. |
| `ADR-0008-json-schema-runtime-validation.md` | Makes exact pins, hash verification, a single official PyPI source, binary-only installation, and a pre-staged Windows wheelhouse conditions of the accepted dependency boundary. |
| `tasks/ET-039-post-release-phase-1-baseline-and-backlog.md` | Reserves ET-042 specifically to decide operational-documentation scope, not to change the asset or its repository treatment. |
| `tasks/ET-041-dependency-security-and-freshness-evidence-renewal-plan.md` | Treats a wheelhouse rebuild or dependency/hash change as a separate governed change and identifies it as a renewal trigger. |

## Decision

**Formal operational documentation is needed, but as a separate follow-on documentation task.** The existing records establish the policy and contain implementation-era procedure details, but they do not provide one current, operator-oriented document that clearly states when and how the local offline-install asset may be used, rebuilt, verified, and retired within the approved boundary.

The future document must be a controlled operational guide. It must cite the authoritative pinned requirements and historical evidence; it must not replace those records, create a lockfile policy, or silently authorize a dependency or artifact change.

### Required scope for the follow-on operational guide

1. **Purpose and authority** — identify the asset solely as a local offline-install aid, cite the controlling requirements file, ADR, ET-026 S1/S2, and ET-030/IR-025 records, and identify the responsible operator/reviewer roles.
2. **Permitted use** — state the approved offline-install situation and the required exact-pin, hash-verification, binary-only, and no-index controls; state that it is not a runtime, test, CI, build-output, or release-distribution input unless separately authorized.
3. **Compatibility boundary** — state that availability is platform-, architecture-, interpreter-, and marker-dependent; require confirmation against the documented target before use, without claiming that any locally present file supports a target.
4. **Lifecycle** — define the conditions to create or rebuild, verify, retain locally, supersede, and remove the asset. A dependency pin/hash change, Python/platform change, rebuild, or a security/freshness decision must open the appropriate separate implementation/change work order before action.
5. **Offline-install procedure** — provide or reference a reproducible procedure based on the tracked manifest, including fail-closed handling when a compatible binary is unavailable and the documented marker-specific rebuild consideration.
6. **Evidence and provenance** — require retention of a dated execution record, manifest/reference digests, target context, applicable file digests, verification outcome, and any approved source/security evidence. It must exclude credentials, private URLs, usernames, absolute local paths, and wheel binaries from repository records.
7. **Version-control relationship** — preserve the current policy: `requirements-et026.txt` is tracked; `wheelhouse/` is local, untracked, uncommitted, and intentionally visible; `.gitignore` remains unchanged. Any exception requires separate approval.
8. **Exceptions and escalation** — define stop conditions, including missing compatible binary, hash mismatch, unsupported target, ambiguous provenance, stale evidence, request for storage/retention-policy change, or a request to track, ignore, move, delete, publish, or share the asset. Each must be escalated through a separate authorized ET and IR, with an ADR/RCR where the dependency or architecture boundary changes.

## Explicit Scope Boundaries

| In scope for ET-042 | Deliberately not in scope |
|---|---|
| Decide whether an operational guide is required and what it must cover. | Reading, listing, hashing, validating, or analysing any `wheelhouse/` directory or file. |
| Reconcile the guide's intended scope with the established ET-026, ET-030, ADR-0008, ET-039, and ET-041 governance. | Creating, rebuilding, downloading, installing from, deleting, moving, retaining externally, publishing, tracking, or ignoring a wheelhouse. |
| Define ownership, lifecycle, evidence, compatibility, exceptions, and escalation requirements. | Changing dependency pins, hashes, manifests, Python/platform support, runtime behavior, APIs, schemas, tests, CI, remotes, tags, releases, or `.gitignore`. |
| Recommend a separate documentation work order. | Re-verifying historic wheel counts, hashes, supported targets, or offline-install results. |

## Risks and Controls

| Risk | Classification | Control |
|---|---|---|
| An operator mistakes a local artifact for a portable or release-ready distribution. | R3 — governance/operational | The guide must state its limited local/offline role, target compatibility check, and separate-release authorization boundary. |
| A rebuild silently diverges from approved pins, hashes, marker behavior, or binary-only policy. | R2 if attempted; R3 while only documented | Require a separate authorized change task, the tracked manifest, evidence capture, and review before rebuild/use outside the documented procedure. |
| Local artifact state is silently hidden or accidentally versioned. | R3 — repository hygiene | Preserve the untracked-and-visible policy; prohibit `.gitignore` or Git-treatment changes without a separate ET/IR. |
| Historical evidence is treated as current verification. | R3 — evidence boundary | Cite historical records as references only; require new dated evidence for any future operational action. |

## Non-Goals

- Do not create the operational guide in this task; first obtain a separately scoped work order.
- Do not establish external artifact storage, retention duration, a registry, CI integration, a build system, or a release-distribution policy.
- Do not decide whether any specific wheel is valid, current, compatible, secure, or complete.
- Do not alter or reinterpret the v0.1.0 immutable release baseline or historical ET/IR decisions.

## Verification

| Check | Result |
|---|---|
| Git references | Pass — `HEAD`, `main`, `origin/main`, and quoted `v0.1.0^{}` resolve to `434cf37c06c7f8652a28f9cda9fa30b99646c365`. |
| Working-tree scope | Pass — ET-042 adds only this Markdown task file; existing governance changes and untracked `wheelhouse/` remain outside this task. |
| Wheelhouse access boundary | Pass — evidence collection excluded `wheelhouse/`; no contents were inspected or modified. |
| `git diff --check` | Pass. |
| Full regression | Not rerun. This task changes documentation only and does not alter executable code, dependencies, manifests, schemas, tests, or test configuration. The last recorded full regression in ET-041/IR-035 is historical evidence, not reasserted as a new test run. |

## IR Readiness and Next Step

ET-042 is ready for an IR review limited to the evidence boundary, decision, required guide scope, non-goals, and absence of prohibited changes.

The immediate recommended next work order is **IR-036 — ET-042 Wheelhouse Operational-Documentation Scope Review**. The existing ET-039 backlog already reserves ET-043 for Windows pytest-cache maintenance, so a future operational-guide authoring task must receive a newly allocated identifier after IR-036 approval. That task must retain the prohibition on reading or modifying `wheelhouse/` unless a later, explicit implementation work order authorizes that access. It must not change the current version-control policy, dependencies, runtime, API, schema, release state, or artifact contents.
