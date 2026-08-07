# ET-071 — SBOM Reconciliation Record

Target release context: **v0.3.0** (in progress; **not release-ready**, per `tasks/RR-002-v0.3.0-release-readiness-review.md`, independently confirmed by `tasks/IR-107-...md`).

This record reconciles the two pre-existing SBOMs that together cover v0.3.0's Python dependency surface, without physically merging them, closing the specific evidentiary gap GOV-020 named for RB-7. It does not discharge, narrow, or reinterpret RB-7.

## 1. Why this document exists

`tasks/GOV-020-et-066-r1-and-et-067-governance-reconciliation-and-requirements-closure-execution-record.md` §7 found that "a packaging-time-only SBOM does not satisfy RB-7" and that "no session has ever performed the work of reconciling the two SBOMs into one current, cross-verified, unified v0.3.0-release SBOM statement." `tasks/IR-093-...md` independently confirmed that finding as "reasonable, correctly conservative." `tasks/RR-002-...md` and `tasks/IR-107-...md` (the most recent documents in this repository, dated 2026-08-07) both re-confirm RB-7 remains **Standing** on that exact basis. This ET produces the reconciliation evidence that gap named — and only that.

## 2. Runtime-closure SBOM (identity, independently re-verified)

| Field | Value |
|---|---|
| Path | `evidence/et-034/requirements-et026.sbom.json` |
| SHA-256 (freshly recomputed this session) | `f8bedcc9c0d1e3a3c203ed91403953023d931099fdb8f936599113339e2de8bb` |
| SHA-256 (recorded in `evidence/et-034/sha256.json`) | matches, case-insensitive |
| Tool | syft 1.44.0, schema 16.1.3 |
| Source manifest | `requirements-et026.txt` |
| Source manifest SHA-256 (freshly recomputed) | `490afa2ae939901d0b96b7df8d7d1a320df15e6f435f8c83f6f253bfaef079f4` — matches recorded value |
| Governing scope | ADR-0008 (Accepted 2026-07-22, `ae69bfe`), RCR-001 (`4fb204d`) |
| Produced by | ET-034 (offline dependency security scan closure) |
| Repaired by | ET-038 (machine-readable evidence repair; re-evaluated release readiness) |
| Review lineage | IR-029 (ET-034), IR-033 (ET-038) |
| Component count (independently parsed from `artifacts[]`, not assumed) | **8** |
| `pyproject.toml` currency | Matches exactly — no drift (§5 below) |

**Components**: `attrs 26.1.0`, `jsonschema 4.26.0`, `jsonschema-specifications 2025.9.1`, `referencing 0.37.0`, `rfc3339-validator 0.1.4`, `rpds-py 2026.6.3`, `six 1.17.0`, `typing-extensions 4.16.0`.

## 3. Packaging-time SBOM (identity, independently re-verified)

| Field | Value |
|---|---|
| Path | `evidence/et-066-r1/packaging-time-dependencies.sbom.json` |
| SHA-256 (freshly recomputed this session) | `699bfaae27515609c43670440c624c6ff3686798ceaacd839a86d1360e87abb6` |
| SHA-256 (recorded in `evidence/et-066-r1/sha256.json`) | matches |
| Tool | syft 1.44.0, schema 16.1.3 (identical tool/schema to the runtime SBOM) |
| Source manifest | `evidence/et-066-r1/packaging-time-dependencies.txt` |
| Source manifest SHA-256 (freshly recomputed) | `e50b25fa8f7826e9087d062a24ea7d4dcec374c9a09adbdd6ce83bfdfbb4b272` — matches recorded value |
| Syft input note | A byte-identical companion file `requirements.txt` (same hash) was fed to Syft for filename-recognition reasons disclosed in ET-066-R1's own Execution Record; `packaging-time-dependencies.txt` remains the canonical manifest of record. |
| Governing scope | ADR-0012 D5 (Accepted), RCR-007 line 44 (REQ-12216) |
| Produced by | ET-066-R1, under ET-067 §4.6 Reuse Authorization |
| Predecessor attempt | ET-066 — Stop Condition Triggered on stale Grype vulnerability DB; **no SBOM produced**; left untouched at `evidence/et-066/` |
| Review lineage | IR-091 (session-level), IR-092 (organization-independent) |
| Component count (independently parsed from `artifacts[]`, not assumed) | **7** |
| `pyproject.toml` currency | Not applicable — this is a PyInstaller build-toolchain closure (ADR-0012 D5), separate by design from `pyproject.toml`'s runtime `dependencies` list |

**Components**: `altgraph 0.17.5`, `packaging 26.2`, `pefile 2024.8.26`, `pyinstaller 6.21.0`, `pyinstaller-hooks-contrib 2026.6`, `pywin32-ctypes 0.2.3`, `setuptools 83.0.0`.

## 4. No physical merge

Both files above remain exactly as produced by their respective ETs — unmodified, unmoved, independently re-hashed before and after this ET's writes (§8 below). This record and `sbom-composite-index.json` reference both files by path and hash; neither file's content is copied or rewritten here. This preserves the distinct chain of custody GOV-020 itself required be preserved: different scope, different governing ADR/RCR, different source manifest, different review lineage.

