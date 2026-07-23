# ET-032 — Offline Dependency Security Scan Enablement

| Field | Value |
|---|---|
| Status | Closed - blocker resolved by ET-033 assets and ET-034 / IR-029 evidence |
| Work type | Governance / offline security-scan readiness |
| Evidence baseline | `4ec7a0f` |
| Review package | IR-027 |

## Objective

Perform a read-only inventory of locally available scanners, advisory datasets, caches, and approved dependency inputs. Execute a scan only if an approved scanner and dataset are already present, completely offline, and integrity-verifiable.

## Authorization boundary

This execution is limited to read-only inspection and governance preparation. No tool or dataset may be downloaded, installed, upgraded, removed, queried, or modified. No third-party service may be contacted and no dependency data may be disclosed.

## Inventory evidence

| Asset | Result | Evidence / limitation |
|---|---|---|
| Offline scanner in project or PATH | Not found | `Get-Command pip-audit,safety,grype,trivy,syft,osv-scanner` returned no executable. |
| Scanner in `.venv` | Not found | `.venv\Scripts\python.exe -m pip list --format=freeze` contains no vulnerability scanner. |
| Advisory dataset/database in repository | Not found | No advisory, OSV, vulnerability database, SARIF, or SBOM inputs found. |
| Advisory dataset in local cache | Not usable as evidence | General pip HTTP cache entries have no identifiable source/version/schema/digest and are not approved datasets. |
| SBOM/lock input | Not found | Approved input remains `requirements-et026.txt`. |
| Historical governance records | Present but not current | ET-026/ADR-0008 historical OSV/GitHub checks are not current offline evidence. |
| Wheelhouse | Present | Existing 12-wheel untracked directory; unchanged and not an advisory dataset. |

## Decision

No approved scanner and advisory dataset were found with verifiable provenance and integrity evidence. No offline scan was executed. ET-032 is **Blocked — explicit acquisition/install authorization required** and must not be marked Closed.

## Required authorization for a future work order

The next implementation work order must explicitly name and authorize: scanner and exact version; executable/package SHA-256; advisory dataset source, version/date, schema and SHA-256; permitted staging and retention paths; and any permitted network acquisition. It must verify hashes before use, run with network disabled, retain scan output and manifest digest, and preserve all runtime, dependency, wheelhouse, CI, remote, `.gitignore`, and source boundaries.

## Validation

Run the existing checks after documentation changes: `.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider`, `.venv\Scripts\python.exe -m pip check`, and `git diff --check`. Any regression result other than `238 passed`, a clean `pip check`, or clean whitespace check prevents closure.

## Closure amendment

The original inventory finding remains historically accurate. ET-033 supplied approved assets and ET-034 revalidated them with fully offline, parseable scan evidence. ET-032 is Closed - blocker resolved by ET-034 / IR-029.
