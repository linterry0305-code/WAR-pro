# ET-041 - Dependency Security and Freshness Evidence Renewal Plan

| Field | Value |
|---|---|
| Status | Closed - IR-035 condition resolved by the ET-041 evidence-correction addendum |
| Work type | Dependency governance / evidence renewal planning |
| Review date | 2026-07-24 |
| Release baseline | `v0.1.0^{}` -> `434cf37c06c7f8652a28f9cda9fa30b99646c365` |
| Scope | Inventory, bounded evidence renewal, policy, and decision only |

## Objective and Boundaries

Create a repeatable dependency-security and freshness evidence renewal policy without changing the approved dependency closure. This task does not upgrade, install, download, remove, pin, unpin, or build a package; it does not modify runtime behaviour, APIs, schemas, tests, CI, lock policy, remotes, tags, releases, or `wheelhouse/` contents.

The authoritative runtime closure remains the eight exact pins in `pyproject.toml` and `requirements-et026.txt`, governed by ADR-0008. `requirements-et026.txt` is a hash-pinned ET-026 install artifact, not a project-wide lockfile policy. Any closure or hash change remains separately governed.

## Actual Repository State

At ET-041 start, `HEAD`, `main`, `origin/main`, and dereferenced annotated tag `v0.1.0^{}` each resolved to `434cf37c06c7f8652a28f9cda9fa30b99646c365`. `main` tracks `origin/main`.

The work tree already contained these post-release governance changes: modified `docs/war-pro-v1.0-release-declaration.md` and `spec/04-requirements-catalog.md`; untracked `tasks/ET-039-post-release-phase-1-baseline-and-backlog.md`, `tasks/ET-040-requirements-catalog-gap-decision.md`, `tasks/IR-034-et-040-requirements-catalog-reconciliation.md`; and the pre-existing untracked `wheelhouse/`. ET-039, ET-040, and IR-034 are present; IR-034 records ET-040 as Approved and Closed. ET-041 did not alter any of those files or `wheelhouse/`.

## Dependency Inventory and Management Surface

| Surface | Finding | Governance decision |
|---|---|---|
| `pyproject.toml` | Eight direct, exact runtime pins; `requires-python = >=3.11`; no optional dependency groups. | Runtime declaration authority. Re-pin only through a separate approved change. |
| `requirements-et026.txt` | Same approved closure, exact pins, hashes, `--require-hashes` use, and `--only-binary=:all:` policy. | Reproducible installation input; hash changes require separate review. |
| Constraints / lock / Pipfile / Poetry / uv | None found. | No implicit alternative resolver policy exists. The project-wide lockfile decision remains TBD under DR-002-G. |
| Build system | No `[build-system]` table is declared. No package build/release workflow or build artifact configuration was found. | Build-tool dependency governance is not evidenced; do not add a build system in this task. |
| Test / development environment | `.venv` contains `pytest==9.1.1` and its support packages (`colorama`, `iniconfig`, `packaging`, `pluggy`, `Pygments`), but no tracked dev manifest or optional group declares them. | Test execution is available, but dev-tool provenance/freshness is not an approved closure. Treat as a separate governance gap. |
| CI / scripts | No GitHub workflow, CI configuration, or repository script with an installation command was found. | There is no automated dependency renewal or CI install path to assess. |
| `wheelhouse/` | Pre-existing local untracked directory; state inspection reports 12 entries. ET-026 S2 and ET-030 define it as intentionally visible, uncommitted, platform-specific offline-install material. | Policy remains unchanged; contents were not read, changed, added, ignored, or tracked. |
| SBOM / scan evidence | `evidence/et-034/` contains the retained Syft SBOM, Grype result, execution record, hash manifest, and tool/database status. | It is bounded historical/renewable evidence, not a permanent security assertion. |

## Runtime Dependency Decision Matrix

The environment is CPython 3.14.2. `pip check` passed and the seven applicable packages match their approved versions. `typing-extensions` is correctly absent because its marker applies only below Python 3.13.

