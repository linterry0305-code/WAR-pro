# ET-041 Evidence-Correction Addendum

| Field | Value |
|---|---|
| Addendum | ET-041 evidence correction |
| Date | 2026-07-24 |
| Related task | ET-041 - Dependency Security and Freshness Evidence Renewal Plan |
| Related review | IR-035 - Approved with Conditions |
| Decision | B - correct ET-041 to reuse retained 2026-07-23 ET-034 evidence; no 2026-07-24 scan is claimed |
| Release baseline | `HEAD`, `main`, `origin/main`, and `v0.1.0^{}` resolve to `434cf37c06c7f8652a28f9cda9fa30b99646c365` |

## Issue

ET-041 stated that Grype was rerun on 2026-07-24. IR-035 found no retained 2026-07-24 raw result, execution record, command record, or digest that could independently substantiate that claim. IR-035 therefore approved ET-041 with the condition that the claimed renewal be retained as auditable evidence or that ET-041 be corrected to describe review of the existing ET-034 evidence.

## Evidence Search

The repository was searched, excluding `wheelhouse/`, for `2026-07-23`, `2026-07-24`, `ET-034`, `ET-041`, `Grype`, `v6.1.9`, scan output, command, and hash references. The search found the following retained ET-034 evidence only:

| Artifact | Recorded fact |
|---|---|
| `evidence/et-034/execution.json` | 2026-07-23T08:10:50.3809755Z; offline-update settings and the Syft/Grype commands |
| `evidence/et-034/tool-and-db-status.json` | Grype 0.112.0, Syft 1.44.0, valid local DB schema v6.1.9 built 2026-07-23 |
| `evidence/et-034/requirements-et026.grype.json` | Retained raw Grype JSON result |
| `evidence/et-034/scan-summary.json` | Exit status 0 and `match_count: 0` at the recorded 2026-07-23 timestamp |
| `evidence/et-034/sha256.json` | Digests for the input, executables, DB, SBOM, and result artifacts |

The retained Grype result digest is `94600b257b7ab927ecff0bebc23aa3df1d6b6aba1f1cc00f8335d37ef83dd2d5`. No 2026-07-24 Grype output, execution record, command record, or digest was found. This absence is recorded as a correction, not reconstructed or inferred as historical evidence.

## Decision and Correction

Decision B is adopted. ET-041 now states that it reviewed and reused the bounded 2026-07-23 ET-034 evidence. It no longer claims a 2026-07-24 Grype rerun, scan time, exit status, or match count. The recorded `match_count: 0` remains solely the result of the ET-034 scan against its recorded SBOM, matcher, and v6.1.9 database at its recorded time; it is not a zero-vulnerability or current-freshness assertion.

## Non-Changes

- IR-035 is not edited; its historical review conclusion remains intact.
- No Grype scan was run and no scanner, database, package, or evidence artifact was downloaded, updated, installed, rebuilt, or removed.
- No dependency, runtime, API, schema, test, release artifact, remote, tag, or commit changed.
- `wheelhouse/` was neither read nor changed.
- No PyPI, OSV, or GitHub Advisory query was made.

## Verification

- `git diff --check` passes.
- The modified and new Markdown documents have no trailing whitespace.
- Full regression is not rerun because this addendum and its aligned ET-041 wording are documentation-only; they do not alter executable code, dependencies, manifests, schemas, or test expectations. This follows IR-035's explicit allowance for a short evidence-correction addendum without repeat full regression.
- `pip check` is run as a lightweight environment-integrity confirmation; it is not vulnerability or freshness evidence.

## Closure Recommendation

The sole IR-035 condition is resolved: ET-041 no longer makes an unretained 2026-07-24 renewal claim and instead accurately cites the independently verifiable 2026-07-23 ET-034 evidence. As Architecture Reviewer, Security Evidence Reviewer, and Governance Maintainer, the recommendation is to confirm IR-035's conditional approval and mark ET-041 **Closed**. The next independent work item is ET-042 - Wheelhouse Operational-Documentation Scope Decision, subject to its existing prohibition on inspecting or modifying `wheelhouse/`.
