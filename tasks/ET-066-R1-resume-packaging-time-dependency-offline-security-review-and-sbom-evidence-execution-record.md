# ET-066-R1 — Resume Packaging-Time Dependency Offline Security Review and SBOM Evidence (Execution Record)

| Field | Value |
|---|---|
| Status | **Complete — engineering evidence produced; not release-ready; RB-6/RB-7/RB-10 not declared discharged** |
| Predecessor | ET-066 (Stop Condition Triggered — halted, not Closed; `evidence/et-066/` preserved untouched as the historical record) |
| Governing strategy | ET-067 Security Asset Lifecycle Strategy, §4.6 Reuse Authorization — organization-independently approved by IR-090, no Defect, no remediation required |
| Repository baseline (this session, independent) | HEAD `05dc4eb5c88b1685c99da5de4ed1e5b6f6b3c09b` ("docs(ir-090): independently review ET-067 lifecycle strategy"), branch `main`, `origin/main` `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` (47 ahead / 0 behind), tags `v0.1.0`, `v0.2.0` |
| Working tree before execution | `?? wheelhouse/` only (matches ET-066's clean baseline) |
| Working tree after execution | `?? wheelhouse/`, `?? evidence/et-066-r1/` — no tracked file modified |
| Authorization | Product Owner, this session, explicit chat instruction electing **Path B** (§4.6 reuse), plus a second explicit chat decision ("A") authorizing the `requirements.txt` companion-file remediation (see §3 below) |

## 1. Product Owner §4.6 Reuse Authorization (recorded verbatim)

> I formally elect Path B defined by ET-067 §4.6. This is an explicit Product Owner decision. The existing Grype/Syft assets and vulnerability database SHALL be reused under the ET-067 §4.6 Security Asset Lifecycle Strategy. This authorization is made because: Identity has already been independently verified. SHA-256 chain remains intact. No corruption or publisher mismatch exists. The only prior Stop Condition was the database freshness policy. ET-067 established the formal governance mechanism for this exact scenario. IR-090 organization-independently approved that governance. Therefore this ET-066-R1 becomes the first operational use of ET-067 §4.6.

Recorded exactly as stated, not reinterpreted. Full record retained in `evidence/et-066-r1/tool-and-db-status.json`.

## 2. Fresh Repository and Asset Re-Verification (independent of ET-066's evidence)

| Check | Result |
|---|---|
| `grype.exe` SHA-256 | `752108b8...907a` — matches ET-033/034/066 |
| `syft.exe` SHA-256 | `9ac06a6f...268e52` — matches ET-033/034/066 |
| `vulnerability.db` SHA-256 | `b1c93f49...ffafcdbd` — matches ET-033/034/066 |
| Grype/Syft versions | `0.112.0` / `1.44.0` — unchanged |
| DB schema / build time | `v6.1.9` / `2026-07-23T07:03:49Z` — unchanged |
| `grype db status` (no override) | `valid:false`, built ~312.83h ago (default max 120h), exit 1 — **confirms the Stop Condition still applies absent an explicit override; nothing was silently bypassed** |
| Seven-package closure | Independently re-verified against `.venv` metadata; all 7 packages, all 7 METADATA SHA-256 values unchanged from ET-066 |
| `pip check` | Clean |

## 3. Technical Blocker Discovered and Remediated (disclosed, PO-authorized)

Executing the Work Order's literal §10 step 3 (`syft.exe file:packaging-time-dependencies.txt -o json`) produced **exit 0 but 0 artifacts** — Syft's python-package-cataloger does not recognize the Evidence-Contract-fixed manifest filename `packaging-time-dependencies.txt` as a parseable package listing (confirmed experimentally, outside the repository, that both `file:` and `dir:` scans of that exact filename yield 0 artifacts, while an identical-content file named `requirements.txt` yields the correct 7 artifacts). This was a latent defect in ET-066's original plan, never previously exercised because ET-066 halted upstream of this step.

This was disclosed to the Product Owner before any repository file was altered to work around it. Two options were presented; the Product Owner selected **Option A**: create a byte-identical companion file `requirements.txt` (SHA-256 `e50b25fa...bfdfbb4b272`, identical to the canonical manifest) inside `evidence/et-066-r1/`, feed that to Syft, and keep `packaging-time-dependencies.txt` as the canonical Evidence-Contract manifest of record. Both files are retained and hash-cross-referenced in `sha256.json`.

## 4. Canonical Pipeline — Actual Execution

| Step | Result |
|---|---|
| Manifest write | `packaging-time-dependencies.txt`, 7 pinned entries, SHA-256 `e50b25fa...bfdfbb4b272` — byte-identical to ET-066's manifest |
| Syft SBOM (`file:requirements.txt`) | Exit 0; **7 artifacts**, exact match to manifest (`altgraph 0.17.5`, `packaging 26.2`, `pefile 2024.8.26`, `pyinstaller 6.21.0`, `pyinstaller-hooks-contrib 2026.6`, `pywin32-ctypes 0.2.3`, `setuptools 83.0.0`) |
| Grype DB freshness override | `GRYPE_DB_MAX_ALLOWED_BUILT_AGE=336h0m0s` — a disclosed, bounded value (14 days) chosen to exceed the DB's measured age (~312.83h) with a small explicit margin; `GRYPE_DB_VALIDATE_AGE=false` (unbounded disable) was deliberately not used |
| Grype scan (`sbom:packaging-time-dependencies.sbom.json`) | Exit 0; DB reported `valid:true` under the override; **`matches: []`** |
| Regression: `pytest -q` | 557 passed, 7 skipped, 0 failed |
| Regression: `pip check` | Clean |
| Regression: `git diff --check` | Clean, exit 0 |

## 5. Evidence Produced

`evidence/et-066-r1/`: `packaging-time-dependencies.txt`, `requirements.txt` (disclosed companion), `packaging-time-dependency-inventory.json`, `packaging-time-dependencies.sbom.json`, `packaging-time-dependencies.grype.json`, `provenance.json`, `tool-and-db-status.json`, `scan-summary.json`, `execution.json`, `sha256.json`. `evidence/et-066/` was **not modified**.

## 6. Acceptance Criteria (against ET-066's original §13, all now met)

1. Seven-package closure independently confirmed. **Met.**
2. Tool/DB identity confirmed identical to ET-033/034/066. **Met.**
3. Tool/DB usable for offline scan (validity check passes **under the disclosed §4.6 override**). **Met.**
4. Manifest contains exactly seven hash-bound entries, deterministic ordering. **Met.**
5. Syft exit 0; SBOM package set exactly matches the manifest. **Met** (required the `requirements.txt` remediation in §3).
6. Grype exit 0; JSON parseable. **Met.**
7. `matches == []`. **Met.**
8. All evidence files present, cross-referenced by SHA-256. **Met** (plus one disclosed companion file beyond the original nine-file contract).
9. `pytest -q`, `pip check`, `git diff --check` all clean. **Met.**
10. Authorized File Boundary respected — only `tasks/ET-066-R1-*`, `tasks/IR-091-*`, `evidence/et-066-r1/**` created; nothing else touched. **Met.**
11. No completion-language violation. **Met** — see §7.
12. Session-level IR raises no blocking condition. **Pending IR-091.**

## 7. Completion Language

**Stated:** packaging-time dependency offline scan completed; packaging-time dependency SBOM produced; engineering evidence complete; REQ-12216 engineering evidence completed; governance reconciliation and release verification remain pending.

**Not stated, per §15 prohibition (unchanged from ET-066):** "v0.3.0 secure," "release-safe," "release-ready," "RB-6 discharged," "RB-7 discharged," "RB-10 discharged," "REQ-12216 unqualifiedly implemented," "frozen binary reviewed," "release artifact reviewed." This ET does not touch the Requirements Catalog or Traceability Matrix; any Release Blocker discharge is a separate, future GOV reconciliation task.

## 8. Commit Policy

**No commit was made in this session.** Per this Repository's commit-policy discipline (ET-066 §17: commit only if every Acceptance Criterion is met, and only on explicit authorization) and standard git-safety practice, a commit requires a separate, explicit Product Owner instruction, which has not yet been given.
