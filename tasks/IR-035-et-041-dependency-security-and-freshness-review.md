# IR-035 Review Package - ET-041 Dependency Security and Freshness Evidence Renewal Plan

| Field | Value |
|---|---|
| Review | IR-035 |
| Reviewed task | ET-041 - Dependency Security and Freshness Evidence Renewal Plan |
| Review date | 2026-07-24 |
| Roles | Architecture Reviewer / Security and Dependency Governance Reviewer / Release Manager |
| Decision | **Approved with Conditions** |
| Task status | **Open - closure conditional on evidence correction or retention** |
| Release baseline | `v0.1.0^{}` -> `434cf37c06c7f8652a28f9cda9fa30b99646c365` |

## Scope

Review ET-041 as a dependency-governance and evidence-boundary task only. This review does not approve a package installation, upgrade, re-pin, lockfile change, build-system change, runtime/API/schema/test change, wheelhouse operation, commit, tag, push, or release.

## Evidence Reviewed

| Evidence | Review finding |
|---|---|
| Repository references | `HEAD`, `main`, `origin/main`, and dereferenced annotated tag `v0.1.0^{}` resolve to `434cf37c06c7f8652a28f9cda9fa30b99646c365`; `main` tracks `origin/main`. |
| Working tree | Modified `docs/war-pro-v1.0-release-declaration.md` and `spec/04-requirements-catalog.md`; untracked ET-039, ET-040, ET-041, IR-034 documents, and pre-existing `wheelhouse/`. No product artifact is changed by ET-041. |
| ET-039 through ET-041 and IR-034 | ET-039 establishes the post-release backlog; IR-034 records ET-040 Approved and Closed; ET-041 is present and remains limited to dependency governance. |
| Runtime declarations | `pyproject.toml` and `requirements-et026.txt` declare the same eight exact runtime pins. The latter remains the hash-pinned, binary-only installation artifact, not a project-wide lockfile policy. |
| Active environment | CPython 3.14.2 has the seven applicable pins at the declared versions. `typing-extensions==4.16.0` is absent as expected because its marker is `python_version < '3.13'`. `pip check` passes. |
| Dependency-management surfaces | No optional groups, constraints, lockfile, Pipfile, Poetry/uv configuration, build-system table, CI workflow, or tracked install script was found. `.venv` supplies `pytest==9.1.1` and support packages without a tracked dev declaration. `wheelhouse/` remains local, untracked, intentionally visible, and was not inspected or changed. |
| Offline security evidence | ET-034 retains parseable Grype/Syft evidence for local Grype DB schema `v6.1.9`, built 2026-07-23, with `matches: []`. Its conclusion is bounded to its SBOM, matcher/database, and scan time. |
| Freshness/advisory evidence | ET-041 records that official PyPI freshness and OSV/GitHub Advisory queries were not run without the required per-run authorization. No unverified online result is asserted. |

## Findings and Risk Assessment

| Finding | Risk | Review assessment and required treatment |
|---|---|---|
| The eight runtime pins and active-interpreter marker behavior match the approved closure. | R4 | Pass. This establishes installation/declaration consistency only; it is not freshness, vulnerability, support, or upgrade evidence. |
| ET-041 correctly separates blocked online freshness/advisory checks from a no-change conclusion. | R3 | Pass. Future official-PyPI, OSV, or GitHub Advisory queries require the established explicit limited-disclosure authorization. |
| `rfc3339-validator==0.1.4` and `six==1.17.0` retain legacy maintenance/provenance concerns. | R3 | Reasonable classification: their documented role is required by the approved closure, while fresh provenance/security evidence was not obtained. Reassess at least every 90 days and elevate under the stated policy if corroborated risk emerges. |
| `pytest` and its `.venv` support packages have no tracked dev/test declaration. | R3 | Reasonable classification: test execution works, but the dev-tool closure has no owner, declared source, freshness evidence, or reproducible governance boundary. A separate ET must decide the ownership/declaration policy; ET-041 must not normalize it implicitly. |
| ET-041 says Grype was rerun on 2026-07-24, but the retained `evidence/et-034/` files have 2026-07-23 timestamps and no 2026-07-24 raw result, command/execution record, or digest was found. | R3 | **Not independently verifiable.** The existing ET-034 result may be cited as historical bounded evidence, but it cannot substantiate a renewed 2026-07-24 scan. This is an evidence-retention/correctness condition, not a finding of a vulnerability. |

