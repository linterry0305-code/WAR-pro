# ET-071 — SBOM Reconciliation Evidence (Execution Record)

| Field | Value |
|---|---|
| Work Order | `tasks/ET-071-sbom-reconciliation-evidence-work-order.md` |
| Baseline | HEAD `33368b918aefc905ad20b06f21c3f592a8cce542` |
| Status | Complete — session-level review only (IR-108); organization-independent review pending |

## 1. Repository Reconstruction Gate (re-verified, not assumed)

`git rev-parse HEAD` → `33368b918aefc905ad20b06f21c3f592a8cce542`. `git log -1 --pretty=%s` → `docs(ir-107): organization-independently review rr-002 v0.3.0 release readiness review`. `git log -1 --pretty=%P` → `2f118f5f3a019d791fe26a28cead026bc84e6bf8`. `git rev-parse origin/main` → `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`; `git rev-list --left-right --count origin/main...HEAD` → `0` behind / `65` ahead. `git status --short` → only `?? wheelhouse/` before this ET's own writes began. `git diff --stat`/`git diff --cached --stat` both empty. `git diff --check` clean. `git tag -l` → `v0.1.0`, `v0.2.0`; `git ls-remote --tags origin` confirms the same two only, no `v0.3.0`. None of these facts were carried over from the Mission prompt's own "ET-071"/"RB-7" locators, from any prior session, or from the Explore-agent research pass performed earlier in this session — all re-derived directly from git objects, the working tree, and the actual SBOM/manifest files this session.

## 2. Document ID Derivation

`ls tasks/ | grep -oE "^ET-[0-9]+" | sort -u | tail -1` → `ET-070`. `ls tasks/ | grep -oE "^IR-[0-9]+" | sort -u | tail -1` → `IR-107`. `ls tasks/ | grep -oE "^GOV-[0-9]+" | sort -u | tail -1` → `GOV-023`. `test -d evidence/et-071` → did not exist prior to this ET. Next unused, non-colliding identifiers, confirmed by direct listing before creation: **ET-071**, **IR-108**. The Mission prompt's own "ET-071" locator matched this independent derivation exactly, but was treated as an unverified locator, not a fact, until this re-derivation confirmed it — consistent with ET-070's own precedent (ET-070 ER §2).

## 3. Governing Authority Reconstruction

Re-read in full this session: `tasks/IR-058-...md` §23 (RB-7 origin row: "RB-7 | SBOM | Standing — no artifact exists"), `tasks/GOV-020-...execution-record.md` §7/§9/§14 (RB-7 explicitly kept Standing, exact named gap), `tasks/IR-093-...md` §7/§13/§15/§17 (independent confirmation), `tasks/RR-002-v0.3.0-release-readiness-review.md` ("D12 Item 2" and final Gate Decision sections; RB-7 row), `tasks/IR-107-...md` §12/§20/§24 (dated 2026-08-07, today — independent re-confirmation RB-7 remains Standing). Findings: (1) RB-7 has never been discharged through any GOV cycle from GOV-009 through GOV-021/IR-107; (2) the specific, named, still-open gap is that the runtime-closure SBOM (ET-034/ET-038) and the packaging-time SBOM (ET-066-R1) have never been reconciled into one cross-verified statement by any governance cycle; (3) this ET's authorized scope — producing that reconciliation as evidence, without physically merging the two SBOMs and without discharging RB-7 — is confirmed, and confirmed as the *only* authorized scope, by GOV-020 §7's own text. No Stop Condition triggered at this gate.

## 4. Requirement / Blocker Baseline (re-confirmed from primary text, not summarized)

