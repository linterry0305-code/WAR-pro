# ET-031 — Dependency Security Evidence Strategy

| Field | Value |
|---|---|
| Status | Closed — IR-026 approved |
| Work type | Governance / dependency-security evidence strategy |
| Evidence baseline | `87dcc0b` |
| Review package | IR-026 |
| Scope | Documentation and evidence-policy definition only |

## Background

`requirements-et026.txt` is the approved eight-package, exact/hash-pinned PyPI closure. `wheelhouse/` remains the local, untracked Windows offline-install artifact confirmed by ET-030. ET-026 records historical OSV and GitHub Advisory queries without claiming zero risk, while ET-029 records that current vulnerability and outdated-dependency evidence is not verified. No current policy defines future authorization, disclosure, retention, or scan-completion language.

## Objective

Define a reproducible, privacy-bounded strategy for future dependency-vulnerability evidence without executing a scan, installing a tool, changing a dependency, or contacting a third party.

## Architecture Boundary

This ET governs evidence only. It creates no runtime capability, package-management mechanism, network client, CI job, artifact store, or release workflow. ADR-0008 remains authority for the approved closure.

## Required Work

1. Confirm `requirements-et026.txt`, ET-026 S1/S2, ADR-0008, and ET-030 as the dependency baseline.
2. Define permitted scan modes, disclosure authorization, retention, and completion language.
3. Create ET-031, completion report, IR-026, and documentation-only traceability.
4. Verify no runtime, dependency, wheelhouse, CI, remote, `.gitignore`, or code change.

## Dependency-security evidence strategy

### Scan scope

A future scan SHALL cover the closure approved at scan time. The authoritative input is `requirements-et026.txt`: package name, exact version, marker applicability, and accepted SHA-256 hashes. The record SHALL state Git commit, interpreter/platform, manifest digest, and resolved applicable package list. Hash pinning, wheel hashes, and `pip check` establish installation integrity only; none is a vulnerability scan.

### Permitted scan modes

| Mode | Permitted source/tool class | Boundary | Required evidence |
|---|---|---|---|
| Offline | Locally available scanner plus pre-obtained advisory dataset | No network; both already present and approved | Scanner name/version; dataset source/version/date/digest; command; closure input; findings; exit status; evidence SHA-256 |
| Online | Exact-version OSV (`PyPI`) and GitHub Advisory Database (`pip`) queries through a reviewed client or documented direct procedure | Sends only package name, exact version, ecosystem, and query time to those services | Authorization; source URLs/API versions; request scope; responses/findings; timestamps; closure input; procedure; evidence SHA-256 |

No other scanner, package index, telemetry service, dependency/SBOM/source upload, credential, local path, environment dump, or wheel binary may be sent without separate explicit authorization and, if applicable, a separate work order.

### Authorization boundary

Online scanning requires explicit per-run user authorization before any request. It SHALL name services, confirm the limited fields, and state target Git commit/closure. ET-026 historical authorization does not authorize a later scan. If absent, expired, too broad, or needing additional data, stop as **Not run — authorization absent or insufficient**.

Offline scanning needs no disclosure authorization, but SHALL stop if scanner or dataset acquisition, installation, update, or change is needed. That preparation is a separate implementation work order.

### Evidence retention

Each scan SHALL retain a dated, immutable evidence package in version-controlled governance documentation unless policy forbids committing necessary evidence. It SHALL include: scan ID/UTC timestamp; Git commit and state (including pre-existing untracked artifacts); interpreter/platform/scanner-client/dataset-or-service versions; exact closure input and manifest SHA-256; authorization reference or no-network statement; reproducible procedure without secrets; complete responses/findings including no-finding output and failures; result classification, reviewer, residual-risk statement, and retained-file SHA-256 digests.

Credentials, tokens, private URLs, machine usernames, local absolute paths, wheel binaries, and unrelated environment inventories SHALL NOT be retained. If required evidence cannot be safely retained, status is **Evidence incomplete** until approved external retention/access policy exists.

### Completion language

A work item may state **“vulnerability scan completed”** only when: (1) closure comes from the approved manifest at an identified commit; (2) every applicable package/version was processed by an approved offline dataset or both named online sources; (3) authorization/no-network boundary was satisfied and recorded; (4) all responses, failures, and findings are retained; and (5) independent review finds no missing evidence or scope breach.

The phrase never means “no vulnerabilities,” “secure,” or “zero risk.” Findings must be reported. Any missing source, package, authorization, retention item, or review is **Not completed** or **Evidence incomplete**. An outdated-dependency check is separate and not authorized or defined here.

## Deliverables

- `tasks/ET-031-dependency-security-evidence-strategy.md`
- `tasks/ET-031-completion-report.md`
- `tasks/IR-026-et-031-dependency-security-evidence-strategy-review.md`
- Minimal ET-031 / IR-026 traceability entry

## Definition of Done

1. Strategy distinguishes installation integrity and vulnerability evidence.
2. It defines boundaries, authorization, retention, and truthful completion language.
3. It does not scan, install, download, query, or disclose dependency data.
4. No ADR/RCR is needed: no architecture, requirement, dependency, interface, or implementation change.
5. IR-026 approves with no blocking finding.

## Runtime Boundary

No runtime code runs or changes. No package, scanner, advisory database, manifest, or wheelhouse content is installed, downloaded, queried, rebuilt, moved, or modified.

## Backward Compatibility

Maintained. Closure, runtime behavior, wheelhouse policy, and ET-026 historical evidence stay unchanged.

## Architecture Impact

None. Future scanner installation, dataset acquisition, network client, CI automation, artifact retention service, or dependency change requires a separate implementation work order and applicable architecture review.

## Validation Plan

Inspect stated records and final Git diff. From repository root run `.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider`, `.venv\Scripts\python.exe -m pip check`, and `git diff --check`.

## Regression Plan

Full regression must remain 238 passed. Any different result, failed `pip check`, or non-documentation diff prevents closure.