| Dependency | Approved / observed state | Security classification | Freshness classification | Decision |
|---|---|---|---|---|
| `jsonschema` | `4.26.0` installed and matches | Current and acceptable within the offline scan boundary | Evidence unavailable / blocked | Retain pin; no upgrade action. |
| `attrs` | `26.1.0` installed and matches | Current and acceptable within the offline scan boundary | Evidence unavailable / blocked | Retain pin; no upgrade action. |
| `jsonschema-specifications` | `2025.9.1` installed and matches | Current and acceptable within the offline scan boundary | Evidence unavailable / blocked | Retain pin; no upgrade action. |
| `referencing` | `0.37.0` installed and matches | Current and acceptable within the offline scan boundary | Evidence unavailable / blocked | Retain pin; no upgrade action. |
| `rpds-py` | `2026.6.3` installed and matches | Current and acceptable within the offline scan boundary | Evidence unavailable / blocked | Retain pin; preserve binary-only control. |
| `typing-extensions` | `4.16.0` marker-controlled; non-applicable on CPython 3.14 | Current and acceptable for this target | Evidence unavailable / blocked | Retain conditional declaration; reassess on a below-3.13 target. |
| `rfc3339-validator` | `0.1.4` installed and matches | Security review required: maintenance age and no PEP 740 provenance remain accepted ADR-0008 risks | Evidence unavailable / blocked | No change; require recurring review of the accepted risk. |
| `six` | `1.17.0` installed and matches | Security review required: legacy compatibility dependency and no PEP 740 provenance remain accepted ADR-0008 risks | Evidence unavailable / blocked | No change; require recurring review of the accepted risk. |
| Test/dev packages | Present only in `.venv`; not declared by tracked policy | Evidence unavailable / blocked | Evidence unavailable / blocked | Do not normalize or upgrade in ET-041; resolve ownership in a separate work order. |
| Build backend/tooling | No explicit tracked build-system closure | Security review required | Evidence unavailable / blocked | Do not infer a backend or add one in ET-041. |

`Current and acceptable` above is limited to installation integrity and the named offline scan. It is not a claim that a package is universally current, vulnerability-free, compatible, supported, or approved for upgrade.

## Evidence Obtained and Evidence Gaps

| Evidence | Result | Limit / classification |
|---|---|---|
| Manifest-to-environment comparison | Seven applicable direct pins match; conditional `typing-extensions` is absent as expected; runtime closure count is eight. | Complete for this interpreter and the approved runtime closure. |
| `pip check` | Pass: no broken requirements. | Integrity/resolution check only; not vulnerability or freshness evidence. |
| Offline vulnerability evidence review | Reviewed and reused the retained ET-034 Grype `0.112.0`, Syft `1.44.0`, and local Grype v6.1.9 database evidence: `execution.json`, `requirements-et026.grype.json`, `scan-summary.json`, `sha256.json`, and `tool-and-db-status.json`. The retained 2026-07-23 execution exited 0 with `match_count=0`; no new scan was run by ET-041. | Bounded to the retained ET-034 SBOM, database built 2026-07-23, matcher, and 2026-07-23 scan time. A zero match result is not zero-risk evidence. |
| Historic advisory and license evidence | ET-026 S1/S2 records official-PyPI, OSV, GitHub Advisory Database, license, hash, provenance, and wheel evidence. | Historical, not refreshed by ET-041. Two legacy packages lack PEP 740 provenance. |
| Online PyPI freshness query | Not run. ET-035 requires explicit per-run authorization to disclose package names, versions, target commit, and manifest to official PyPI. That authorization was not available; the attempted metadata-only query was rejected at the environment boundary. | **Evidence unavailable / blocked.** No conclusion about newer versions is made. |
| Online advisory corroboration | Not run. ET-031 requires separate explicit per-run authorization for OSV and GitHub Advisory Database disclosure. | **Evidence unavailable / blocked.** |
| `pip-audit`, `safety`, `pipdeptree`, `cyclonedx-py` | Not installed or available in the environment. | No tool is added by this task. A future tool proposal must be separately authorized. |

## Renewal Policy

### Cadence and triggers

1. Renew the complete evidence set every 30 calendar days while the dependency closure remains active.
2. Renew before a release whenever the last complete evidence set is more than 7 calendar days old.
3. Renew immediately after a runtime Python/platform target change, manifest or hash change, wheelhouse rebuild, new dependency, public advisory notification, or a credible supply-chain incident affecting a closure member.
4. Reassess the two accepted legacy-provenance risks (`rfc3339-validator`, `six`) at least every 90 calendar days, even if no version changes.

### Required output for every renewal

- Target commit, branch/tag state, working-tree caveats, interpreter and platform.
- SHA-256 of `pyproject.toml` and `requirements-et026.txt`; evaluated marker applicability and complete runtime closure.
- `pip check` result and manifest-to-installed-version comparison.
- Security mode, scanner/client versions, advisory dataset or service provenance, timestamps, command/request scope, output digest, all findings/errors/skips, and explicit no-network or authorization evidence.
- Freshness mode, official metadata source, limited disclosure scope, per-package version comparison or per-package blocked result.
- License/provenance review result, risk classification, reviewer decision, residual risk, and links/digests for retained evidence.

