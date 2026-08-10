# ET-074 — Formal Checksum Generation for the ET-073 Fresh v0.3.0 Release Candidate (Work Order)

| Field | Value |
|---|---|
| Status | Authorized |
| Work type | Engineering / Checksum Generation and Artifact Integrity (narrower scope than ET-070's precedent — see §10 below) |
| Scope | Fresh, independent SHA-256 recomputation of the ET-073 frozen artifacts (canonical ZIP and onedir EXE), formal Checksum Manifest generation, binding evidence tying the formal checksum to ET-073's exact artifact/commit/toolchain identity. No build, no publication, no Release Notes draft, no RB/REQ/Catalog/Matrix change. |
| Repository baseline | HEAD `93a3d0b0b37d8d6ac7dd7786d918ad5a57814726` |
| Review package | IR-120 (session-level; organization-independent review pending, future session) |
| Precedent basis | `evidence/et-070/*` (checksum-generation evidence-contract shape and ET-068 §4 governing Strategy), `tasks/ET-070-checksum-generation-and-publication-preparation-work-order.md`/`-execution-record.md` (structural precedent, independently re-read in full this session), ET-073 (Work Order, Execution Record — source artifact and provisional hashes), IR-118 (session-level review of ET-073), IR-119 (organization-independent review of ET-073, Approved with Observation) |

## 1. Purpose

Independently re-verify the exact frozen artifacts ET-073 built and IR-119 organization-independently approved (Approved with Observation), freshly recompute their SHA-256 digests from raw bytes (never re-reading ET-073's, IR-118's, or IR-119's recorded values as authoritative, and never accepting the Mission prompt's own inline hash claims — none were in fact supplied), compare the fresh result against ET-073's provisional hashes for an explicit MATCH/MISMATCH determination, and generate the formal `WAR-Pro-v0.3.0-SHA256SUMS.txt` Checksum Manifest with binding evidence. This ET does **not** perform a new PyInstaller build, does not rebuild or re-zip the artifact, does not draft or touch Release Notes text, does not push, tag, or publish anything, and does not itself discharge REQ-12214, RB-4, RB-9, RB-10, RB-11, or RB-12.

## 2. Repository Reconstruction Gate (re-verified this session, not assumed)

`git rev-parse HEAD` → `93a3d0b0b37d8d6ac7dd7786d918ad5a57814726`. `git log -1 --pretty=%s` → `docs(ir-119): organization-independently review et-073 v0.3.0 release-candidate fresh rebuild`. `git log -1 --pretty=%P` → `cece814362962580568dfbd7b3c57bf666624467`. `git rev-parse origin/main` → `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`. `git rev-list --left-right --count origin/main...HEAD` → `0` behind / `77` ahead. `git status --short` → only `?? wheelhouse/` (pre-existing, unrelated). `git diff --stat` / `git diff --cached --stat` both empty. `git diff --check` clean, exit 0. `git tag -l` → `v0.1.0`, `v0.2.0` (no `v0.3.0`); `git ls-remote --tags origin` confirms the same two tags remotely, nothing further. Document ID scan: highest `tasks/ET-*` → `ET-073`; highest `tasks/IR-*` → `IR-119`; no `tasks/ET-074*`, `tasks/IR-120*`, or `evidence/et-074` path existed prior to this Work Order. Next unused, non-colliding identifiers, confirmed by direct listing before creation: **ET-074**, **IR-120**. The Mission prompt's own "ET-074 / IR-120" candidate numbering was treated only as an unverified locator until this independent re-derivation confirmed it exactly.

## 3. Authorization Basis

IR-119 §26 ("Final Decision"): "ET-073: Approved with Observation — organization-independent" and §21/§24: ET-073 "supersedes ET-069 for future v0.3.0 release-candidate use" and names as still-future, not-yet-authorized-by-ET-073-itself work: "a future Checksum Generation and Publication Preparation ET (not started, not authorized, out of scope)". IR-119 raised no unresolved Defect against ET-073 (§14–§15, §21 — RB-12 correctly recorded Standing, no hidden `.spec` mutation, no scope creep). **Condition for eligibility as this ET's checksum input is satisfied.** This ET narrows ET-070's own precedent scope: per Mission-prompt §17 (Release Notes Boundary) this session deliberately does **not** draft or rebind any Release Notes text — `evidence/et-070/release-notes-draft.md` remains ET-070's own artifact, bound to ET-069's superseded bytes, and is neither read as authoritative for ET-073's bytes nor overwritten. No ADR or RCR is raised: this ET introduces no architecture or requirement-text change, matching ET-070's own no-ADR/no-RCR precedent for the same class of work.

## 4. Primary Sources (re-read in full this session)

`tasks/ET-073-v0.3.0-release-candidate-fresh-rebuild-work-order.md`, `-execution-record.md`, `tasks/IR-118-et-073-v0.3.0-release-candidate-fresh-rebuild-session-level-review.md`, `tasks/IR-119-et-073-v0.3.0-release-candidate-fresh-rebuild-organization-independent-review.md` (all four read in full), `evidence/et-073/handoff-manifest.json`, `evidence/et-073/build-provenance.json`, `evidence/et-073/environment-manifest.json`, `evidence/et-073/artifact-inventory.txt`, `evidence/et-073/zip-inventory.txt`, `tasks/ET-070-checksum-generation-and-publication-preparation-work-order.md`, `-execution-record.md`, `tasks/IR-098-*.md`, `tasks/IR-099-*.md`, `evidence/et-070/checksum-provenance.json`, `evidence/et-070/sha256.json`, `evidence/et-070/WAR-Pro-v0.3.0-SHA256SUMS.txt` (historical precedent only — bound to ET-069's superseded bytes, not this ET's input), `tasks/RR-002-v0.3.0-release-readiness-review.md` (D12 Item 1, RB table, re-read for REQ-12214/RB-4/RB-10 current status). No conclusion of ET-073, IR-118, or IR-119 is taken on faith; every cited fact independently re-confirmed by direct read this session.

## 5. Frozen Artifact Preflight — performed this session, fail-closed

Following `evidence/et-073/handoff-manifest.json`'s own six-step `next_et_verification_procedure`, independently executed in full this session, **before** this Work Order was finalized:

| # | Step | Result |
|---|---|---|
| 1 | Locate staging path | `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-release-staging\v0.3.0-et073\` — found directly |
| 2 | Confirm ZIP and onedir EXE present | `WAR-Pro-v0.3.0-windows-x64.zip` (11,847,372 bytes), `dist\WAR Pro\WAR Pro.exe` (2,300,273 bytes) — both present, sizes match `handoff-manifest.json` exactly |
| 3 | Recompute SHA-256 fresh from raw bytes, by two independent tool implementations, plus a third independent ZIP-internal extraction check | ZIP (`sha256sum`, GNU coreutils): `76624b2c18fd4bbe50044528715178c449c50e7fd3d4c8c735edcd3f84249d0a`; ZIP (PowerShell `Get-FileHash -Algorithm SHA256`, .NET implementation): `76624B2C18FD4BBE50044528715178C449C50E7FD3D4C8C735EDCD3F84249D0A` — case-insensitive match. Onedir EXE (`sha256sum`): `d2b82df810c574cddbd35ff371bbabda955286e69e37c5014b5984cd6243e77f`; onedir EXE (`Get-FileHash`): `D2B82DF810C574CDDBD35FF371BBABDA955286E69E37C5014B5984CD6243E77F` — match. ZIP-internal EXE (Python 3.10 stdlib `zipfile.ZipFile.read('WAR Pro/WAR Pro.exe')` + `hashlib.sha256`, `testzip()` → `None` immediately prior, `entry_count` 949, first entry `WAR Pro/WAR Pro.exe`): `d2b82df810c574cddbd35ff371bbabda955286e69e37c5014b5984cd6243e77f` — byte-identical to the onedir copy. |
| 4 | Compare against `handoff-manifest.json` / ET-073 / IR-118 / IR-119 recorded provisional values | **MATCH — all three fresh values, exactly**, against `provisional_zip_sha256` (`76624b2c...249d0a`) and `provisional_exe_sha256` (`d2b82df8...e77f`) recorded in `evidence/et-073/handoff-manifest.json`. `evidence/et-073/handoff-manifest.json` (repo copy) vs. `<staging>\v0.3.0-et073\handoff-manifest.json` (staging copy): `diff` exit `0`, byte-identical. |
| 5 | Confirm source-commit/toolchain binding | `desktop_app.spec` fresh SHA-256 `b72d97b8b03502d2d23671f81f0d68be1078e982ca512222a55535dd3c2fd7dc` — matches recorded value exactly; `source_commit_sha` `151d482e6fe5e98f969840b589401f2d76cf2a28` — confirmed a resolvable git commit object (`git cat-file -t` → `commit`) and confirmed the direct parent of ET-073's own build commit `cece814362962580568dfbd7b3c57bf666624467` (`git log --oneline -3 cece814...` shows `cece814` → `151d482` → `bb2d805`, exact chain). |
| 6 | Fail closed on mismatch | Not triggered — no mismatch found at any step. |

**Verdict: artifact identity independently confirmed intact, by three independently implemented hash computations in agreement. No Stop Condition triggered. This ET may proceed.**

## 6. Formal Checksum Scope

Per ET-068 §4.4 (Decision 2, governing, unchanged by ET-073/IR-119) and IR-119's own confirmation that ET-073 supersedes ET-069 as the artifact this checksum work should now bind to: SHA-256 is generated for exactly **two** files, both from the single ET-073 frozen artifact re-verified in §5:

1. `WAR-Pro-v0.3.0-windows-x64.zip` (the canonical downloadable artifact).
2. `WAR Pro.exe`, the internal onedir entry point, taken byte-identical from inside that ZIP (independently confirmed in §5, step 3).

No additional file is added to the Checksum Manifest's scope.

## 7. Checksum Manifest Format (fixed by ET-068 §4.6/§4.13, unchanged, not re-decided here)

- **Filename**: `WAR-Pro-v0.3.0-SHA256SUMS.txt` — identical filename to ET-070's historical manifest only because the evidence-directory identity (`evidence/et-074/` vs. `evidence/et-070/`) and staging identity (`v0.3.0-et073\` vs. `v0.3.0\`) differ; ET-070's own file at `evidence/et-070/WAR-Pro-v0.3.0-SHA256SUMS.txt` is not read as authoritative for this artifact and is not overwritten.
- **Content**: exactly two lines, `sha256sum`-compatible, 64-character lowercase hex digest, two ASCII spaces, bare filename (no path).
- **Encoding**: UTF-8, no BOM. **Line endings**: LF only, including a trailing newline on the final line.
- **No embedded metadata** in the manifest text itself — all binding metadata recorded separately (§9 below).
- **Two copies produced**: one written to `<staging>\v0.3.0-et073\WAR-Pro-v0.3.0-SHA256SUMS.txt` (external, uncommitted, alongside the artifact it describes), and one committed to `evidence/et-074/WAR-Pro-v0.3.0-SHA256SUMS.txt` — both independently `diff`-verified byte-identical before this ET is considered complete.

## 8. Independent Re-Derivation Rule

The formal SHA-256 values entered into the Checksum Manifest are the exact values freshly recomputed in §5, step 3 of **this** Work Order — not copied, renamed, or re-typed from ET-073's Execution Record, IR-118's, or IR-119's own text, and not copied from the Mission prompt (which supplied no inline hash values). The Execution Record restates this comparison explicitly (provisional vs. formal, all values shown, MATCH declared).

## 9. Binding Evidence (`evidence/et-074/`)

`checksum-provenance.json`, extending the `evidence/et-070/checksum-provenance.json` contract shape, records: exact canonical artifact filename and size, exact EXE filename and size, all formal SHA-256 values (including the ZIP-internal cross-check), ET-073's source/build commit and ET-073's own commit, the ET-073 handoff-manifest reference, the IR-119 qualification reference, the actual staging path re-verified this session, the hash-computation methods/commands used, the §5 provisional-vs-formal comparison result (MATCH), an explicit `no_artifact_mutation`/`no_rebuild`/`no_publication` field set, and a `session_date`. A companion `sha256.json` (mirroring `evidence/et-070/sha256.json`'s shape) records the SHA-256 of every other evidence file this ET produces.

## 10. Explicit Scope Narrowing vs. ET-070 Precedent

Unlike ET-070 (which additionally drafted `release-notes-draft.md` under its own then-current Mission scope), this ET's own governing Mission explicitly instructs (§17, Release Notes Boundary): "Prefer: checksum evidence only. Do not broaden into publication preparation prose unless necessary." No mechanical rebind of ET-070's existing draft is required (it remains correctly bound to ET-069's superseded artifact, itself unmodified — §12 below), and no new Release Notes draft is authored by this ET. This is a deliberate, sourced scope reduction, not an omission.

## 11. Evidence Directory and Authorized File Boundary

Only these files may be created:

- `tasks/ET-074-formal-checksum-generation-work-order.md` (this file)
- `tasks/ET-074-formal-checksum-generation-execution-record.md`
- `tasks/IR-120-et-074-formal-checksum-generation-session-level-review.md`
- `evidence/et-074/checksum-provenance.json`
- `evidence/et-074/provisional-vs-formal-comparison.txt`
- `evidence/et-074/WAR-Pro-v0.3.0-SHA256SUMS.txt`
- `evidence/et-074/fresh-validation-evidence.txt`
- `evidence/et-074/sha256.json`
- (external, not committed) `<staging>\v0.3.0-et073\WAR-Pro-v0.3.0-SHA256SUMS.txt`

No other repository path may be created or modified. In particular: `desktop_app/**`, `war_pro/**`, `tests/**`, `schemas/**`, `config/**`, `adr/**`, every pre-existing `tasks/*.md` file (including `evidence/et-070/**` and `evidence/et-073/**`), `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md`, `pyproject.toml`, `desktop_app.spec`, `wheelhouse/**`, `.venv/**`, and the staged `dist/`/ZIP bytes themselves (read-only for this ET) are all out of bounds.

## 12. Acceptance Criteria

1. Repository Reconstruction Gate re-verified before this Work Order was authored and again immediately before commit, with no drift (§2).
2. Document IDs (ET-074, IR-120) correctly re-derived from the actual repository listing (§2).
3. Frozen Artifact Preflight (§5) performed fresh, with an explicit MATCH/MISMATCH determination — Stop Condition triggers on MISMATCH.
4. Formal Checksum Manifest generated in the exact scope (§6) and format (§7), with two byte-identical copies.
5. Independent Re-Derivation Rule (§8) followed.
6. Binding Evidence (§9) recorded.
7. Authorized File Boundary (§11) respected exactly — no other repository path touched, no artifact mutated, no rebuild performed, `evidence/et-070/**` and `evidence/et-073/**` untouched.
8. No claim made that REQ-12214 is implemented/published, or that RB-4, RB-9, RB-10, or RB-12 is discharged (§13 below).
9. Fresh validation clean: `pytest -q`, `pip check`, `git diff --check`, changed-file/prohibited-file check, no binary tracked, no tag, no push.
10. Session-level Review (IR-120) produced, explicitly disclosing it is not organization-independent.
11. Exactly one local commit made, containing only the Authorized File Boundary's repository-internal paths (§11), if and only if items 1–10 are all met.

## 13. Release-Readiness Boundary (unchanged by this ET)

Per `tasks/RR-002-v0.3.0-release-readiness-review.md` §D12 Item 1 and its RB table: RB-4 (Standing — checksum-engineering evidence alone does not satisfy REQ-12214's own "published" text), RB-9 (Standing — full ADR-0012 D12 Release Gate), RB-10 (Standing — sole remaining constituent REQ-12214), RB-11 (Standing — no push/tag/Release authorization), RB-12 (Standing — per IR-119 §21, independently re-confirmed this session, unaffected by any file this ET touches) are **not** discharged, narrowed, or reinterpreted by this ET. This ET produces fresh, artifact-current engineering checksum evidence (superseding ET-070's evidence as the *current* engineering basis, since ET-070's own evidence was bound to ET-069's now-superseded bytes); whether/how that supersession is formally reconciled into REQ-12214's Catalog text or the Traceability Matrix is explicitly **out of scope** for this engineering ET and is left to a future, separate governance-layer (GOV) act, matching ET-070→GOV-021's own precedent shape.

## 14. Stop Conditions

- Repository root, branch, or HEAD does not match §2 at any re-check.
- The staging path is missing, or the ZIP/EXE files are missing or altered.
- Freshly recomputed SHA-256 (ZIP, onedir EXE, or ZIP-internal EXE) does not match the provisional value ET-073 recorded and IR-119 independently confirmed — a chain-of-custody failure, not correctable by generating a new value and continuing.
- `desktop_app.spec` hash or `source_commit_sha` no longer matches the recorded binding.
- Any need to rebuild, re-zip, rename, or overwrite the frozen artifact.
- Any staged file, unexpected tracked modification, or untracked file beyond the pre-existing `wheelhouse/` and this ET's own authorized outputs.
- `pytest -q`, `pip check`, or `git diff --check` fails or shows an unexplained deviation from the pre-existing baseline.
- The changed-file set exceeds the Authorized File Boundary (§11) at any point.
- Any attempt, by this ET or its own review, to declare REQ-12214 implemented/published, or RB-4/RB-9/RB-10/RB-12 discharged, outside a future, separate governance-layer (GOV) act.
- Any attempt to push, tag, create a GitHub Release, or publish the Checksum Manifest anywhere.
- Any need arises to modify `evidence/et-070/**` or `evidence/et-073/**`.

## 15. Commit Boundary

If and only if all Acceptance Criteria (§12) are met, exactly one local commit is made, containing only the repository-internal files listed in §11. No `git push`, no `git tag`, no GitHub Release action, no `--amend`, no rebase, no history rewrite under any outcome.

## 16. Explicit Non-Goals

This ET does **not**: run PyInstaller or perform any new build; rebuild, recreate, recompress, rename, move, or overwrite the ZIP or EXE; launch, smoke-test, or fault-inject the EXE; declare REQ-12214 implemented or published; declare RB-4, RB-9, RB-10, or RB-12 discharged; declare v0.3.0 release-ready or released; create a git tag; create a GitHub Release; push to any remote; author or rebind any Release Notes draft; upload or otherwise publish the Checksum Manifest anywhere; amend, rebase, or rewrite history; modify the Requirements Catalog, Traceability Matrix, any ADR, RCR, or any existing ET/IR/GOV document (including `evidence/et-070/**` and `evidence/et-073/**`); introduce a second digest algorithm; commit any binary artifact to the repository; or begin any organization-independent review (explicitly future, separate-session work).
