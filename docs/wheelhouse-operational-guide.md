# Wheelhouse Operational Guide

## 1. Purpose and Scope

This guide governs the approved operational use of the repository-local `wheelhouse/` directory as an offline-install aid. It implements the documentation scope approved by ET-042 and IR-036; it does not authorize an asset, dependency, runtime, release, or repository-policy change.

This guide is controlled by:

- `requirements-et026.txt` for the tracked, exact-pin and hash-verified installation input;
- `adr/ADR-0008-json-schema-runtime-validation.md` for the dependency boundary;
- `docs/et-026-s1-supply-chain-and-wheelhouse-record.md` and `docs/et-026-s2-manifest-and-wheelhouse-install-record.md` for historical design and execution evidence;
- `tasks/ET-030-wheelhouse-asset-governance-decision.md` and `tasks/IR-025-et-030-wheelhouse-asset-governance-review.md` for asset-governance policy; and
- `tasks/ET-041-dependency-security-and-freshness-evidence-renewal-plan.md` for renewal triggers and evidence boundaries.

This document describes policy and procedure only. It does not inspect, list, hash, validate, analyse, create, rebuild, move, delete, publish, share, track, or otherwise modify `wheelhouse/`.

## 2. Governance Guarantees and Evidence Boundary

### This guide guarantees

- The required controls and stop conditions for an authorized offline-install operation are documented in one operator-facing location.
- The intended version-control relationship remains explicit: the requirements input is tracked, while `wheelhouse/` is local, untracked, uncommitted, and intentionally visible in Git status.
- A future operation requires current, dated evidence and an authorized change path before it may claim success.

### This guide does not guarantee

- that a compatible wheel is currently present for any environment;
- the actual contents, file count, hashes, completeness, integrity, portability, freshness, provenance, or security status of `wheelhouse/`;
- that an offline installation will succeed; or
- that an advisory result is absent, current, or equivalent to zero vulnerability risk.

Those matters require an independently authorized operation and its own dated evidence. Historical ET-026 records remain historical evidence; they are not current verification.

## 3. Ownership and Responsibilities

| Role | Responsibility |
|---|---|
| Requester / operator | Identify the offline-install need, verify the target context, follow the approved procedure, stop on any failed precondition, and retain required evidence. |
| Technical owner | Confirm that the requested operation stays within the approved dependency and architecture boundary; initiate a separate ET when change is required. |
| Governance reviewer | Review evidence completeness, policy conformance, exceptions, and the proposed IR recommendation. |
| Release manager | Determine whether a separately authorized operation has any release impact; this guide alone grants no release authorization. |

## 4. Intended Use Cases

The only intended use is an authorized offline installation of the dependency set described by the tracked `requirements-et026.txt`, when the target and evidence preconditions below are met.

This guide does not authorize use of `wheelhouse/` as a release artifact, package registry, CI cache, build output, runtime data source, test fixture, distribution channel, or shared storage location.

## 5. Compatibility and Python/Platform Expectations

Compatibility is conditional on the target operating system, architecture, CPython version, pip behaviour, and environment markers. Before an authorized operation, the operator must record the target platform, architecture, Python implementation and version, pip version, and applicable markers.

The historical ET-026 record documents a Windows `win_amd64` / CPython-oriented procedure and a marker-related `typing-extensions` consideration when using a Python 3.13-or-later host to prepare older targets. It must not be read as proof that the present local asset supports any target. A missing or uncertain compatible binary is a fail-closed condition and must be escalated.

## 6. Lifecycle

### Create or rebuild

Creating or rebuilding the asset is outside this guide's authorization. It requires a separate authorized ET and IR before any action, particularly if dependency pins or hashes, Python/platform targets, marker handling, source controls, or retention treatment would change.

### Verify before use

An authorized operator must use the tracked requirements input and current evidence to verify the target context and the required exact-pin, hash-verification, binary-only, and no-index controls. A hash mismatch, missing requirement, unsupported target, marker ambiguity, or unverified source is a stop condition.

### Retain and supersede

Keep the asset local only for the currently authorized operational purpose. Do not infer a retention period from this guide. A new artifact or changed dependency/security evidence requires a separately governed decision on supersession and retention.

### Retire or remove

Deletion, relocation, external storage, sharing, or disposal is not authorized by this guide. It requires a separate ET/IR because it changes the asset lifecycle or custody boundary.

## 7. Offline Installation Procedure

Perform this procedure only under an approved operational work order.

