# ET-071 — SBOM Reconciliation Evidence (Work Order)

| Field | Value |
|---|---|
| Status | Authorized |
| Work type | Engineering / Evidence Reconciliation |
| Scope | Build scope-preserving reconciliation evidence (composite index + human-readable record) linking the pre-existing runtime-closure SBOM (ET-034/ET-038) and packaging-time SBOM (ET-066-R1) into one auditable statement. No physical merge, no re-scan, no rebuild, no RB-7 discharge. |
| Repository baseline | HEAD `33368b918aefc905ad20b06f21c3f592a8cce542` |
| Review package | IR-108 (session-level; organization-independent review pending, future session) |
| Precedent basis | GOV-020 §7 (Decision 3 — RB-7 Standing, the exact gap this ET addresses), IR-093 §7/§15 (independent confirmation of that gap), RR-002 §"D12 Item 2"/final Gate Decision, IR-107 §12/§20/§24 (independent confirmation RB-7 remains Standing as of today), ET-034/ET-038 (runtime-closure SBOM production/repair), ET-066/ET-066-R1 (packaging-time SBOM attempt/production), ET-067 §4.6 (Reuse Authorization precedent for disclosed judgment calls), ET-070 Work Order/Execution Record/IR-098 (this Repository's most recent evidence-only-ET document shape, followed here) |

## 1. Purpose

Reconstruct, from primary sources only, the exact reason RB-7 ("SBOM") remains Standing after GOV-020/IR-093/RR-002/IR-107, and produce the minimum sufficient reconciliation evidence GOV-020 itself named as missing: a scope-preserving statement that identifies, hashes, inventories, and compares the two pre-existing SBOMs (`evidence/et-034/requirements-et026.sbom.json`, 8-package runtime closure; `evidence/et-066-r1/packaging-time-dependencies.sbom.json`, 7-package packaging-time closure) without physically merging them and without overclaiming binary-level coverage. This ET does **not** discharge RB-7, does not rerun Syft or Grype, does not rebuild or modify the frozen v0.3.0 artifact, and does not alter the Requirements Catalog, Traceability Matrix, any ADR/RCR, or either source SBOM.

## 2. Repository Reconstruction Gate (re-verified this session, not assumed)

`git rev-parse HEAD` → `33368b918aefc905ad20b06f21c3f592a8cce542`. `git log -1 --pretty=%s` → `docs(ir-107): organization-independently review rr-002 v0.3.0 release readiness review`. `git log -1 --pretty=%P` → `2f118f5f3a019d791fe26a28cead026bc84e6bf8`. `git rev-parse origin/main` → `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`. `git rev-list --left-right --count origin/main...HEAD` → `0` behind / `65` ahead. `git status --short` → only `?? wheelhouse/`. `git diff --stat` / `git diff --cached --stat` both empty. `git diff --check` clean, exit 0. `git tag -l` → `v0.1.0`, `v0.2.0` (no `v0.3.0`, local or remote — `git ls-remote --tags origin` confirms the same two only). Document ID scan: `ls tasks/ | grep -oE "^ET-[0-9]+" | sort -u | tail -1` → `ET-070`; `ls tasks/ | grep -oE "^IR-[0-9]+" | sort -u | tail -1` → `IR-107`; `ls tasks/ | grep -oE "^GOV-[0-9]+" | sort -u | tail -1` → `GOV-023`. `test -d evidence/et-071` → does not exist. Next unused, non-colliding identifiers, confirmed by direct listing before creation: **ET-071**, **IR-108**. None of these facts is carried over from the Mission prompt that named "ET-071"/"RB-7" as locators, from any prior session, transcript, or Agent-tool summary produced earlier in this session — every fact above was independently re-derived from git objects and the working tree this session before this document was authored, and the earlier Explore-agent research pass was treated as a locator to re-verify, not as authority, per §4 below.

## 3. Authorization Basis (re-derived, not accepted from the Mission prompt)

`tasks/GOV-020-et-066-r1-and-et-067-governance-reconciliation-and-requirements-closure-execution-record.md` §7, read in full this session, states — verbatim — "a packaging-time-only SBOM does not satisfy RB-7. RB-7 remains Standing," and identifies the exact missing act: "no session has ever performed the work of reconciling the two SBOMs into one current, cross-verified, unified v0.3.0-release SBOM statement, and this cycle does not manufacture that reconciliation retroactively." `tasks/IR-093-...md` §7/§15 independently confirms this disposition as "reasonable, correctly conservative." `tasks/RR-002-v0.3.0-release-readiness-review.md` line 174 records RB-7 as "Standing — packaging-time-only SBOM insufficient for a whole-v0.3.0-release SBOM statement (GOV-020, disclosed judgment call)," under Section E (Environment), and its final Gate Decision (line 187–189) is **Not Ready**, with RB-7 named as one of several independently sufficient standing blockers. `tasks/IR-107-...md` §12 (dated 2026-08-07, the most recent document in this Repository) independently re-confirms: "RB-7 ('SBOM') is independently confirmed Standing, unchanged since GOV-020: the packaging-time-only SBOM (ET-066-R1) was never combined by any GOV cycle with the pre-existing runtime-closure SBOM (ET-034/ET-038) into one unified, whole-release SBOM statement." **This is a fresh re-read of primary text, not a restatement of the Mission prompt's own framing — the governing documents independently confirm the gap is evidence reconciliation, not a new vulnerability scan or a new architecture decision. This ET is authorized to close that specific, named evidentiary gap, and no other.** No new ADR or RCR is raised: this ET introduces no architecture or requirement-text change, matching ET-069's and ET-070's own precedent of not raising one for evidence/build-tier work.

## 4. Primary Sources (re-read in full this session)

`tasks/IR-058-gov-010-independent-governance-closure-review.md` §23 (RB-7 origin row), `tasks/GOV-020-...execution-record.md` (full §7, §9, §14), `tasks/IR-093-...md` (full §7, §13, §15, §17), `tasks/RR-002-v0.3.0-release-readiness-review.md` (full §"D12 Item 2", final Gate Decision section), `tasks/IR-107-...md` (full §12, §20, §24), `tasks/ET-034-offline-dependency-security-scan-closure-and-evidence-consolidation.md` (Work Order + Execution Record), `tasks/ET-038-repair-et-034-machine-readable-evidence-and-re-evaluate-release-readiness.md`, `tasks/ET-066-packaging-time-dependency-offline-security-review-and-sbom-evidence-work-order.md`/`-execution-record.md`, `tasks/ET-066-R1-...-execution-record.md`, `tasks/ET-067-security-asset-lifecycle-strategy-work-order.md`/`-execution-record.md` (§4.6 Reuse Authorization), `evidence/et-034/requirements-et026.sbom.json`, `evidence/et-034/sha256.json`, `requirements-et026.txt`, `evidence/et-066-r1/packaging-time-dependencies.sbom.json`, `evidence/et-066-r1/sha256.json`, `evidence/et-066-r1/packaging-time-dependencies.txt`, `evidence/et-066/execution.json` (confirming the predecessor Stop Condition), `pyproject.toml`, `adr/ADR-0012-windows-desktop-mvp-architecture.md` (D5 citation, re-confirmed against ET-066's own verbatim quote), `tasks/RCR-007-windows-desktop-mvp-authorization.md` (line 44 citation, re-confirmed). No conclusion of GOV-020, IR-093, RR-002, or IR-107 is taken on faith; every cited fact was independently re-confirmed by direct read and, for the two SBOM files, independent SHA-256 recomputation this session (§5).

## 5. SBOM Identity Preflight — performed this session, fail-closed

| # | Step | Result |
|---|---|---|
| 1 | Locate both SBOM files | `evidence/et-034/requirements-et026.sbom.json`, `evidence/et-066-r1/packaging-time-dependencies.sbom.json` — both found directly |
| 2 | Recompute SHA-256 fresh from raw bytes | Runtime SBOM: `f8bedcc9c0d1e3a3c203ed91403953023d931099fdb8f936599113339e2de8bb`; Packaging SBOM: `699bfaae27515609c43670440c624c6ff3686798ceaacd839a86d1360e87abb6` |
| 3 | Compare against recorded evidence (`sha256.json` in each ET's own evidence directory) | **MATCH — both, exactly** (case-insensitive; recorded values are uppercase, freshly computed values lowercase) |
| 4 | Recompute source-manifest SHA-256 | `requirements-et026.txt`: `490afa2ae939901d0b96b7df8d7d1a320df15e6f435f8c83f6f253bfaef079f4`; `evidence/et-066-r1/packaging-time-dependencies.txt`: `e50b25fa8f7826e9087d062a24ea7d4dcec374c9a09adbdd6ce83bfdfbb4b272` — both **MATCH** the SBOM's own recorded `source` field and each ET's own `sha256.json` |
| 5 | Parse each SBOM's `artifacts` array and independently count/list components | Runtime: 8 (`attrs`, `jsonschema`, `jsonschema-specifications`, `referencing`, `rfc3339-validator`, `rpds-py`, `six`, `typing-extensions`). Packaging: 7 (`altgraph`, `packaging`, `pefile`, `pyinstaller`, `pyinstaller-hooks-contrib`, `pywin32-ctypes`, `setuptools`) — **not** the "8/7" figures accepted from any prior summary; independently parsed from the JSON `artifacts` array this session |
| 6 | Confirm SBOM format/tool identity | Both: `schema.version` `16.1.3`, `descriptor.name` `syft`, `descriptor.version` `1.44.0` — identical tool/schema across both files, confirmed by direct JSON read, not assumed |
| 7 | Fail closed on mismatch | Not triggered — no mismatch found at any step |

**Verdict: both SBOM files' identity, hash, source-manifest binding, and component inventory independently confirmed intact. No Stop Condition triggered. This ET may proceed.**

## 6. Source-Manifest Currency Verification

`pyproject.toml` `dependencies` (8 entries, exact pins) independently diffed against `requirements-et026.txt` (8 entries, exact pins): **identical package/version set** — `jsonschema==4.26.0`, `attrs==26.1.0`, `jsonschema-specifications==2025.9.1`, `referencing==0.37.0`, `rpds-py==2026.6.3`, `typing-extensions==4.16.0`, `rfc3339-validator==0.1.4`, `six==1.17.0`. No drift: the runtime-closure SBOM remains a faithful representation of the current declared runtime dependency closure. `evidence/et-066-r1/packaging-time-dependencies.txt` is a packaging-toolchain closure (PyInstaller and its own build-time dependencies), not a `pyproject.toml` runtime dependency — by design (ADR-0012 D5 governs packaging-time dependencies separately from `pyproject.toml`'s runtime `dependencies` list) — so no `pyproject.toml` comparison applies to it; its currency is instead bound to ET-066-R1's own governing scope (ADR-0012/RCR-007) and its own manifest file, both unchanged in the repository since ET-066-R1 (2026-08-05, three sessions/two calendar days prior to this baseline) through this session (2026-08-07). No version conflict, no added/removed dependency found in either closure. **Both SBOMs remain safe to reuse as reconciliation inputs; neither requires regeneration.**

## 7. No Physical Merge — Composite Index, Not a Merged SBOM

Per fresh review of GOV-020 §7 (runtime and packaging-time are different scopes, different governing ADR/RCR, different source manifests, different audit lineage — ET-034/ET-038/IR-029/IR-032/IR-033 for one, ET-066/ET-066-R1/IR-091/IR-092 for the other) and RR-002's own Section-E framing (RB-7 kept structurally separate from the D12 Item 2 packaging-scan item), no primary source found this session supports a physical merge as a governing requirement. This ET therefore produces a **Composite Index / Reconciliation Record** that references, and does not copy or rewrite, the two original SBOM files, preserving their independent chain of custody exactly as GOV-020 itself required be preserved.

## 8. Reconciliation Evidence Form

Two files, both under `evidence/et-071/`:

- `evidence/et-071/sbom-reconciliation.md` — human-readable reconciliation record: target release context, both SBOM identities, both source-manifest identities, component inventories with scope tags, overlap/conflict analysis, coverage statement, explicit limitations, security-evidence boundary, `pyproject.toml` version handling, RB-7 status restatement.
- `evidence/et-071/sbom-composite-index.json` — machine-readable composite index: structured record of the same facts, each component tagged with its originating scope (`runtime` or `packaging-time`), referencing both SBOM files by path/hash rather than duplicating their content.

## 9. Required Coverage Statement

**Covered**: the 8-package runtime dependency closure represented by `evidence/et-034/requirements-et026.sbom.json` (ADR-0008/RCR-001); the 7-package packaging-time dependency closure represented by `evidence/et-066-r1/packaging-time-dependencies.sbom.json` (ADR-0012/RCR-007). **Not claimed**: a compiled-EXE byte-level SBOM; a PyInstaller bootloader binary inventory; a bundled native-component exhaustive inventory beyond the two Syft-cataloged Python-package closures above; a vulnerability scan of the frozen binary's bytes; a single unified physical-SBOM provenance chain. No phrase equivalent to "complete binary SBOM," "exhaustive binary inventory," or "full executable SBOM" may appear in either evidence file — neither is supported by primary evidence available this session.

## 10. Overlap / Conflict Analysis

Programmatic, name-normalized comparison of the two `artifacts` arrays (§5, step 5) required, with the result recorded explicitly (not assumed zero) in both evidence files: intersection set, runtime-only set, packaging-only set, and any version conflict on a shared name. If an unexplained conflict is found, this ET halts (§13) rather than silently deduplicating.

## 11. Component Classification

The composite index must tag every one of the 15 total component entries with its originating scope (`runtime` or `packaging-time`) and its source SBOM file path — no flattened, unscoped component list.

## 12. Security Evidence Boundary

This ET does not rerun Grype and does not reopen or expand RB-6. `evidence/et-034/requirements-et026.grype.json` and `evidence/et-066-r1/packaging-time-dependencies.grype.json` are referenced by path only, as pre-existing evidence, not regenerated or re-summarized in severity terms. The reconciliation evidence must state explicitly that it does not prove the compiled binary's bytes were scanned, and that RB-6's discharge (GOV-020 Decision 2, qualified) is unchanged and not re-litigated by this ET.

## 13. `pyproject.toml` Version Boundary

`pyproject.toml` `version = "0.2.0"`, independently re-confirmed this session (§6), unchanged since IR-107's own re-read three sessions/two days prior. This ET records the target release context as v0.3.0 (matching every other v0.3.0-cycle ET) while noting the dependency-closure identity is bound to the manifest files and their SHA-256 hashes, not to the `pyproject.toml` version string — matching IR-107 §13's own disclosed observation that no primary document currently mandates the two track together. `pyproject.toml` is not modified.

## 14. Frozen Artifact Immutability

This ET does not read, hash, or otherwise touch the frozen v0.3.0 artifact (ZIP/EXE) or its external staging location — that artifact is outside this ET's evidentiary scope (§9 above: no binary-level SBOM is attempted or claimed). No PyInstaller invocation, no rebuild, no re-zip, no staging mutation is performed at any point in this ET.

## 15. Work Order First — Authorized Writes

Only these files may be created, all under `tasks/` or `evidence/et-071/`:

- `tasks/ET-071-sbom-reconciliation-evidence-work-order.md` (this file)
- `tasks/ET-071-sbom-reconciliation-evidence-execution-record.md`
- `tasks/IR-108-et-071-sbom-reconciliation-evidence-session-level-review.md`
- `evidence/et-071/sbom-reconciliation.md`
- `evidence/et-071/sbom-composite-index.json`
- `evidence/et-071/fresh-validation-evidence.txt`
- `evidence/et-071/sha256.json`

No other repository path may be created or modified. In particular: `evidence/et-034/**`, `evidence/et-066/**`, `evidence/et-066-r1/**` (both original SBOMs and their companion files, read-only), `requirements-et026.txt`, `desktop_app/**`, `war_pro/**`, `tests/**`, `schemas/**`, `config/**`, `adr/**`, every pre-existing `tasks/*.md` file, `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md`, `pyproject.toml`, `desktop_app.spec`, `wheelhouse/**`, `.venv/**`, and the external frozen artifact/staging tree are all out of bounds.

## 16. Acceptance Criteria

1. Repository Reconstruction Gate re-verified before this Work Order was authored and again immediately before commit, with no drift (§2).
2. Document IDs (ET-071, IR-108) correctly re-derived from the actual repository listing, not assumed from the Mission prompt's own locators (§2).
3. SBOM Identity Preflight (§5) performed fresh, with an explicit MATCH determination for both files' hashes and both source-manifest hashes — Stop Condition triggers on any MISMATCH.
4. Source-Manifest Currency (§6) independently re-verified — no undisclosed drift.
5. No physical merge performed (§7) — both original SBOM files remain byte-identical and untouched, independently re-verified by hash before and after this ET's writes.
6. Coverage Statement (§9) present verbatim in both evidence files, with no prohibited overclaim phrase.
7. Overlap/Conflict Analysis (§10) performed programmatically and recorded explicitly, not assumed.
8. Component Classification (§11) preserves scope tagging for all 15 entries.
9. Security Evidence Boundary (§12) respected — no Grype re-run, RB-6 not re-litigated.
10. `pyproject.toml` Version Boundary (§13) respected — file not modified.
11. Frozen Artifact Immutability (§14) respected — artifact not touched.
12. Authorized File Boundary (§15) respected exactly.
13. No claim made that RB-7 is discharged, narrowed, or reinterpreted; no claim that v0.3.0 is release-ready; no claim of a complete/exhaustive binary SBOM (§9, §17 below).
14. Fresh validation clean: `pytest -q`, `pip check`, `git diff --check`, changed-file/prohibited-file check, no binary tracked, no `v0.3.0` tag, no push.
15. Session-level Review (IR-108) produced, explicitly disclosing it is not organization-independent.
16. Exactly one local commit made, containing only the Authorized File Boundary's paths (§15), if and only if items 1–15 are all met. No push, tag, or GitHub Release action under any outcome.

## 17. Stop Conditions

- Repository root, branch, or HEAD does not match §2 at any re-check.
- Either source SBOM file is missing, or its hash/manifest lineage cannot be independently verified (§5).
- Dependency drift discovered between `pyproject.toml` and `requirements-et026.txt` (§6).
- An unexplained component-version conflict is found between the two SBOMs' artifact sets (§10) — not silently deduplicated.
- A physical merge becomes necessary to state the coverage truthfully (§7) — not performed; escalated instead.
- Scope coverage cannot be defined without inventing new doctrine beyond §9's fixed Covered/Not-claimed list.
- Any need arises to rebuild the binary or mutate the frozen artifact to complete this ET.
- Any need arises to modify either original SBOM file, either source manifest, the Requirements Catalog, the Traceability Matrix, any ADR, or any RCR.
- Any staged content, unexpected tracked modification, or untracked file beyond the pre-existing `wheelhouse/` and this ET's own authorized outputs.
- `pytest -q`, `pip check`, or `git diff --check` fails or shows an unexplained deviation from the pre-existing baseline (557 passed, 7 skipped, 2 warnings; clean; clean).
- An unexpected `v0.3.0` tag, GitHub Release, or document-ID collision is found.
- Any attempt, by this ET or its own review, to declare RB-7 discharged, narrowed, or reinterpreted, or v0.3.0 release-ready, outside a future, separate governance-layer (GOV) act.

Any one of these halts execution before the commit step (§20); only findings up to and including the triggering check are preserved in the Execution Record; no claim of completion or RB-7 progress may follow a halt beyond "reconciliation evidence attempted, not completed."

## 18. Requirement / Blocker Boundary

This ET creates reconciliation evidence only. RB-7 remains Standing before and after this ET. The evidence produced may make RB-7 eligible for a future GOV cycle's own reconciliation decision — that decision is not made here. REQ-12216 (unchanged), RB-6 (unchanged, qualified per GOV-020 Decision 2), and RB-9 (unchanged) are not affected by this ET. No release-readiness status changes as a result of this ET; RR-002's **Not Ready** Gate Decision is unaffected.

## 19. Organization-Independent Review Boundary

This session may not create an organization-independent review of ET-071. IR-108 (§16 above) is explicitly session-level only. A future, separate session must independently re-hash both source SBOMs, reconstruct both component lists, re-verify manifest currency, independently re-run the overlap comparison, re-verify the composite index's internal consistency, and audit the limitation wording, before RB-7's Standing status is reconsidered by any GOV cycle.

## 20. Commit Boundary

If and only if all Acceptance Criteria (§16) are met, including a clean Fresh Validation re-run and an explicit MATCH at the SBOM Identity Preflight (§5), exactly one local commit is made, containing only the repository-internal files listed in §15. No `git push`, no `git tag`, no GitHub Release action, no `--amend`, no rebase, no history rewrite under any outcome. If any criterion is not met, the Execution Record and IR-108 are still produced (documenting the failure/halt), but no commit is made.

## 21. Explicit Non-Goals

This ET does **not**: discharge, narrow, or reinterpret RB-7; rerun Syft or Grype; rebuild, recreate, recompress, rename, move, or overwrite either SBOM file, either source manifest, or the frozen v0.3.0 artifact; physically merge the two SBOMs into one file; claim a complete, exhaustive, or binary-level SBOM; declare v0.3.0 release-ready or released; create a git tag; create a GitHub Release; push to any remote; amend, rebase, or rewrite history; modify the Requirements Catalog, Traceability Matrix, any ADR, RCR, or any existing ET/IR/GOV/RR document; modify `pyproject.toml`; commit any binary artifact to the repository; or begin any organization-independent review (that is explicitly future, separate-session work).

## 22. Work Order Integrity Self-Check

Cross-checked this Work Order's own scope against GOV-020 §7's exact stated gap ("no session has ever performed the work of reconciling the two SBOMs into one current, cross-verified, unified v0.3.0-release SBOM statement") and against RR-002/IR-107's repeated confirmation that RB-7 is a broader, structurally separate blocker from the D12 Item 2 packaging-scan item: every element of that gap — hash-verify both SBOMs, verify manifest currency, produce a scope-preserving composite index (not a merge), perform an explicit overlap/conflict analysis, state coverage honestly, preserve component scope tags, bound the security-evidence and frozen-artifact claims — is covered by exactly one section above (§5, §6, §7/§8, §10, §9, §11, §12/§14, respectively), with none omitted and none expanded into a new RB-7-discharge claim. No scope ambiguity found requiring a Stop before execution.
