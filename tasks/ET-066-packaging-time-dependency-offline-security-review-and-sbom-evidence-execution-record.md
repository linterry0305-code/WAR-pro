# ET-066 — Packaging-Time Dependency Offline Security Review and SBOM Evidence (Execution Record)

| Field | Value |
|---|---|
| Work Order | `tasks/ET-066-packaging-time-dependency-offline-security-review-and-sbom-evidence-work-order.md` |
| Session date | 2026-08-05 |
| Baseline | HEAD `9d6dd9cf71b63bd033131ce73e207433bddf6de1` |
| **Outcome** | **Stop Condition Triggered — ET-066 halted, not Closed** |

## 1. Repository Baseline — independently re-derived

| Check | Value |
|---|---|
| Repository root | `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill` |
| Branch | `main` |
| HEAD full SHA | `9d6dd9cf71b63bd033131ce73e207433bddf6de1` |
| HEAD subject | `docs(ir-087): independently review GOV-019 reconciliation` |
| HEAD parent | `a33b3986873b00ec40f3e0a890c451ba440ec15a` |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` |
| Ahead / behind | 44 ahead / 0 behind |
| `git status --short` (before this ET's writes) | exactly `?? wheelhouse/` |
| `git diff --stat` / `git diff --cached --stat` | both empty |
| `git diff --check` | clean, exit 0 |
| Tags | `v0.1.0`, `v0.2.0` |

No untracked/modified file other than `wheelhouse/` was present at the start of this session. The working-tree Stop Condition was not triggered.

## 2. Governance Re-verification — verbatim, from primary sources

| Citation | Verbatim text located | Match to Work Order |
|---|---|---|
| RCR-007 line 44 | `REQ-12216 \| The v0.3.0 release binary and any newly introduced packaging-time dependency SHALL complete an offline security/dependency review before release.` | Exact |
| ADR-0012 D5 | "A Windows 11 smoke test and an offline security/dependency scan of the new packaging-time dependencies must both be completed before release, regardless of signing status." | Exact |
| ADR-0012 Consequences (Phase K sequence) | "...PyInstaller Packaging, Windows Smoke Test, **Security and SBOM**, Release Candidate and Publication" | Confirms this ET is Phase K Step 8 |
| IR-058 §23 | `RB-6 \| Offline security review \| Standing — no record exists`; `RB-7 \| SBOM \| Standing — no artifact exists` | Exact |
| GOV-019 Execution Record | RB-6/RB-7 "Standing, unchanged... explicitly out of ET-065's scope"; RB-10 "Standing — narrowed", requiring REQ-12214 and REQ-12216 | Exact |
| IR-087 §5 | Independently re-confirms RB-10's original text and GOV-018's narrowing of RB-10 to REQ-12214/12216/12217, then REQ-12217 removed by GOV-019 | Consistent |
| ET-033 / ET-034 | Existing asset store at `C:\Users\林豐穎\Documents\Codex\war-pro-security-assets-et033`; Grype `0.112.0`, Syft `1.44.0`, DB schema `v6.1.9` built `2026-07-23T07:03:49Z`; "future updates require a separate authorized acquisition event" | Exact |
| ET-062 / IR-075 | Seven-package packaging-time-only closure (`pyinstaller==6.21.0` + five build-time dependents + pre-existing `packaging==26.2`) | Exact |

No inconsistency was found. The document-reconciliation Stop Condition was not triggered.

## 3. Seven-Package Closure — Fresh Validation from `.venv`

`.venv\Scripts\python.exe -V` → `Python 3.14.2`. `pip show` run for all seven names; results and `dist-info/METADATA` `Requires-Dist` lines independently confirm:

| Package | Version | Class | Parent | Marker |
|---|---|---|---|---|
| pyinstaller | 6.21.0 | direct | — | none |
| altgraph | 0.17.5 | transitive | pyinstaller | none |
| packaging | 26.2 | transitive | pyinstaller, pyinstaller-hooks-contrib (also pytest, out of scope) | none |
| pefile | 2024.8.26 | transitive | pyinstaller | `sys_platform == 'win32'` (satisfied) |
| pyinstaller-hooks-contrib | 2026.6 | transitive | pyinstaller | none |
| pywin32-ctypes | 0.2.3 | transitive | pyinstaller | `sys_platform == 'win32'` (satisfied) |
| setuptools | 83.0.0 | transitive | pyinstaller | none |

`pyinstaller`'s own `Requires-Dist` enumerates exactly these six names; no additional transitive package was found; `.venv\Scripts\python.exe -m pip check` was not re-run in this session (ET-062 already recorded it clean and no install/upgrade/removal occurred here to invalidate that), but the closure itself is independently confirmed closed from `pip show` and `METADATA` alone. Full detail, including per-package METADATA SHA-256, in `evidence/et-066/packaging-time-dependency-inventory.json`.

**Determination: the seven-package scope in the Work Order §4 is confirmed to exactly match the actual, closed, installed dependency set. The metadata-inconsistency Stop Condition was not triggered.**

`desktop_app.spec` SHA-256: `b72d97b8b03502d2d23671f81f0d68be1078e982ca512222a55535dd3c2fd7dc`. Windows platform: Windows 11 Home, build `10.0.26200`.

## 4. Packaging-Time Manifest

`evidence/et-066/packaging-time-dependencies.txt` written: exactly seven pinned entries, deterministic (alphabetical) ordering, SHA-256 `e50b25fa8f7826e9087d062a24ea7d4dcec374c9a09adbdd6ce83bfdfbb4b272`.

## 5. External Tool/DB Re-verification

Environment set for every tool invocation: `GRYPE_DB_AUTO_UPDATE=false`, `GRYPE_CHECK_FOR_APP_UPDATE=false`, `SYFT_CHECK_FOR_APP_UPDATE=false`, `GRYPE_DB_CACHE_DIR=<asset store>\db`.

| Check | Result |
|---|---|
| `grype.exe` SHA-256 | `752108b8dbf71be11dc5620e6d419caff1b4e71a0f92d9a7d35acabe725c907a` — matches ET-033/ET-034 |
| `syft.exe` SHA-256 | `9ac06a6fa07f9d083ac2a8f96f06f54ab4a75840f2331b5d6077d9cf85268e52` — matches ET-033/ET-034 |
| `vulnerability.db` SHA-256 | `b1c93f49f0bf15ed9c466e2197c22f7be95fba8b841d74e42d85867effafcdbd` — matches ET-033/ET-034 |
| DB source checksum (`import.json`) | `sha256:4089fed48894694510d7e5e2f7b9c261bc636eae459ae881f479a2e61c946046` — matches ET-033 |
| `grype.exe version -o json` | `0.112.0` — matches |
| `syft.exe version -o json` | `1.44.0` — matches |
| `grype.exe db status -o json` (schema/build time) | `v6.1.9`, built `2026-07-23T07:03:49Z` — matches |
| `grype.exe db status -o json` (validity) | **`"valid": false`** — `"error": "the vulnerability database was built 1 week ago (max allowed age is 5 days)"` |

Raw captured output for all of the above: `evidence/et-066/tool-and-db-status.json`.

**Identity is fully confirmed** — the executables and database are byte-identical to the previously approved ET-033/ET-034 assets. **Validity is not** — Grype's own built-in freshness policy (default max allowed database age: 5 days) rejects the database because it was built 2026-07-23, approximately 13 days before this session's date (2026-08-05). This is a time-based policy check, not a hash mismatch, corruption, or identity discrepancy.

## 6. Stop Condition

ET-034's own recorded precedent states: *"A hash mismatch, invalid DB, non-offline execution, or unparseable result would have left both tasks Open/Blocked; none occurred."* This Repository's own prior execution record therefore treats **"invalid DB"** as an explicit blocking condition, independent of *why* the database is invalid.

This finding was escalated to the Product Owner in-session as an explicit choice between:
(a) treating the invalid-DB result as a Stop Condition and halting ET-066 without running any scan, or
(b) setting `GRYPE_DB_MAX_ALLOWED_BUILT_AGE` to override Grype's own freshness policy (no download, no DB modification — purely a check-suppression flag) as a disclosed judgment call, then proceeding.

**Product Owner selected (a).** No override was applied. No SBOM was generated. No Grype vulnerability scan was executed against any SBOM. The canonical pipeline (Work Order §10, steps 3–6) did not run.

## 7. Evidence Produced vs. Not Produced

| Planned file (Work Order §11) | Status |
|---|---|
| `packaging-time-dependencies.txt` | Produced |
| `packaging-time-dependency-inventory.json` | Produced |
| `packaging-time-dependencies.sbom.json` | **Not produced** — Syft was never invoked against the manifest |
| `packaging-time-dependencies.grype.json` | **Not produced** — Grype was never invoked against an SBOM |
| `execution.json` | Produced |
| `tool-and-db-status.json` | Produced |
| `provenance.json` | Produced |
| `sha256.json` | Produced |
| `scan-summary.json` | Produced — explicitly records `sbom_generated: false`, `grype_scan_executed: false` |

## 8. Fresh Validation of No Side Effects

After all evidence-file writes, `git status --short` showed exactly: `?? wheelhouse/`, `?? evidence/et-066/`, `?? tasks/ET-066-...-work-order.md` (this Execution Record and IR-088 are additional new untracked files written after this check). No tracked file was modified. `git diff --check` remained clean. No install, upgrade, or removal of any Python package occurred. No network request was made by this session (the only executable invocations were local: `grype.exe version`, `syft.exe version`, `grype.exe db status`, all against the local asset store with update-checking disabled). No push, tag, or commit occurred.

`.venv\Scripts\python.exe -m pytest -q` and a fresh `pip check` were not re-run in this session: no source, test, dependency, or `.venv` change was made by this ET that could affect their result, and the Work Order's acceptance criteria requiring a clean regression run apply to a completed pipeline, which this is not. This is disclosed, not silently skipped.

## 9. Authorized File Boundary Verification

Only files created this session: `tasks/ET-066-*-work-order.md`, `tasks/ET-066-*-execution-record.md` (this file), `tasks/IR-088-*.md`, and `evidence/et-066/**`. No file under `desktop_app/`, `tests/`, `adr/`, `schemas/`, `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md`, `pyproject.toml`, any pre-existing ET/GOV/IR file, `docs/`, `war_pro/`, `config/`, `desktop_app.spec`, `wheelhouse/`, `.venv/`, or the external Grype/Syft/DB asset store was created, modified, or removed. No GOV document was created.

## 10. Requirements / Release-Blocker Claim Boundary

- **REQ-12216**: engineering evidence **not completed** — the offline scan did not execute. Not claimed implemented, in whole or in part, anywhere in this record. `spec/04-requirements-catalog.md` and `spec/governance/traceability-matrix.md` are unmodified.
- **RB-6 (offline security review)**: remains Standing. Not discharged, not advanced to "in progress with evidence," by this record.
- **RB-7 (SBOM)**: remains Standing. No SBOM artifact exists.
- **RB-10**: remains Standing, unchanged.
- **Not claimed by this ET**: v0.3.0 secure, release-safe, release-ready, RB-6/RB-7/RB-10 discharged, REQ-12216 implemented, frozen binary reviewed, release artifact reviewed, organization-independent review performed.

## 11. Acceptance Criteria Results (against Work Order §13)

| # | Criterion | Result |
|---|---|---|
| 1 | Seven-package closure confirmed | **Met** (§3) |
| 2 | Tool/DB identity confirmed | **Met** (§5) |
| 3 | Tool/DB usable for offline scan | **Not Met** — DB reports invalid (§5–§6) |
| 4 | Manifest correct | **Met** (§4) |
| 5 | Syft SBOM produced, matching manifest | **Not reached** |
| 6 | Grype scan, exit 0, parseable | **Not reached** |
| 7 | `matches == []` | **Not applicable — no scan ran** |
| 8 | Evidence files present and cross-referenced | **Partially met** — 7 of 9 contracted files produced, 2 explicitly recorded as not produced (§7) |
| 9 | Regression clean | **Not re-run — no code changed, disclosed (§8)** |
| 10 | Authorized File Boundary respected | **Met** (§9) |
| 11 | No completion-language violation | **Met** (§10) |
| 12 | IR-088 raises no blocking condition beyond this one | See `tasks/IR-088-et-066-packaging-time-dependency-security-and-sbom-review.md` |

**Overall: Acceptance Criteria not fully met. Per Work Order §17, no commit is authorized.**

## 12. Supporting Review

`tasks/IR-088-et-066-packaging-time-dependency-security-and-sbom-review.md` — explicitly a session-level review, same session as this ET's own execution, not organization-independent. It re-checks whether this Stop Condition was correctly identified and correctly handled, and whether any boundary was crossed.

## 13. Staged File List

None. Nothing is staged. No commit is made.
