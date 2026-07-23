# ET-035 - Dependency Freshness Governance Strategy

| Field | Value |
|---|---|
| Status | Closed - IR-030 approved |
| Work type | Governance / dependency-freshness evidence strategy |
| Evidence baseline | `b7ee9d3` |
| Review package | IR-030 |
| Scope | Documentation and evidence-policy definition only |

## Objective and Boundary

Define a reproducible, privacy-bounded process for dependency-version freshness evidence. ET-035 does not query a service, acquire metadata, install a tool, change a package, or authorize an upgrade. The eight-package exact/hash-pinned closure in `requirements-et026.txt`, ADR-0008, and the local untracked `wheelhouse/` policy remain unchanged. This ET creates no runtime, package-management, network, CI, release, or source-code capability.

## Freshness Check Process

A future check SHALL identify the target commit; verify `requirements-et026.txt` and `pyproject.toml`; record every applicable package after marker evaluation, approved version, and manifest SHA-256; obtain metadata only through an approved mode; retain a result, error, or skip for every package; compare without changing a package; and classify evidence as Complete, Incomplete, or Not run. IR review is required before evidence supports a change proposal.

A freshness result is neither a vulnerability scan, compatibility test, security approval, nor authority to upgrade.

## Permitted Modes

| Mode | Permitted source/tool | Boundary | Required evidence |
|---|---|---|---|
| Offline | Already-approved local metadata snapshot or package-index mirror with provenance, timestamp, version, and SHA-256 | No network; no acquisition, install, or update | Source provenance/timestamp/digest, tool version, command, closure input, per-package result, exit status |
| Online | Official PyPI JSON or Simple metadata endpoint, or a reviewed client that queries only official PyPI metadata | Explicit user authorization for each run | Authorization, source/API, request fields, package names, timestamps, results/errors, closure input, evidence digests |

No other package index, telemetry service, dependency/SBOM/source upload, credential, wheel binary, local path, complete environment dump, or third-party analysis service may be used without separate explicit authorization and a work order where appropriate. `pip list --outdated` is allowed only when its request behavior is evidenced under an approved online or offline mode; it is not independently authorized.

## Authorization and Disclosure

Online checking needs per-run explicit user authorization naming official PyPI, target commit and manifest, and limited disclosed fields: package name, approved exact version if transmitted, required compatibility metadata, and query time. Earlier security-scan authorization does not authorize freshness checks. If authorization is absent, stale, too broad, inconsistent with the chosen client, or needs extra data, stop as **Not run - authorization absent or insufficient**.

Offline checking needs no disclosure authorization, but stop as **Not run - approved metadata unavailable** if a tool, dataset, mirror, install, update, or acquisition is required. Those actions require a separately authorized implementation ET.

## Evaluation and Implementation Trigger

A newer version is a review signal, not a decision. Evaluate package role; release compatibility; applicable Python and Windows-wheel support; interaction with `jsonschema` format checking and ADR-0008; vulnerability, regression, license, supply-chain, and separately authorized release-note evidence; and expected schema, runtime, test, wheelhouse, CI, and rollback impact.

ET-035 SHALL NOT install, pin, download, add to `wheelhouse/`, or commit a version. Any candidate requiring a package, hash, wheel, manifest, compatibility, security, CI, or runtime change SHALL have a separate implementation ET and architecture review. A changed approved closure, architecture boundary, requirement baseline, or interface contract also requires an ADR or RCR as applicable.

## Evidence Retention and Completion Language

Each check SHALL retain a dated review package: check ID/UTC time; Git commit/state and pre-existing `wheelhouse/`; interpreter/platform/client and metadata-source version; closure/marker resolution/manifest SHA-256; authorization or no-network statement; reproducible procedure without secrets; per-package results/errors/skips; result classification, reviewer decision, residual risk, and SHA-256 evidence digests. Do not retain credentials, private URLs, usernames, local absolute paths, wheel binaries, unrelated environment inventories, or unauthorized fields. Unsafe or incomplete retention is **Evidence incomplete**.

State **dependency freshness check completed** only when every applicable package has retained comparison evidence from an approved offline source or explicitly authorized official-PyPI check, the closure is identified, failures/skips are retained, and IR review finds no breach. It does not mean current, secure, compatible, supported, or approved for upgrade. Any omitted package, unavailable metadata, authorization defect, or retention defect is **Incomplete** or **Not run**.

## Deliverables, Validation, and Rollback

Deliver ET-035, its completion report, IR-030, and a minimal traceability entry. Verify no runtime, dependency, requirement, wheelhouse, CI, remote, `.gitignore`, or source change. Run `.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider`, `.venv\Scripts\python.exe -m pip check`, and `git diff --check`; regression must remain 238 passed. This documentation-only commit rolls back by one `git revert` without changing runtime, dependencies, wheelhouse, CI, or remote configuration.