## 5. Source-manifest currency

`pyproject.toml`'s `dependencies` list (8 entries, exact pins) was independently diffed against `requirements-et026.txt` this session: **identical set** — `jsonschema==4.26.0`, `attrs==26.1.0`, `jsonschema-specifications==2025.9.1`, `referencing==0.37.0`, `rpds-py==2026.6.3`, `typing-extensions==4.16.0`, `rfc3339-validator==0.1.4`, `six==1.17.0`. No drift found; the runtime SBOM remains a faithful, reusable representation of the current declared runtime closure. The packaging-time manifest (`evidence/et-066-r1/packaging-time-dependencies.txt`) has no `pyproject.toml` counterpart by design (it is a build-toolchain closure, not a project dependency) and was independently confirmed unchanged in the repository since 2026-08-05.

## 6. Overlap / conflict analysis (computed programmatically, not assumed)

| | Count |
|---|---|
| Runtime components | 8 |
| Packaging-time components | 7 |
| Total components across both closures | 15 |
| Intersection (same normalized name in both) | **0** |
| Version conflicts on any shared name | **0** |

Runtime-only: `attrs`, `jsonschema`, `jsonschema-specifications`, `referencing`, `rfc3339-validator`, `rpds-py`, `six`, `typing-extensions`.

Packaging-only: `altgraph`, `packaging`, `pefile`, `pyinstaller`, `pyinstaller-hooks-contrib`, `pywin32-ctypes`, `setuptools`.

**Finding**: zero overlap. The two closures are disjoint by construction — the runtime closure serves the application's own schema-validation logic, the packaging-time closure serves the PyInstaller build toolchain that freezes the application into a binary. No deduplication was necessary or performed. No unexplained conflict was found, so no Stop Condition was triggered on this basis.

## 7. Coverage statement

**Covered:**
- The 8-package runtime dependency closure represented by `evidence/et-034/requirements-et026.sbom.json` (ADR-0008/RCR-001).
- The 7-package packaging-time dependency closure represented by `evidence/et-066-r1/packaging-time-dependencies.sbom.json` (ADR-0012/RCR-007).

**Not claimed:**
- A compiled-EXE byte-level SBOM.
- A PyInstaller bootloader binary inventory.
- A bundled native-component exhaustive inventory beyond the two Syft-cataloged Python-package closures above.
- A vulnerability scan of the frozen v0.3.0 binary's bytes.
- A single unified physical-SBOM provenance chain — the two source files remain independently chained to their own governing ADR/RCR and review lineage, referenced here, not fused.

## 8. Security evidence boundary

This ET does not rerun Grype. `evidence/et-034/requirements-et026.grype.json` (0 matches) and `evidence/et-066-r1/packaging-time-dependencies.grype.json` (0 matches, under a disclosed, bounded DB-staleness override per ET-066-R1) are referenced by path only, as pre-existing evidence. RB-6's qualified discharge (GOV-020 Decision 2) is unchanged and is not re-litigated here. This reconciliation does not prove the compiled binary's bytes were scanned. **This ET does not reopen or expand RB-6.**

## 9. `pyproject.toml` version boundary

`pyproject.toml` `version = "0.2.0"`, independently re-confirmed this session — unchanged. Dependency-closure identity is bound to the manifest files and their SHA-256 hashes, not to the `pyproject.toml` version string; no primary document in this repository currently mandates the two track together (`tasks/IR-107-...md` §13). `pyproject.toml` is not modified by this ET.

## 10. Frozen artifact immutability

The frozen v0.3.0 artifact (ZIP/EXE) and its external staging location were not read, hashed, or otherwise touched by this ET at any point — that artifact is explicitly out of scope for this evidence (§7 above).

## 11. Explicit limitations

- This record is evidence for a future GOV cycle's own reconciliation decision on RB-7 — it does not itself discharge, narrow, or reinterpret RB-7.
- Both source SBOMs use syft-json native format (schema 16.1.3, syft 1.44.0), not CycloneDX or SPDX; no format conversion was performed or is claimed.
- Neither SBOM captures transitive build-environment tooling beyond what Syft's python-package-cataloger identified from the pinned manifest file it was given.
- The frozen v0.3.0 artifact itself is out of scope (§10).

## 12. Requirement / Blocker preservation

| Item | Status after this ET |
|---|---|
| RB-7 | **Standing — unchanged.** This record is reconciliation evidence only. |
| REQ-12216 | Unchanged |
| RB-6 | Unchanged (qualified discharge per GOV-020 Decision 2) |
| RB-9 | Unchanged |
| Release readiness | Unchanged — RR-002's **Not Ready** Gate Decision is unaffected |

The evidence produced here may make RB-7 eligible for a future GOV cycle's own reconciliation decision. That decision is explicitly not made by this ET, and this ET does not claim RB-7 is discharged, whole-release security is proven, the binary was scanned, or v0.3.0 is release-ready.
