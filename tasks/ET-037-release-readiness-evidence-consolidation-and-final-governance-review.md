# ET-037 - Release Readiness Evidence Consolidation and Final Governance Review

| Field | Value |
|---|---|
| Status | Closed - readiness gate not met; IR-032 approved |
| Work type | Documentation / evidence consolidation |
| Evidence baseline | `087f43c` |
| Review package | IR-032 |
| External activity | None |

## Objective and scope

Consolidate the release-readiness evidence established by ET-029 through ET-036 and make a bounded final governance verdict. This work does not create a remote, push, publish, tag, query a service, download or install an asset, or change runtime, dependencies, requirements, wheelhouse, CI, `.gitignore`, or application source.

## Consolidated evidence

| Area | Evidence | Result |
|---|---|---|
| Regression | Current `.venv` run | 238 passed |
| Installed dependency integrity | Current `.venv` `pip check` | No broken requirements found |
| Diff hygiene | Current `git diff --check` | Passed |
| Closure policy | ADR-0008 and `requirements-et026.txt` | Exact pins and hashes retained |
| Wheelhouse governance | ET-030 / IR-025 | Local, untracked, not committed, deliberately visible; 12 wheel hashes previously matched |
| Security policy | ET-031 / IR-026 | Offline and online evidence rules defined |
| Offline scanner assets | ET-033 / IR-028 | Grype 0.112.0, Syft 1.44.0, and valid Grype DB schema v6.1.9 recorded outside the repository |
| Offline scan conclusion | ET-034 / IR-029 | Scan summary records exit 0 and `matches: []`, bounded to its named DB and scan time |
| Freshness policy | ET-035 / IR-030 | Governed evidence process defined |
| Freshness result | ET-036 / IR-031 | Eight pins assessed; zero outdated at the recorded official-PyPI query times |

## Final governance verdict

**Not ready for a release-governance declaration.** Current functional, integrity, hash-pinning, wheelhouse-policy, and time-bounded freshness evidence is satisfactory. However, the ET-034 machine-readable evidence set cannot be treated as complete: standard JSON parsing succeeds for `scan-summary.json` but fails for five retained files (`execution.json`, `requirements-et026.grype.json`, `requirements-et026.sbom.json`, `sha256.json`, and `tool-and-db-status.json`) because their serialized Windows paths contain invalid JSON escape sequences.

The documented ET-034 claim that all six JSON artifacts are parseable is therefore not currently reproducible. The offline scan's human-readable conclusion is not discarded, but its required machine-readable evidence package is incomplete. The release-governance gate remains blocked until that evidence is repaired or regenerated and independently parsed under a separate, scoped work order.

## Classification

### Satisfied pre-release evidence

- Current regression, installed dependency integrity, and diff hygiene pass.
- The approved runtime closure remains exact-pinned and hash-pinned where required.
- Wheelhouse policy is explicit and its existing untracked state is intentional.
- A governed offline security-scan process and validated local scanner/database assets exist.
- A time-bounded official-PyPI freshness assessment reports zero outdated approved pins.

### Blocking condition

- ET-034's claimed machine-readable security-evidence package is not fully valid JSON. It must be repaired or regenerated and then parsed before a release-governance declaration can be made.

### Non-blocking limitations

- The vulnerability finding is bounded by the retained Grype DB, matcher, SBOM, and scan time; `matches: []` is not a claim of zero vulnerabilities.
- The database can become stale; future refreshes require the then-applicable authorization and governance process.
- ET-036 freshness is time-bounded and is not a compatibility, support, license, or upgrade-approval conclusion. `rfc3339-validator` remains a maintenance-age observation.
- No remote or upstream is configured. This does not diminish code or governance readiness by itself, but means push, remote synchronization, tag publication, and release publication cannot be performed or verified.

## Required follow-up

ET-038 must repair or regenerate the five invalid ET-034 evidence files without changing the approved dependency closure or application behavior, then verify all six ET-034 JSON files with a standards-compliant parser. Only after that evidence gate passes may a follow-on release-readiness review declare the repository ready on governance grounds. Configuring a remote, pushing, tagging, or publishing is a separate action requiring explicit user authorization.

## Validation and rollback

The current verification commands are `.venv\\Scripts\\python.exe -m pytest -q -p no:cacheprovider`, `.venv\\Scripts\\python.exe -m pip check`, and `git diff --check`. The ET-037 summary JSON is parsed as part of this work. This documentation-only commit is reversible with one `git revert` and does not restore or alter runtime, dependency, wheelhouse, CI, remote, or release state.
