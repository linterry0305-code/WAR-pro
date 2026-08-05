# ET-066 — Packaging-Time Dependency Offline Security Review and SBOM Evidence (Work Order)

| Field | Value |
|---|---|
| Status | Authorized — execution halted by Stop Condition (see Execution Record) |
| Work type | Governance evidence / offline dependency vulnerability scan (packaging-time-only closure) |
| Repository baseline | HEAD `9d6dd9cf71b63bd033131ce73e207433bddf6de1` |
| Authorization | Product Owner, this session, explicit chat instruction (read-only reuse of existing ET-033 assets; no acquisition, no update, no network) |

## 1. Purpose

Produce a hash-bound, offline-generated SBOM and vulnerability-scan evidence set for the seven packaging-time-only dependencies PyInstaller packaging introduced into this Repository's `.venv` (ET-062), using only the already-approved, already-acquired ET-033 offline security assets (Grype, Syft, Grype vulnerability database). This closes engineering evidence toward REQ-12216 without discharging it, without touching the Requirements Catalog or Traceability Matrix, and without declaring any Release Blocker (RB-6, RB-7, RB-10) satisfied.

## 2. Governing Requirements

- **RCR-007** line 44: `REQ-12216 | The v0.3.0 release binary and any newly introduced packaging-time dependency SHALL complete an offline security/dependency review before release.`
- **ADR-0012 D5**: "A Windows 11 smoke test and an offline security/dependency scan of the new packaging-time dependencies must both be completed before release, regardless of signing status."
- **ADR-0012 Consequences / Phase K sequence**: `... PyInstaller Packaging, Windows Smoke Test, Security and SBOM, Release Candidate and Publication` — this ET is Phase K Step 8, "Security and SBOM."
- **IR-058 §23**: `RB-6 | Offline security review | Standing — no record exists`; `RB-7 | SBOM | Standing — no artifact exists`.
- **GOV-019 Execution Record**: RB-6 and RB-7 "Standing, unchanged... explicitly out of ET-065's scope"; RB-10 "Standing — narrowed," compound blocker requiring REQ-12214 and REQ-12216, neither implemented.
- **ET-062 / IR-075**: established the seven-package packaging-time-only closure and its acquisition provenance (PyInstaller `6.21.0` from PyPI, five build-time dependents installed alongside it).
- **ET-033 / ET-034**: established and revalidated the offline Grype/Syft/database asset store at `C:\Users\林豐穎\Documents\Codex\war-pro-security-assets-et033`, with "future updates require a separate authorized acquisition event" — this ET performs no such acquisition.

## 3. Repository Baseline (re-derived this session, independent of any prior summary)

