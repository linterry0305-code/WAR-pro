# ET-033 — Approved Offline Security Asset Acquisition

| Field | Value |
|---|---|
| Status | Closed — IR-028 approved |
| Work type | Governance tooling / offline vulnerability evidence |
| Evidence baseline | `77e3bb8` |
| Review package | IR-028 |
| Authorization | Product Owner authorized download and installation of offline security assets |

## Objective

Acquire, verify, retain, and use an offline dependency-vulnerability capability without changing runtime code, dependencies, requirements, wheelhouse, CI, remote, `.gitignore`, or application source.

## Selected solution

| Component | Version | Role | Reason |
|---|---|---|---|
| Anchore Grype | `0.112.0` | Local vulnerability matcher | Mature Windows scanner with a locally retained database and explicit update disablement. |
| Anchore Syft | `1.44.0` | SBOM generator | Same publisher/version family that Grype reports; reliably catalogs Python hash-pinned requirements into Grype's native input format. |
| Grype database | Schema `v6.1.9`; built `2026-07-23T07:03:49Z` | Advisory dataset | Locally retained and status-validated by Grype. |

`pip-audit` and online OSV/GitHub queries were not selected because this approved scan path must not disclose dependency data after acquisition. Syft is a repository-external governance tool, not a project dependency.

## Integrity and retention evidence

Tools, database, SBOM, database status, and raw results are retained in the approved local security-asset store outside the repository and `wheelhouse/`. No machine path, credential, wheel binary, or raw environment inventory is committed.

| Asset | Verification | SHA-256 / status |
|---|---|---|
| Grype Windows archive | Official Anchore GitHub immutable release `v0.112.0`; local archive matched publisher checksum manifest | `94ae49ced125fca7590fd35dfa96e36f68760cefff9a653c92fa8f6842777879` |
| Grype checksum manifest | Official release asset | `6294bee2e41b4af0c6f603b049b836b8dab25e39dac12343c7b69dfa9e7f1399` |
| Extracted Grype executable | Hash after verified extraction | `752108b8dbf71be11dc5620e6d419caff1b4e71a0f92d9a7d35acabe725c907a` |
| Syft Windows archive | Official Anchore GitHub immutable release `v1.44.0`; local archive matched publisher checksum manifest | `195e786eb84ec145854f20528992e86637c77d1968731dfe6ce850c90e28f47a` |
| Syft checksum manifest | Official release asset | `fa24ce6cafe6edbdba166414ce79de8142fbc217f8167e418dfb09e5aedfbf4e` |
| Extracted Syft executable | Hash after verified extraction | `9ac06a6fa07f9d083ac2a8f96f06f54ab4a75840f2331b5d6077d9cf85268e52` |
| Database archive | Publisher metadata supplied `sha256:4089fed48894694510d7e5e2f7b9c261bc636eae459ae881f479a2e61c946046`; Grype reported `valid` | Publisher checksum plus Grype validation |
| Retained database | Local post-import database | `b1c93f49f0bf15ed9c466e2197c22f7be95fba8b841d74e42d85867effafcdbd` |

No signature verification is claimed: publisher signature assets exist, but no pre-approved local signature trust chain was available. SHA-256 verification against publisher immutable-release manifests was completed.

## Offline scan evidence

`requirements-et026.txt` SHA-256: `490afa2ae939901d0b96b7df8d7d1a320df15e6f435f8c83f6f253bfaef079f4`. A byte-identical external copy was cataloged by Syft to native JSON SBOM SHA-256 `ca05aac7ab884d7091527c7a72c10701746302c46cc3849551cd5b26023a6e5d`.

The manifest declares eight packages. On the approved Python 3.14 environment, seven apply because `typing-extensions==4.16.0` has marker `python_version < "3.13"`. Syft cataloged all eight declarations, conservatively including the inactive conditional package.

| Check | Result |
|---|---|
| Network boundary | Explicit local DB cache and `GRYPE_DB_AUTO_UPDATE=false`; no query/upload during scan. |
| Procedure | `grype sbom:<local-syft-json> -o json=<local-result-json>` |
| Exit status | `0` |
| Findings | Raw result has `"matches":[]`; no matching vulnerabilities reported by this database and matcher at scan time. |
| Raw result SHA-256 | `ada7db59517edb3e87f8f6f511b34da541bdf101d92848ea4a541d76d62387c9` |

## Update governance

Future updates require a separate authorized acquisition event recording version, publisher provenance, supplied checksum, local SHA-256, timestamp, and a new result digest. Future offline scans must use the local cache with automatic DB update disabled, regenerate an SBOM from the approved manifest, and retain raw output. Online scans, uploads, telemetry, index access, remediation, CI automation, and outdated-dependency checks remain outside this authorization.

## Scope verification

Only ET-033, its completion report, IR-028, and a traceability entry change in this repository. No runtime, schema, test, dependency, requirements, wheelhouse, CI, remote, `.gitignore`, or application-code file is modified.