Never retain credentials, private URLs, usernames, absolute machine paths, wheel binaries, or unrelated full environment inventories.

### Risk levels and escalation

| Level | Condition | Required response |
|---|---|---|
| R1 - Critical | Confirmed affected dependency with credible active exploitation, integrity failure, or release-blocking supply-chain compromise. | Block release/use; open security remediation ET immediately; Architecture, Security/Dependency Reviewer, and Product Owner approval required. |
| R2 - High | Confirmed applicable advisory with a practical impact, unsupported runtime target, or failed binary/hash control. | Open a dedicated remediation ET before release; IR required; Product Owner explicitly accepts any deferred risk. |
| R3 - Moderate | Evidence incomplete, stale beyond required cadence, legacy provenance/maintenance risk, or a non-critical upgrade candidate. | Record a time-bounded mitigation and schedule renewal or decision ET; release manager decides whether the release context raises it to R2. |
| R4 - Low | Informational freshness difference, routine tool update, or documented non-impacting observation. | Track for the next scheduled review; no package change without a separate ET. |

### Approval and change boundary

An evidence-only renewal can be approved by the Security/Dependency Governance Reviewer and Architecture Reviewer through an IR. Any dependency addition/removal/re-pin, hash or wheelhouse rebuild, build-system/lockfile/CI change, license/provenance exception, runtime compatibility change, or remediation must have a separate implementation ET and IR. An ADR/RCR is additionally required when the approved closure, architecture boundary, requirement baseline, or interface contract changes. The Product Owner must approve any R1/R2 risk acceptance or a material license/supply-chain exception.

## Architecture and Governance Decision

**Approved and closed as an evidence-governance task.** The runtime closure is intact, hash-pinned, and internally consistent in the active environment. ET-041 reviewed the retained ET-034 offline-scan evidence, which reports no matches within its recorded database boundary; ET-041 did not renew or rerun that scan. No high-risk, verified finding authorizes or requires an unplanned package change.

The meaningful gaps are not silently waived: current official-PyPI freshness and online advisory evidence are blocked by the per-run disclosure authorization required by ET-031 and ET-035, and tracked dev/build dependency governance is not defined. These are R3 governance items, not runtime defects or evidence that an upgrade is needed.

## Non-Changes

- No runtime dependency, hash, manifest, constraint, lock file, build setting, test expectation, API, schema, source code, CI configuration, remote, commit, tag, release, or `.gitignore` change.
- No package, scanner, advisory database, or wheel binary was downloaded, installed, updated, removed, rebuilt, or added.
- `wheelhouse/` remains pre-existing, local, untracked, intentionally visible, and untouched.
- No online package-index or advisory query was completed and no unverified network result is asserted.

## Verification

| Check | Result |
|---|---|
| Release references (`HEAD`, `main`, `origin/main`, `v0.1.0^{}`) | Pass - all resolve to `434cf37c06c7f8652a28f9cda9fa30b99646c365`. |
| Dependency-manifest and installed-runtime comparison | Pass - applicable pins match; marker behavior is correct. |
| `pip check` | Pass - no broken requirements. |
| Retained ET-034 offline Grype evidence | Pass - recorded 2026-07-23 execution exited 0 with no matches in the retained v6.1.9 database boundary; ET-041 performed no scan. |
| Dependency/build surface inventory | Pass - all declared and absent management surfaces recorded. |
| Full regression (.venv\\Scripts\\python.exe -m pytest -q -p no:cacheprovider) | Pass - 238 passed. |
| git diff --check and ET-041 trailing-whitespace check | Pass. |

This task changes governance documentation only and the full regression nevertheless passes; no runtime behavior change is evidenced.

## IR Readiness and Next Step

ET-041 is ready for an IR review limited to the inventory, evidence boundaries, classifications, and renewal policy. The review must not treat the offline scan as a permanent vulnerability guarantee or the blocked freshness check as a no-change finding.

After IR approval, proceed with **ET-042 - Wheelhouse Operational-Documentation Scope Decision**, as reserved by ET-039. Separately, a future evidence-renewal work order may perform official-PyPI freshness and OSV/GitHub advisory checks only after the user explicitly authorizes the limited metadata disclosure named in ET-031 and ET-035.