| Check | Value |
|---|---|
| Repository root | `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill` |
| Branch | `main` |
| HEAD (full SHA) | `9d6dd9cf71b63bd033131ce73e207433bddf6de1` |
| HEAD subject | `docs(ir-087): independently review GOV-019 reconciliation` |
| HEAD parent | `a33b3986873b00ec40f3e0a890c451ba440ec15a` |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` |
| Ahead / behind `origin/main` | 44 ahead / 0 behind |
| `git status --short` | exactly `?? wheelhouse/` (12 untracked `.whl` files under it; no other entry) |
| Staged / unstaged tracked diff | empty (`git diff --stat`, `git diff --cached --stat` both empty) |
| `git diff --check` | clean, exit 0 |
| Tags | `v0.1.0`, `v0.2.0` |

No modification or untracked file other than `wheelhouse/` was present. The Stop Condition for a dirty working tree ("若除 wheelhouse/ 外存在任何修改或未追蹤檔案，立即停止") was **not** triggered.

## 4. Exact Seven-Package Scope

`pyinstaller==6.21.0`, `altgraph==0.17.5`, `packaging==26.2`, `pefile==2024.8.26`, `pyinstaller-hooks-contrib==2026.6`, `pywin32-ctypes==0.2.3`, `setuptools==83.0.0`.

## 5. Explicit Inclusions and Exclusions

**Included**: the seven packages above only, as actually installed in this Repository's `.venv` (Python `3.14.2`, Windows amd64).

**Excluded**: `pip`; `wheel`; `pytest` and its dependency chain (note: `packaging` is independently required by `pytest` as well as by `pyinstaller`/`pyinstaller-hooks-contrib` — it remains in scope solely because it is `pyinstaller`'s own transitive dependency, not because of the `pytest` edge); the existing eight-package runtime dependency closure (ADR-0008/RCR-001); the Python standard library; Windows system DLLs; the frozen binary; any release artifact; `wheelhouse/`.

## 6. Product Owner Authorization

This session's chat instruction is the authorization source, per this Repository's own established pattern (IR-073's finding, reaffirmed by ET-062/IR-075: "this session's own execution instruction — not a repository-resident artifact — is the authorization source," found valid and consistent with this Repository's governance discipline). The authorization explicitly permits: read-only reuse of the ET-033 asset store; execution of the existing Grype/Syft binaries against a newly created packaging-time manifest/SBOM; writing new evidence under `evidence/et-066/`. It explicitly excludes: downloading any new tool; updating Grype, Syft, or the vulnerability database; any new acquisition event; outbound network access; modifying the ET-033 asset store, `wheelhouse/`, or any installed package.

## 7. External Tool/DB Path (no network, no acquisition)

| Asset | Path |
|---|---|
| Asset store root | `C:\Users\林豐穎\Documents\Codex\war-pro-security-assets-et033` |
| Grype executable | `tools\grype.exe` |
| Syft executable | `tools\syft.exe` |
| Grype database | `db\6\vulnerability.db` (schema directory `6`) |

## 8. No-Network Requirement

`GRYPE_DB_AUTO_UPDATE=false`, `GRYPE_CHECK_FOR_APP_UPDATE=false`, `SYFT_CHECK_FOR_APP_UPDATE=false` must be set for every tool invocation. No download, install, update, or outbound query of any kind is authorized.

## 9. Tool and DB Integrity Verification (required before any scan)

Re-verify, independently, against ET-033/ET-034's recorded evidence:

| Item | Required check |
|---|---|
| Grype executable SHA-256 | must equal `752108b8dbf71be11dc5620e6d419caff1b4e71a0f92d9a7d35acabe725c907a` |
| Syft executable SHA-256 | must equal `9ac06a6fa07f9d083ac2a8f96f06f54ab4a75840f2331b5d6077d9cf85268e52` |
| Grype DB SHA-256 | must equal `b1c93f49f0bf15ed9c466e2197c22f7be95fba8b841d74e42d85867effafcdbd` |
| Grype version | `0.112.0` |
| Syft version | `1.44.0` |
| DB schema version | `v6.1.9` |
| DB build time | `2026-07-23T07:03:49Z` |
| DB reported validity (`grype db status`) | must be usable as offline evidence; an `invalid` result is treated as a blocking condition, consistent with ET-034's own stated precedent ("A hash mismatch, invalid DB, non-offline execution, or unparseable result would have left both tasks Open/Blocked") |

## 10. Canonical Scan Pipeline (as planned; see Execution Record for what actually ran)

1. Reconstruct the seven-package closure from `.venv` install metadata (`pip show`, dist-info `METADATA`/`RECORD`), binding each entry to its package-metadata SHA-256, Windows platform, Python `3.14.2`, HEAD SHA, PyInstaller version, and `desktop_app.spec` SHA-256.
2. Write a deterministic, parseable `packaging-time-dependencies.txt` manifest containing exactly the seven pinned entries, nothing else.
3. `syft.exe file:<manifest> -o json` → `packaging-time-dependencies.sbom.json`, offline, package set verified identical to the manifest.
4. `grype.exe sbom:<SBOM> -o json` → `packaging-time-dependencies.grype.json`, offline.
5. If `matches == []`: assemble full evidence set, run fresh regression (`pytest -q`, `pip check`, `git diff --check`), write IR-088, and only then evaluate the commit gate.
6. If `matches` is non-empty, or any prior integrity/validity check fails: **Stop Condition** — preserve raw findings only, no severity classification, no suppression, no allowlist, no commit.

## 11. Evidence Contract (fixed in advance; filenames not to be changed after execution)

`evidence/et-066/packaging-time-dependencies.txt`, `packaging-time-dependency-inventory.json`, `packaging-time-dependencies.sbom.json`, `packaging-time-dependencies.grype.json`, `execution.json`, `tool-and-db-status.json`, `provenance.json`, `sha256.json`, `scan-summary.json`. Any file not actually produced because a Stop Condition halted the pipeline before that stage must be explicitly recorded as **not produced** in the Execution Record, not silently omitted.

## 12. Authorized File Boundary

Only new files under: `tasks/ET-066-...-work-order.md` (this file), `tasks/ET-066-...-execution-record.md`, `tasks/IR-088-...md`, `evidence/et-066/**`. No other path may be created or modified. In particular: `desktop_app/**`, `tests/**`, `adr/**`, `schemas/**`, `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md`, `pyproject.toml`, all existing ET/GOV/IR files, `docs/**`, `war_pro/**`, `config/**`, `desktop_app.spec`, `wheelhouse/**`, `.venv/**`, and the external Grype/Syft/DB asset store are all out of bounds.

## 13. Acceptance Criteria

1. Seven-package closure independently confirmed against `.venv` metadata, matching §4 exactly.
2. Tool/DB identity confirmed identical to ET-033/ET-034 evidence.
3. Tool/DB usable for an offline scan (validity check passes).
4. Manifest contains exactly seven hash-bound entries, deterministic ordering.
5. Syft exit 0; SBOM package set exactly matches the manifest.
6. Grype exit 0; JSON parseable.
7. `matches == []`.
8. All evidence files listed in §11 present, cross-referenced by SHA-256, and bound to HEAD SHA / Python version / platform / PyInstaller version / `desktop_app.spec` hash / tool-DB identity.
9. `pytest -q`, `pip check`, `git diff --check` all clean, no unexplained regression.
10. Authorized File Boundary respected exactly.
11. No completion-language violation (§14).
12. IR-088 raises no blocking condition.

## 14. Stop Conditions

- Any working-tree modification/untracked file other than `wheelhouse/` at baseline.
- Any of RCR-007/ADR-0012/IR-058/GOV-019 citation not verbatim-matching primary text.
- Seven-package metadata inconsistent with the fixed scope (§4) — the list may not be self-adjusted.
- Tool or DB identity (hash, version, schema) inconsistent with ET-033/ET-034 evidence.
- Tool or DB reported as invalid/unusable for offline scanning.
- Any network access, download, update, or acquisition attempt.
- Non-zero exit or unparseable JSON from Syft or Grype.
- `matches` non-empty in the Grype result.
- Any Authorized File Boundary violation.

Any Stop Condition halts the pipeline at that point; only the findings up to and including the triggering check are preserved as evidence; no severity judgment, suppression, allowlist, or "safe" declaration may be made; no commit occurs.

## 15. Completion Language Restrictions

Permitted: "packaging-time dependency offline scan completed," "packaging-time dependency SBOM produced," "engineering evidence complete," and — only if REQ-12216's full pipeline actually completes — "REQ-12216 engineering evidence completed; governance reconciliation and release verification remain pending."

Prohibited, regardless of scan outcome: "v0.3.0 secure," "release-safe," "release-ready," "RB-6 discharged," "RB-7 discharged," "RB-10 discharged," "REQ-12216 unqualifiedly implemented," "frozen binary reviewed," "release artifact reviewed."

## 16. Review Requirements

A session-level review (IR-088) must be produced regardless of outcome, explicitly disclosing it is the same session as this ET's own execution and is not an organization-independent review. It must re-check the seven-package closure, manifest/SBOM completeness, the Grype result (or the Stop Condition, if one triggered), offline execution, tool/DB provenance, evidence hashes, the Authorized File Boundary, completion language, and the release-readiness boundary.

## 17. Commit Policy

No commit is made unless **every** Acceptance Criterion in §13 is met. If a Stop Condition triggers, the outcome is recorded as **Stop Condition Triggered**, nothing is staged, and no commit occurs.