- **RB-7** ("SBOM"): Standing prior to this ET, per `tasks/RR-002-...md` line 100/174 and `tasks/IR-107-...md` §12 ("independently confirmed Standing, unchanged since GOV-020"). Not discharged, narrowed, or reinterpreted by this ET — see §12 below.
- **REQ-12216**: Unchanged. Not read, re-derived, or re-interpreted by this ET beyond the citation already fixed by GOV-020/RR-002 (offline security/dependency review obligation for packaging-time dependencies — already satisfied per those documents' own qualified findings, unaffected by this ET).
- **RB-6**: Unchanged (qualified discharge per GOV-020 Decision 2). Not re-litigated by this ET (§10 below).
- **RB-9**: Unchanged. Not addressed by this ET.
- **Release readiness**: Unchanged — `tasks/RR-002-...md`'s **Not Ready** Gate Decision is unaffected; RB-7 remains one of the several independently sufficient standing blockers IR-107 §24 identified.

No ambiguity requiring escalation was found in this baseline — GOV-020's, RR-002's, and IR-107's text is unambiguous that RB-7 remains Standing and that reconciliation evidence (not a re-scan, not a rebuild, not a governance act) is what remains outstanding.

## 5. SBOM Identity Preflight — Fail-Closed Result

Performed exactly as specified in this ET's Work Order §5, before any evidence file was written. **Result: MATCH** for both SBOM file hashes and both source-manifest hashes, against each ET's own recorded `sha256.json`. Component counts independently parsed from each SBOM's `artifacts[]` array (not accepted from any prior summary, including the Explore-agent research pass earlier in this session): runtime **8**, packaging-time **7**. SBOM tool/schema identity independently confirmed identical across both files: `syft` `1.44.0`, schema `16.1.3`. Full detail: Work Order §5 (same session, same findings, not repeated here); `evidence/et-071/fresh-validation-evidence.txt` §1–2. **No Stop Condition triggered.**

## 6. Source-Manifest Currency

`pyproject.toml` `dependencies` (8 entries) independently diffed against `requirements-et026.txt` (8 entries) this session: **identical package/version set**, no drift. `evidence/et-066-r1/packaging-time-dependencies.txt` independently confirmed unchanged in the repository since 2026-08-05 (ET-066-R1); it has no `pyproject.toml` counterpart by design (ADR-0012 D5 packaging-toolchain closure, not a runtime dependency). Full detail: `evidence/et-071/fresh-validation-evidence.txt` §3. **Both SBOMs confirmed safe to reuse as reconciliation inputs; neither required regeneration; neither was regenerated.**

## 7. No Physical Merge — Verified

Both `evidence/et-034/requirements-et026.sbom.json` and `evidence/et-066-r1/packaging-time-dependencies.sbom.json` were independently re-hashed after this ET's own writes completed: **unchanged**, identical to the §5 pre-write values (`evidence/et-071/fresh-validation-evidence.txt` §2). Neither file was opened for writing, moved, or renamed at any point. `evidence/et-071/sbom-composite-index.json` and `evidence/et-071/sbom-reconciliation.md` reference both files by path and hash only.

## 8. Reconciliation Evidence Produced

`evidence/et-071/sbom-reconciliation.md` (human-readable) and `evidence/et-071/sbom-composite-index.json` (machine-readable, independently JSON-parse-validated this session — `python -c "json.load(...)"` succeeded, 14 top-level keys, 15 total component entries) both produced, each containing: both SBOM identities (path, hash, tool, schema), both source-manifest identities (path, hash), governing scope (ADR/RCR) for each, producing/repair/reuse ET references, review lineage (IR numbers), component inventories with explicit scope tags (`runtime` / `packaging-time`), the overlap/conflict analysis (§9 below), the fixed Coverage Statement (Work Order §9, reproduced verbatim in both files), explicit limitations, the Security Evidence Boundary statement, the `pyproject.toml` Version Boundary statement, and the Requirement/Blocker Preservation table.

## 9. Overlap / Conflict Analysis

Computed programmatically this session (`python -c`, name-normalized/lowercased comparison of both SBOMs' `artifacts[]` arrays — not assumed, not copied from any prior claim of "8/7" or "zero overlap"): **intersection = 0**, **version_conflicts = 0**. Runtime-only: 8 names. Packaging-only: 7 names. Total: 15. No unexplained conflict was found, so no Stop Condition was triggered on this basis. Full detail: `evidence/et-071/fresh-validation-evidence.txt` §4; `evidence/et-071/sbom-composite-index.json`'s `overlap_analysis` object.

## 10. Security Evidence Boundary — Verified

Grype was not re-run. `evidence/et-034/requirements-et026.grype.json` (0 matches) and `evidence/et-066-r1/packaging-time-dependencies.grype.json` (0 matches, disclosed bounded DB-staleness override per ET-066-R1) are referenced by path only in both evidence files, with no re-summarization in new severity terms. RB-6's qualified discharge (GOV-020 Decision 2) is restated as unchanged, not re-litigated. Both evidence files explicitly state this reconciliation does not prove the compiled binary's bytes were scanned, and that this ET does not reopen or expand RB-6.

## 11. `pyproject.toml` Version Boundary — Verified

`pyproject.toml` `version = "0.2.0"`, independently re-confirmed this session, unchanged. `pyproject.toml` itself was not opened for writing at any point (confirmed by §14 below — it does not appear in the changed-file set). Both evidence files record the version-tracking observation from `tasks/IR-107-...md` §13 without treating it as a defect of this ET's own scope.

## 12. Requirement / Blocker Non-Overclaim

Restated from §4, explicitly, as this ET's own record: **RB-7 is not declared discharged, narrowed, or reinterpreted by this ET.** Both evidence files' `rb7_status` / "Requirement / Blocker Preservation" sections state RB-7 remains Standing, unchanged. **REQ-12216, RB-6, and RB-9 are not declared changed by this ET.** **v0.3.0 is not declared release-ready.** No phrase equivalent to "complete binary SBOM," "exhaustive binary inventory," or "full executable SBOM" appears in either evidence file — independently re-searched this session (`grep -rin` over both new files for those phrases and for "RB-7 discharged"/"release-ready"/"binary scanned"): no hit as an asserted, accomplished fact.

## 13. Fresh Validation

Full record: `evidence/et-071/fresh-validation-evidence.txt`. Summary:

| Check | Result |
|---|---|
| `pytest -q -p no:cacheprovider` | **557 passed, 7 skipped, 2 warnings** (identical to every prior baseline in this Repository — GOV-020 §12, IR-093 §10, ET-068 ER §6, ET-069 ER §10, IR-096 §10, IR-097 §17, ET-070 ER §13) |
| `pip check` | `No broken requirements found.` |
| `git diff --check` | clean, exit 0 |
| Prohibited-file diff (`evidence/et-034`, `evidence/et-066`, `evidence/et-066-r1`, `requirements-et026.txt`, `pyproject.toml`, `adr`, `tasks/RCR-*`, Catalog, Matrix, `desktop_app`, `war_pro`, `config`, `schemas`, `tests`, `wheelhouse`) | empty |
| Tags | unchanged — `v0.1.0`, `v0.2.0` only |
| Binary tracked | none — all `evidence/et-071/*` files confirmed text/JSON/Markdown |
| Original SBOM mutation | none — both files re-hashed identically before and after this ET's writes (§7) |
| Frozen artifact mutation | none — artifact and staging tree not touched at any point (§14 below) |

**Proportionality note on pytest**: this ET is documentation/evidence-only (no production code, schema, or test touched), but the full `pytest -q` suite was run anyway, matching this Repository's own established precedent for evidence-only ETs (ET-070, itself checksum/evidence-only, ran the identical full-suite check) — consistency with baseline is itself part of the evidence that no drift occurred.

## 14. Boundary Verification

`git status --short` immediately before the commit step shows exactly this ET's new untracked paths (`tasks/ET-071-*`, `evidence/et-071/`), plus the pre-existing `?? wheelhouse/`. No file outside the Authorized File Boundary (Work Order §15) was created, modified, or removed. Neither original SBOM file, neither source manifest, `pyproject.toml`, `desktop_app.spec`, the Requirements Catalog, the Traceability Matrix, any ADR, or any RCR shows as modified. No ZIP, EXE, `dist/`, or `build/` path exists anywhere inside the repository tree, and none was created by this ET.

## 15. Staged File List

All Acceptance Criteria (Work Order §16) are met after IR-108 is produced. Exactly seven files are staged for the single local commit this ET's Work Order §20 authorizes:

- `tasks/ET-071-sbom-reconciliation-evidence-work-order.md`
- `tasks/ET-071-sbom-reconciliation-evidence-execution-record.md`
- `tasks/IR-108-et-071-sbom-reconciliation-evidence-session-level-review.md`
- `evidence/et-071/sbom-reconciliation.md`
- `evidence/et-071/sbom-composite-index.json`
- `evidence/et-071/fresh-validation-evidence.txt`
- `evidence/et-071/sha256.json`

No other path. `wheelhouse/` remains untracked and unstaged, exactly as before this ET began. Neither original SBOM directory (`evidence/et-034/`, `evidence/et-066/`, `evidence/et-066-r1/`) is part of this commit.

## 16. Supporting Review

`tasks/IR-108-et-071-sbom-reconciliation-evidence-session-level-review.md` — session-level only, explicitly not organization-independent. A future organization-independent review of ET-071 is recommended before this reconciliation evidence is cited by any future GOV cycle as input to an RB-7 disposition decision.