## Evidence Boundaries

The retained Grype result contains no matches only for the ET-034 SBOM, Grype `0.112.0`, local DB schema `v6.1.9` built 2026-07-23, matcher behavior, and its recorded 2026-07-23 scan time. It does not establish zero vulnerabilities, permanent security, package freshness, supportability, compatibility, or approval to change pins.

No official PyPI freshness query, OSV query, or GitHub Advisory query was verified in this review. The absence of a query is an evidence gap, not evidence that no update or advisory exists.

## Policy Review

The policy is approved with the following interpretation:

1. Complete evidence is renewed every 30 calendar days, before release if the latest complete set is older than 7 days, and immediately after the listed material triggers.
2. R1-R4 definitions, escalation paths, and separate-ET boundary for dependency or hash changes are clear and auditable.
3. Every claimed renewal must retain the target reference, evaluated closure and markers, tool/database or service provenance, timestamps, command/request scope, raw output or result digest, errors/skips, and explicit authorization/no-network boundary. A narrative assertion alone is insufficient.
4. The 90-day reassessment of the two legacy-provenance dependencies and a separately scoped decision for dev/test dependency ownership are required follow-up actions.

## Verification

| Check | Result |
|---|---|
| Release baseline and upstream tracking | PASS - `HEAD`, `main`, `origin/main`, and `v0.1.0^{}` resolve to `434cf37c06c7f8652a28f9cda9fa30b99646c365`. |
| Working-tree and scope inspection | PASS - no runtime, manifest, lock, API, schema, test expectation, release, or `wheelhouse/` content change identified. |
| Runtime-pin and marker comparison | PASS - seven applicable pins match on CPython 3.14.2; `typing-extensions` is correctly non-applicable. |
| `pip check` | PASS - no broken requirements. |
| Full regression (`.venv\\Scripts\\python.exe -m pytest -q -p no:cacheprovider`) | PASS - 238 passed. |
| `git diff --check` | PASS. |
| Claimed 2026-07-24 Grype renewal retention | CONDITION NOT MET - no corresponding retained raw evidence or reproducibility record found. |

## Decision

**IR-035 is Approved with Conditions.** ET-041 correctly defines dependency surfaces, evidence boundaries, R3 governance gaps, and an auditable renewal policy. It has not changed the approved dependency closure or product behavior.

However, **ET-041 must not yet be marked Closed**. Before closure, perform one of the following documentation-only corrections under a narrowly scoped follow-up:

- retain and reference the claimed 2026-07-24 offline-scan execution record and raw/digested output with the required timestamp, command scope, DB/tool identity, and input identity; or
- correct ET-041 to state that the 2026-07-23 retained ET-034 result was reviewed rather than renewed, and retain its existing bounded wording.

Neither option authorizes a new online query, tool/package installation, database update, dependency change, or `wheelhouse/` operation. A short evidence-correction addendum and reviewer confirmation are sufficient; no repeat full regression is necessary if only documentation changes, though `git diff --check` remains required.

## Conditions and Follow-up

1. Resolve the unverified 2026-07-24 Grype-renewal claim as described above; then re-open this IR only for closure confirmation.
2. Create the next independent backlog item from ET-039: **ET-042 - Wheelhouse Operational-Documentation Scope Decision**. Its scope must not inspect, rebuild, track, ignore, upload, or alter `wheelhouse/` unless a separate authorization expands it.
3. Schedule a separate future decision for tracked test/dev dependency governance and the 90-day legacy-provenance reassessment. Do not conflate either item with ET-042.
