# ET-070 — Checksum Generation and Publication Preparation (Work Order)

| Field | Value |
|---|---|
| Status | Authorized |
| Work type | Engineering / Checksum Generation and Publication Preparation |
| Scope | Fresh SHA-256 recomputation of the ET-069 frozen artifacts, formal Checksum Manifest generation, binding evidence, draft-only Release Notes verification text. No build, no publication. |
| Repository baseline | HEAD `dcb5f0581c011274045fe374e686b047dcce99de` |
| Review package | IR-098 (session-level; organization-independent review pending, future session) |
| Precedent basis | ET-068 §4 (Release Artifact and Checksum Publication Strategy — governing), ET-068 §4.21(b) (this ET's exact authorization text), IR-095 (organization-independent review of ET-068), ET-069 (Work Order, Execution Record — source artifact and provisional hashes), IR-096 (session-level review of ET-069), IR-097 (organization-independent review of ET-069, Findings F-3/F-6), `evidence/et-066/provenance.json`/`sha256.json` (evidence-contract shape) |

## 1. Purpose

Execute the second of the two future ETs ET-068 §4.21 decomposed the future release-artifact work into: **(b) Checksum Generation and Publication Preparation**. Independently re-verify the exact frozen artifacts ET-069 built and IR-097 organization-independently approved, freshly recompute their SHA-256 digests from raw bytes (never re-reading ET-069's or IR-097's recorded values as authoritative), compare the fresh result against the provisional hashes for an explicit MATCH/MISMATCH determination, generate the formal `WAR-Pro-v0.3.0-SHA256SUMS.txt` Checksum Manifest, record binding evidence tying the formal checksum to the exact artifact/commit/toolchain identity, and draft (not publish) the Release Notes checksum/verification-procedure text. This ET does **not** perform a new PyInstaller build, does not rebuild or re-zip the artifact, does not push, tag, or publish anything, and does not itself discharge REQ-12214, RB-4, RB-9, RB-10, or RB-11.

## 2. Repository Reconstruction Gate (re-verified this session, not assumed)

`git rev-parse HEAD` → `dcb5f0581c011274045fe374e686b047dcce99de`. `git log -1 --pretty=%s` → `docs(ir-097): independently review ET-069 release candidate artifact build`. `git log -1 --pretty=%P` → `c11668dbf76a9709c7119d428d1f9e65a5daa301`. `git rev-parse origin/main` → `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`. `git rev-list --left-right --count origin/main...HEAD` → `0` behind / `55` ahead. `git status --short` → only `?? wheelhouse/`. `git diff --stat` / `git diff --cached --stat` both empty. `git diff --check` clean, exit 0. `git tag -l` → `v0.1.0`, `v0.2.0` (no `v0.3.0`). Document ID scan: `ls tasks/ | grep -oE "^ET-[0-9]+" | sort -u | tail -1` → `ET-069`; `ls tasks/ | grep -oE "^IR-[0-9]+" | sort -u | tail -1` → `IR-097`; `ls tasks/ | grep -oE "^GOV-[0-9]+" | sort -u | tail -1` → `GOV-020`. Next unused, non-colliding identifiers, confirmed by direct listing before creation (no `tasks/ET-070*`, `tasks/IR-098*`, or `evidence/et-070` path existed prior to this Work Order): **ET-070**, **IR-098**. None of these facts is carried over from the prompt that named "ET-070" as a locator, from any prior session, transcript, or completion summary — all independently re-derived from git objects and the working tree this session, before this document was authored.

## 3. Authorization Basis (re-derived, not accepted from the Mission prompt)

ET-068 §4.21(b), verbatim: "**Checksum Generation and Publication Preparation ET**: authorized only after (a) is Closed and reviewed. Computes SHA-256 over the exact frozen artifacts from (a) — never re-runs PyInstaller itself — writes the Checksum Manifest (§4.6, §4.13), retains the evidence of §4.15, and drafts (but does not publish) the Release Notes checksum/verification-procedure text (§4.14, §4.16). This is the ET whose Closure and independent review together satisfy §4.18 item 1 (REQ-12214 engineering completion) — discharge of RB-4 remains a separate, later governance act (§4.18 item 2)." ET-069 is Closed and organization-independently reviewed: IR-097 §21 states explicitly, "ET-069 and its staged artifact are approved as a valid input to the future Checksum Generation and Publication Preparation ET (ET-068 §4.21b)," while also requiring "that future ET must still independently perform its own six-step verification... rather than skip it on the strength of this review." **Condition (a) is satisfied. This ET is authorized.** This ET does not need a separate ADR or RCR: it introduces no architecture or requirement-text change (§16 below), matching ET-068's own §4.21 disclosed reasoning and ET-069's own precedent (no ADR/RCR raised for the Build ET either).

## 4. Primary Sources (re-read in full this session)

`tasks/ET-068-release-artifact-and-checksum-publication-strategy-work-order.md`, `-execution-record.md`, `tasks/IR-094-*.md`, `tasks/IR-095-*.md` (both read in full), `tasks/ET-069-release-candidate-artifact-build-work-order.md`, `-execution-record.md`, `tasks/IR-096-*.md`, `tasks/IR-097-*.md` (all four read in full), `adr/ADR-0012-windows-desktop-mvp-architecture.md` (D4/D5/D12 read verbatim from source), `tasks/RCR-007-windows-desktop-mvp-authorization.md` (REQ-12214 row read verbatim from source), `spec/04-requirements-catalog.md` (REQ-12214 Normative Requirements row and the full Constraints/Revision-History narrative through GOV-020, v1.22.0), `spec/governance/traceability-matrix.md` (GOV-008 section, RB-4/RB-9/RB-10/RB-11 current status, read in full), `spec/governance/release-readiness-checklist.md` Sections G and H (read verbatim from source), `evidence/et-069/handoff-manifest.json`, `evidence/et-069/build-provenance.json`, `evidence/et-069/environment-manifest.json`, `evidence/et-069/zip-inventory.txt`, `evidence/et-066/provenance.json`, `evidence/et-066/sha256.json`. No conclusion of ET-068, ET-069, IR-095, IR-096, or IR-097 is taken on faith; every cited fact was independently re-confirmed by direct read this session (see §5 below for the artifact/hash re-derivation specifically).

## 5. Frozen Artifact Preflight — performed this session, fail-closed (Work Order §5 / Execution Record cross-reference)

Following `evidence/et-069/handoff-manifest.json`'s own six-step `next_et_verification_procedure`, independently executed in full this session, **before** this Work Order was finalized:

| # | Step | Result |
|---|---|---|
| 1 | Locate staging path | `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-release-staging\v0.3.0\` — found directly |
| 2 | Confirm canonical ZIP and staging files exist | `WAR-Pro-v0.3.0-windows-x64.zip` (11,847,110 bytes), `dist\WAR Pro\WAR Pro.exe` (2,299,778 bytes), `dist\WAR Pro\_internal\config\` (all four required YAMLs), `handoff-manifest.json` — all present |
| 3 | Recompute SHA-256 fresh from raw bytes | ZIP: `6d0c6626913dec621c9316cfea3c626bdd8f4b7d1d6c7ef794ed11b346ab71ba`; onedir EXE: `50a9648847d42c630808fddb5fb4e48dbaf74c11add0cc6ca95a3042f182d313`; ZIP-internal EXE (via `zipfile.read`, `testzip()` → `None`, 949 entries, first entry `WAR Pro/WAR Pro.exe`): `50a9648847d42c630808fddb5fb4e48dbaf74c11add0cc6ca95a3042f182d313` |
| 4 | Compare against manifest / ET-069 / IR-097 recorded values | **MATCH — all three, exactly.** `evidence/et-069/handoff-manifest.json` (repo copy) vs. `<staging>\v0.3.0\handoff-manifest.json` (staging copy): `diff` exit 0, byte-identical |
| 5 | Confirm source-commit/toolchain binding | `desktop_app.spec` fresh SHA-256 `b72d97b8b03502d2d23671f81f0d68be1078e982ca512222a55535dd3c2fd7dc` — matches recorded value exactly; Python `3.14.2` — matches; PyInstaller `6.21.0` — matches; build HEAD `3f5513ee172ea64b590c741c43d845508a9717f6` — confirmed resolvable git object (`git cat-file -t` → `commit`) |
| 6 | Fail closed on mismatch | Not triggered — no mismatch found at any step |

**Verdict: artifact identity independently confirmed intact. No Stop Condition triggered. This ET may proceed.**

## 6. Formal Checksum Scope (derived from ET-068 §4.4, not self-expanded)

Per ET-068 §4.4 (Decision 2, governing): SHA-256 is published for exactly **two** files, both from the single frozen artifact re-verified in §5:

1. `WAR-Pro-v0.3.0-windows-x64.zip` (the canonical downloadable artifact, ET-068 §4.2).
2. `WAR Pro.exe`, the internal onedir entry point, taken byte-identical from inside that ZIP (independently confirmed in §5, step 3).

No additional file (no `handoff-manifest.json`, no provenance JSON, no evidence file) is added to the Checksum Manifest's scope — this Strategy's dual-coverage decision names exactly these two artifacts, and this ET does not self-expand it.

## 7. Checksum Manifest Format (fixed by ET-068 §4.6/§4.13, not re-decided here)

- **Filename**: `WAR-Pro-v0.3.0-SHA256SUMS.txt`, per ET-068 §4.13.
- **Content**: exactly two lines, `sha256sum`-compatible, 64-character lowercase hex digest, two ASCII spaces, bare filename (no path):
  ```
  <digest>  WAR-Pro-v0.3.0-windows-x64.zip
  <digest>  WAR Pro.exe
  ```
- **Encoding**: UTF-8, no BOM. **Line endings**: LF only, including a trailing newline on the final line.
- **No embedded metadata**: no absolute staging path, no source commit, no Python/PyInstaller version, no PyInstaller invocation detail, no governance commentary. All such binding metadata is recorded separately (§9 below), keeping the manifest a clean, direct input to a future GitHub Release asset or Release Notes section.
- **Two copies produced**: one written to `<staging>\v0.3.0\WAR-Pro-v0.3.0-SHA256SUMS.txt` (external, uncommitted, publication-ready, alongside the artifacts it describes — mirroring the `handoff-manifest.json` dual-copy pattern ET-069 established), and one committed to `evidence/et-070/WAR-Pro-v0.3.0-SHA256SUMS.txt` (plain text, safe to commit, per ET-068 §4.15) — both must be independently `diff`-verified byte-identical before this ET is considered complete.

## 8. Independent Re-Derivation Rule

The formal SHA-256 values entered into the Checksum Manifest are the exact values freshly recomputed in §5, step 3 of **this** Work Order — not copied, renamed, or re-typed from ET-069's Execution Record or IR-097's own text. §5 already performed this fresh recomputation and recorded an explicit MATCH against the provisional hash. The Execution Record must restate this comparison explicitly (provisional vs. formal, both values shown, MATCH declared) rather than silently asserting the manifest is correct.

## 9. Binding Evidence (`evidence/et-070/`)

A `checksum-provenance.json`, extending the `evidence/et-066/provenance.json` / `evidence/et-069/build-provenance.json` contract shape, must record at minimum: exact canonical artifact filename and size, exact EXE filename and size, both formal SHA-256 values, the ET-069 source/build commit (`3f5513ee172ea64b590c741c43d845508a9717f6`) and ET-069's own commit (`c11668dbf76a9709c7119d428d1f9e65a5daa301`), the ET-069 handoff manifest reference, the IR-097 qualification reference, the actual staging path re-verified this session, a checksum-generation timestamp, the hash-computation method/command used, the §5 provisional-vs-formal comparison result (MATCH), an explicit `no_artifact_mutation` / `no_rebuild` / `no_publication` field set, and a `session_date`. A companion `sha256.json` (mirroring `evidence/et-066/sha256.json`'s shape) must record the SHA-256 of every evidence file this ET produces, for the evidence set's own integrity.

## 10. Draft Release Notes / Verification Text (`evidence/et-070/release-notes-draft.md`)

Per ET-068 §4.14/§4.16: a **draft-only**, clearly labeled (`DRAFT — UNPUBLISHED — not yet part of a GitHub Release`) Release Notes checksum/verification section, containing: the artifact filename(s), the two published SHA-256 values, both verification methods (§4.14 — `sha256sum -c`, and manual `Get-FileHash`/`certutil`), a reference to the existing unsigned-binary/SmartScreen disclosure document (`docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md`, REQ-12217, ET-065) rather than re-authoring it, and no auto-update claim (ADR-0012 D12). This draft must not be uploaded, posted, or otherwise published by this ET.

## 11. Evidence Directory and Authorized File Boundary

Only these files may be created (all under `tasks/` or `evidence/et-070/`), plus the two external staging-side files named in §7:

- `tasks/ET-070-checksum-generation-and-publication-preparation-work-order.md` (this file)
- `tasks/ET-070-checksum-generation-and-publication-preparation-execution-record.md`
- `tasks/IR-098-et-070-checksum-generation-and-publication-preparation-review.md`
- `evidence/et-070/checksum-provenance.json`
- `evidence/et-070/provisional-vs-formal-comparison.txt`
- `evidence/et-070/WAR-Pro-v0.3.0-SHA256SUMS.txt`
- `evidence/et-070/release-notes-draft.md`
- `evidence/et-070/fresh-validation-evidence.txt`
- `evidence/et-070/sha256.json`
- (external, not committed) `<staging>\v0.3.0\WAR-Pro-v0.3.0-SHA256SUMS.txt`

No other repository path may be created or modified. In particular: `desktop_app/**`, `war_pro/**`, `tests/**`, `schemas/**`, `config/**`, `adr/**`, every pre-existing `tasks/*.md` file, `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md`, `pyproject.toml`, `desktop_app.spec`, `release-readiness-checklist.md`, `wheelhouse/**`, `.venv/**`, and the staged `dist/`/ZIP bytes themselves (read-only for this ET) are all out of bounds. No new PyInstaller build, no re-zip, no rename or overwrite of the frozen artifact.

## 12. Acceptance Criteria

1. Repository Reconstruction Gate re-verified before this Work Order was authored and again immediately before commit, with no drift (§2).
2. Document IDs (ET-070, IR-098) correctly re-derived from the actual repository listing, not assumed from the Mission prompt's "ET-070" locator (§2).
3. Frozen Artifact Preflight (§5) performed fresh, with an explicit MATCH/MISMATCH determination against ET-069's/IR-097's recorded values — Stop Condition triggers on MISMATCH.
4. Formal Checksum Manifest generated in the exact scope (§6) and format (§7) fixed by ET-068 §4.4/§4.6/§4.13, with two byte-identical copies (staging + evidence).
5. Independent Re-Derivation Rule (§8) followed — no value copied from a prior document without this session's own fresh recomputation.
6. Binding Evidence (§9) recorded, tying the formal checksum to exact artifact/commit/toolchain identity.
7. Draft Release Notes text (§10) produced, explicitly labeled draft/unpublished, not uploaded or published.
8. Authorized File Boundary (§11) respected exactly — no other repository path touched, no artifact mutated, no rebuild performed.
9. No claim made that REQ-12214 is implemented, or that RB-4, RB-9, RB-10, or RB-11 is discharged, or that v0.3.0 is release-ready (§16 below) — only that the engineering work this ET performs, once Closed and independently reviewed, is what §4.18 item 1 requires for REQ-12214 engineering completion.
10. Fresh validation clean: `pytest -q`, `pip check`, `git diff --check`, changed-file/prohibited-file check, no binary tracked, no tag, no push.
11. Session-level Review (IR-098) produced, explicitly disclosing it is not organization-independent.
12. Exactly one local commit made, containing only the Authorized File Boundary's repository-internal paths (§11), if and only if items 1–11 are all met. No push, tag, or GitHub Release action under any outcome.

## 13. Stop Conditions

- Repository root, branch, or HEAD does not match §2 at any re-check (before authoring, before commit).
- The staging path is missing, or the ZIP/EXE/config files are missing or altered.
- Freshly recomputed SHA-256 (ZIP, onedir EXE, or ZIP-internal EXE) does not match the value ET-069 recorded and IR-097 independently confirmed — treated as a chain-of-custody failure, **not** "corrected" by generating a new value and continuing.
- `desktop_app.spec` hash, Python version, or PyInstaller version no longer matches the recorded toolchain binding.
- Any need to rebuild, re-zip, rename, or overwrite the frozen artifact to complete this ET.
- Any staged file, unexpected tracked modification, or untracked file beyond the pre-existing `wheelhouse/` and this ET's own authorized outputs.
- `pytest -q`, `pip check`, or `git diff --check` fails or shows an unexplained deviation from the pre-existing baseline (557 passed, 7 skipped, 2 warnings; clean; clean).
- The changed-file set exceeds the Authorized File Boundary (§11) at any point.
- Any attempt, by this ET or its own review, to declare REQ-12214 implemented, or RB-4/RB-9/RB-10/RB-11 discharged, outside a future, separate governance-layer (GOV) act.
- Any attempt to push, tag, or create a GitHub Release, or to upload/publish the Checksum Manifest or Release Notes draft anywhere.
- Any need arises for a new governance judgment (Catalog/Matrix/ADR/RCR change) not already resolved by ET-068's governing Strategy.

Any one of these halts execution before the commit step (§15); only findings up to and including the triggering check are preserved in the Execution Record; no claim of completion, correctness, or release-readiness may follow a halt.

## 14. Release-Readiness Boundary (Decision 6, ET-068 §4.18 — governing, unchanged by this ET)

Five distinct, non-implying gates: (1) REQ-12214 engineering completion — achieved once this ET is Closed and independently reviewed with a correct, evidenced, published-in-form (not yet Publication) checksum; (2) RB-4 discharge — a separate, later, governance-layer (GOV) act, not performed by this ET; (3) RB-10 discharge — requires REQ-12214 *and* REQ-12216 both fully resolved (REQ-12216 is currently "implemented (engineering-complete), release-unverified," GOV-020; REQ-12214 completing engineering does not by itself discharge RB-10); (4) RB-9 discharge — the ADR-0012 D12 Release Gate, requiring its own checklist to be authored and satisfied, strictly larger than RB-4/RB-10 alone; (5) v0.3.0 publication authorization — requires Release Readiness Checklist Section H in full, including RB-11 (push/tag/Release authorization boundary) and every other applicable Release Blocker, not merely RB-4/RB-9/RB-10. **This ET advances only item (1), and only once Closed and independently reviewed — it does not itself complete item (1), discharge RB-4/RB-9/RB-10/RB-11, or authorize publication.**

## 15. Commit Boundary

If and only if all Acceptance Criteria (§12) are met, including a clean Fresh Validation re-run and an explicit MATCH at the Frozen Artifact Preflight (§5) and Independent Re-Derivation (§8) steps, exactly one local commit is made, containing only the repository-internal files listed in §11. No `git push`, no `git tag`, no GitHub Release action, no `--amend`, no rebase, no history rewrite under any outcome. If any criterion is not met, the Execution Record and IR-098 are still produced (documenting the failure/halt), but no commit is made.

## 16. Explicit Non-Goals

This ET does **not**: run PyInstaller or perform any new build; rebuild, recreate, recompress, rename, move, or overwrite the ZIP or EXE; declare REQ-12214 implemented; declare RB-4, RB-9, RB-10, or RB-11 discharged; declare v0.3.0 release-ready or released; create a git tag; create a GitHub Release; push to any remote; upload or otherwise publish the Checksum Manifest or the draft Release Notes text anywhere; amend, rebase, or rewrite history; modify the Requirements Catalog, Traceability Matrix, any ADR, RCR, or any existing ET/IR/GOV document; introduce a second digest algorithm, an installer, or a code-signing claim; commit any binary artifact (ZIP, EXE, `dist/`, `build/`) to the repository; or begin any organization-independent review (that is explicitly future, separate-session work).

## 17. Work Order Integrity Self-Check

Cross-checked this Work Order's own scope against ET-068 §4.21(b)'s exact authorization text (§3 above) and against IR-095 Findings F-3/F-4 and IR-097 Findings F-3/F-6 (the specific gaps and risks this ET must not silently inherit): every element of §4.21(b) — "computes SHA-256 over the exact frozen artifacts," "never re-runs PyInstaller," "writes the Checksum Manifest," "retains the evidence," "drafts (but does not publish) the Release Notes... text" — is covered by exactly one section above (§5/§8, §16, §6–§7, §9, §10, respectively), with none omitted and none expanded beyond that text. No scope ambiguity found requiring a Stop before execution.