1. Record the request, target environment, authorizing ET/IR, and current date.
2. Confirm the tracked requirements file is the approved input and that the required pins and hashes have not been superseded by an authorized change.
3. Confirm current, target-specific compatibility and security/freshness evidence exists. Do not substitute historical evidence for a new verification.
4. Use pip's offline and fail-closed controls: `--no-index`, a local `--find-links` source, `--require-hashes`, and the approved requirements file. Preserve the binary-only requirement established by the governing dependency records.
5. Do not add indexes, source distributions, unpinned packages, extras, or ad-hoc requirements. Do not bypass a failed hash, marker, or compatibility check.
6. Record the command form without secrets, the target context, the result, and post-install validation such as `pip check` where authorized.
7. Stop and escalate if the operation cannot meet every precondition.

This guide deliberately does not include an asset inventory, file name, wheel count, hash, or a claim about which wheel pip will select.

## 8. Evidence Retention and Auditability

For each authorized build, verification, or offline-install operation, retain a dated record containing:

- authorization and responsible roles;
- target platform, architecture, Python/pip versions, and relevant markers;
- the tracked requirements reference and its recorded digest or commit reference;
- the source-control and security/freshness evidence applicable at that time;
- applicable artifact-digest verification results, without embedding binary artifacts;
- command form with secrets, credentials, private URLs, usernames, and absolute local paths removed; and
- outcome, post-install checks, failures, exceptions, and reviewer decision.

Repository records must not contain credentials, private URLs, usernames, absolute local paths, or wheel binaries. Evidence must state its date and limits; an empty advisory result must never be represented as zero risk.

## 9. Version-Control and `.gitignore` Policy

`requirements-et026.txt` is the version-controlled, task-scoped reproducible installation input. It is not a project lockfile policy.

`wheelhouse/` remains a local, untracked, uncommitted, intentionally visible binary artifact. `.gitignore` contains no `wheelhouse/` rule and must remain unchanged under this guide. Do not stage, commit, ignore, move, upload, publish, or share the asset without a separately authorized ET/IR.

## 10. Security and Freshness Boundary

Security and freshness are time-bound evidence questions. The renewal cadence and risk rules in ET-041 apply; any dependency pin/hash change, rebuild request, Python/platform change, security finding, or freshness decision is a separate governed change trigger.

This guide neither performs nor authorizes online advisory queries, package downloads, database updates, package installation, or vulnerability scanning. Offline scan output, if any, is limited to its recorded tool, database, date, and scope and cannot establish a general zero-vulnerability claim.

## 11. Exceptions and Escalation

Stop work and create or request a separate authorized ET/IR when any of the following occurs:

- a compatible binary cannot be independently verified;
- a required hash, pin, marker, source, or binary-only control does not match;
- the target platform, architecture, Python version, or pip behaviour differs from the approved evidence;
- evidence is stale, incomplete, ambiguous, or indicates a security/provenance concern;
- the request changes storage, retention, tracking, ignore rules, sharing, publication, or deletion; or
- the request changes dependencies, lockfile policy, architecture, runtime, CI, API, schema, tests, or release scope.

An ADR or RCR is also required when the dependency or architecture boundary would change. No exception may be approved solely by editing this guide.

## 12. Prohibited Actions and Non-Goals

- Do not inspect, enumerate, infer, analyse, hash, or modify `wheelhouse/` as part of maintaining this guide.
- Do not treat documentation as authorization to build, rebuild, install from, or distribute the asset.
- Do not alter `.gitignore`, dependency pins, hashes, manifests, Python/platform support, runtime behaviour, APIs, schemas, tests, CI, remotes, tags, releases, or the v0.1.0 immutable baseline.
- Do not claim the asset is complete, current, secure, portable, release-ready, or suitable for a specific target without independently recorded evidence.

## 13. Verification Checklist

Before approving an authorized offline-install operation, confirm:

- [ ] The operation has its own approved ET/IR and named owner.
- [ ] The target platform, architecture, Python/pip version, and markers are recorded.
- [ ] Current compatibility, source, security, and freshness evidence is available and dated.
- [ ] The tracked requirements input, exact pins, and hashes are the approved values.
- [ ] Offline, no-index, hash-verification, and binary-only controls are enforced.
- [ ] No unapproved index, source distribution, extra, dependency, or policy change is introduced.
- [ ] Required evidence and post-install verification results are retained without sensitive data.
- [ ] Any failure or exception is stopped and escalated rather than bypassed.

## 14. Related Records

- `tasks/ET-042-wheelhouse-operational-documentation-scope-decision.md`
- `tasks/IR-036-et-042-wheelhouse-operational-documentation-scope-review.md`
- `tasks/ET-030-wheelhouse-asset-governance-decision.md`
- `tasks/IR-025-et-030-wheelhouse-asset-governance-review.md`
- `tasks/ET-041-dependency-security-and-freshness-evidence-renewal-plan.md`
- `docs/et-026-s1-supply-chain-and-wheelhouse-record.md`
- `docs/et-026-s2-manifest-and-wheelhouse-install-record.md`
