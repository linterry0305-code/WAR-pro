# ET-034 - Offline Dependency Security Scan Closure and Evidence Consolidation

| Field | Value |
|---|---|
| Status | Closed - IR-029 approved |
| Work type | Governance evidence / offline dependency vulnerability scan |
| Evidence baseline | 9f5465e |
| Related blocked task | ET-032 / IR-027 |

## Objective

Revalidate the ET-033-approved offline capability, regenerate machine-readable SBOM and vulnerability evidence without network access, and close the ET-032 enablement blocker on verified evidence.

## Approved boundary

Only the existing ET-033 assets are used: Anchore Grype 0.112.0, Anchore Syft 1.44.0, and the local valid Grype schema v6.1.9 database at C:\Users\林豐穎\Documents\Codex\war-pro-security-assets-et033. No download, update, installation, external query, telemetry, dependency-data disclosure, or change to runtime, dependencies, requirements, wheelhouse, CI, remote, .gitignore, or application code occurred.

## Revalidation evidence

| Asset | Verified value |
|---|---|
| Grype executable | 0.112.0; SHA-256 752108b8dbf71be11dc5620e6d419caff1b4e71a0f92d9a7d35acabe725c907a |
| Syft executable | 1.44.0; SHA-256 9ac06a6fa07f9d083ac2a8f96f06f54ab4a75840f2331b5d6077d9cf85268e52 |
| Grype DB | schema v6.1.9; status valid; SHA-256 b1c93f49f0bf15ed9c466e2197c22f7be95fba8b841d74e42d85867effafcdbd |
| requirements-et026.txt | SHA-256 490afa2ae939901d0b96b7df8d7d1a320df15e6f435f8c83f6f253bfaef079f4 |

All values match ET-033.

## Offline evidence

GRYPE_DB_CACHE_DIR selected the local DB. GRYPE_DB_AUTO_UPDATE=false, GRYPE_CHECK_FOR_APP_UPDATE=false, and SYFT_CHECK_FOR_APP_UPDATE=false were set.

Commands: syft.exe file:requirements-et026.txt -o json; grype.exe sbom:requirements-et026.sbom.json -o json.

Machine-readable artifacts retained in evidence/et-034/:

| File | SHA-256 |
|---|---|
| requirements-et026.sbom.json | f8bedcc9c0d1e3a3c203ed91403953023d931099fdb8f936599113339e2de8bb |
| requirements-et026.grype.json | 94600b257b7ab927ecff0bebc23aa3df1d6b6aba1f1cc00f8335d37ef83dd2d5 |
| execution.json | d0a86ef97e0b16b900b72098df7dd06aaf893f9e57cab5d97be71be80b208e2b |
| tool-and-db-status.json | 9b2532e2c84b73a7dec61b408cbdc71dfc78963c99c0223cf16b2fff957b6619 |
| sha256.json; scan-summary.json | machine-readable digest index and bounded result statement |

## Result and decision

At 2026-07-23T08:10:50.3809755Z, Grype exited 0 and the parseable result has matches: []. This means the retained database and matcher reported no matching vulnerabilities for this SBOM at that time. It does not establish that no vulnerabilities exist, that dependencies are secure, or that a later database would report the same result.

ET-032's sole blocker was absence of an approved, verifiable offline scanner and database. ET-033 supplied those assets and this task revalidated them, so ET-032 and IR-027 are closed without changing their original inventory facts. A hash mismatch, invalid DB, non-offline execution, or unparseable result would have left both tasks Open/Blocked; none occurred.
