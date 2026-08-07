# ET-070 — Checksum Generation and Publication Preparation (Execution Record)

| Field | Value |
|---|---|
| Work Order | `tasks/ET-070-checksum-generation-and-publication-preparation-work-order.md` |
| Baseline | HEAD `dcb5f0581c011274045fe374e686b047dcce99de` |
| Status | Complete — session-level review only (IR-098); organization-independent review pending |

## 1. Repository Reconstruction Gate (re-verified, not assumed)

`git rev-parse HEAD` → `dcb5f0581c011274045fe374e686b047dcce99de`. `git log -1 --pretty=%s` → `docs(ir-097): independently review ET-069 release candidate artifact build`. `git log -1 --pretty=%P` → `c11668dbf76a9709c7119d428d1f9e65a5daa301`. `git rev-parse origin/main` → `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`; `git rev-list --left-right --count origin/main...HEAD` → `0` behind / `55` ahead. `git status --short` → only `?? wheelhouse/` before this ET's own writes began. `git diff --stat`/`git diff --cached --stat` both empty. `git diff --check` clean. `git tag -l` → `v0.1.0`, `v0.2.0`. None of these facts were carried over from the Mission prompt's own "ET-070" locator, or from any prior session, transcript, or completion summary — all re-derived directly from git objects and the working tree this session.

## 2. Document ID Derivation

`ls tasks/ | grep -oE "^ET-[0-9]+" | sort -u | tail -1` → `ET-069`. `ls tasks/ | grep -oE "^IR-[0-9]+" | sort -u | tail -1` → `IR-097`. `ls tasks/ | grep -oE "^GOV-[0-9]+" | sort -u | tail -1` → `GOV-020`. Next unused, non-colliding identifiers, confirmed by direct listing before creation: **ET-070**, **IR-098**. The Mission prompt's "ET-070" locator matched this independent derivation exactly, but was treated as an unverified locator, not a fact, until this re-derivation confirmed it.

## 3. Governing Authority Reconstruction

Re-read in full this session: ET-068 (Work Order, Execution Record — §4 the governing Strategy), IR-094, IR-095, ET-069 (Work Order, Execution Record), IR-096, IR-097, ADR-0012, RCR-007, `spec/04-requirements-catalog.md` (REQ-12214 row and full v1.22.0 revision narrative), `spec/governance/traceability-matrix.md` (GOV-008 section, RB-4/RB-9/RB-10/RB-11 current status), `spec/governance/release-readiness-checklist.md` Sections G–H. Findings: (1) the next step is confirmed a single, well-defined Checksum Generation and Publication Preparation ET, per ET-068 §4.21(b) and IR-097 §21's own explicit eligibility statement; (2) this ET is confirmed structurally separate from Publication itself (ET-068 §4.1, §4.16, §4.17 — Publication is explicitly "a distinct, later, explicitly-authorized action"); (3) this ET's authorized actions are confirmed limited to: re-verify the frozen artifact, generate the formal Checksum Manifest, generate binding evidence, draft (not publish) Release Notes text, and prepare a later handoff — matching exactly ET-068 §4.21(b)'s own text; (4) true Publication remains a later, separately authorized action per ET-068 §4.17's No-Push/No-Tag Boundary and the Release Readiness Checklist's Section H. Governance fully supports this ET's scope; no Stop Condition triggered at this gate.

## 4. Requirement / Blocker Baseline (re-confirmed from primary text, not summarized)

- **REQ-12214** (`spec/04-requirements-catalog.md` line 42, RCR-007 line 42, verbatim): "The v0.3.0 release binary/zip SHALL be accompanied by a **published** SHA-256 checksum." This ET generates the checksum and drafts its publication text but does **not** publish it (§10 below). Accordingly, REQ-12214 is **not** declared Implemented by this ET — see §12.
- **RB-4** (SHA-256 checksum of the release binary): Standing prior to this ET, per GOV-020's own text ("Every other Release Blocker (RB-1, RB-5 Discharged by GOV-016; RB-8 Discharged by GOV-019; RB-2, RB-3, RB-4, RB-9, RB-11, RB-12) remains exactly as previously recorded"). Not discharged by this ET — RB-4 discharge is a separate, later governance-layer (GOV) act per ET-068 §4.18 item 2.
- **RB-9** (ADR-0012 D12 binary-asset Release Gate): Standing. Its own exact checklist wording remains to be authored and satisfied — not attempted by this ET.
- **RB-10** (Standing, narrowed by GOV-020 to REQ-12214 only as its sole remaining constituent): Not discharged by this ET. Engineering completion of REQ-12214 (§4.18 item 1, achieved only once this ET is Closed **and independently reviewed**) narrows RB-10 no further than GOV-020 already narrowed it, and does not by itself discharge RB-10.
- **RB-11** (push/tag/Release authorization boundary, Traceability Matrix GOV-008 section, confirmed Standing and explicitly unaffected by every prior RB-1/RB-5/RB-6/RB-8 discharge): Not discharged by this ET. No push, tag, or publication action was performed (§11).

No ambiguity requiring escalation was found in this baseline — GOV-020's text is unambiguous that RB-4/RB-9/RB-10/RB-11 all remain Standing, and ET-068 §4.18 is unambiguous that this ET's own Closure-plus-independent-review is what item 1 requires, not this ET's authoring alone.

## 5. Frozen Artifact Preflight — Fail-Closed Result

Performed exactly as specified in this ET's Work Order §5, before any write. **Result: MATCH across all three independently recomputed values** (canonical ZIP, onedir EXE, ZIP-internal EXE), against both ET-069's recorded provisional hashes and IR-097's own independent confirmation. Toolchain binding (Python `3.14.2`, PyInstaller `6.21.0`, `desktop_app.spec` SHA-256 `b72d97b8b03502d2d23671f81f0d68be1078e982ca512222a55535dd3c2fd7dc`) independently re-verified unchanged. `handoff-manifest.json` repository/staging copies independently re-diffed: byte-identical. Full detail: Work Order §5 (same session, same findings, not repeated here). **No Stop Condition triggered.**

## 6. Formal Checksum Generation

Computed fresh this session, directly from the raw bytes at the staging path (never read from ET-069's or IR-097's own recorded text as authoritative):

| Artifact | Method | SHA-256 |
|---|---|---|
| `WAR-Pro-v0.3.0-windows-x64.zip` | PowerShell `Get-FileHash -Algorithm SHA256` | `6d0c6626913dec621c9316cfea3c626bdd8f4b7d1d6c7ef794ed11b346ab71ba` |
| `WAR Pro.exe` (onedir copy) | PowerShell `Get-FileHash -Algorithm SHA256` | `50a9648847d42c630808fddb5fb4e48dbaf74c11add0cc6ca95a3042f182d313` |
| `WAR Pro.exe` (ZIP-internal, via `zipfile.read`) | Python 3.14.2 `zipfile.ZipFile.read()` + `hashlib.sha256`, `testzip()` → `None` immediately prior | `50a9648847d42c630808fddb5fb4e48dbaf74c11add0cc6ca95a3042f182d313` |

## 7. Provisional-vs-Formal Comparison

Full record: `evidence/et-070/provisional-vs-formal-comparison.txt`. **Result: MATCH** on all three values against ET-069's provisional hashes. No mismatch; no chain-of-custody failure. This ET's formal checksum is its own fresh derivation (§6), not a copy of ET-069's provisional value — the two happen to be identical, as expected for an unmutated frozen artifact, and that identity is itself the evidence of no mutation since freeze.

## 8. Checksum Manifest

`WAR-Pro-v0.3.0-SHA256SUMS.txt`, exactly two lines, `sha256sum`-compatible format, UTF-8 no BOM, LF-only with trailing newline (independently verified: 175 bytes, no `\r`, first three bytes `6d0`). Two copies produced and independently `diff`-verified byte-identical: `evidence/et-070/WAR-Pro-v0.3.0-SHA256SUMS.txt` (committed) and `<staging>\v0.3.0\WAR-Pro-v0.3.0-SHA256SUMS.txt` (external, uncommitted, publication-ready). No path, commit, or governance metadata embedded in the manifest text itself, per Work Order §7.

## 9. Binding Evidence

`evidence/et-070/checksum-provenance.json` records the full artifact/commit/toolchain/comparison binding (§4–§8 above). `evidence/et-070/sha256.json` records the SHA-256 of every other file in `evidence/et-070/`, mirroring the `evidence/et-066/sha256.json` precedent shape.

## 10. Draft Release Notes / Verification Text

`evidence/et-070/release-notes-draft.md` — explicitly headed `DRAFT — UNPUBLISHED`, containing the artifact filename, both checksum lines, both verification procedures (automated `sha256sum -c`, manual `Get-FileHash`/`certutil`), a reference to (not a re-authoring of) the existing REQ-12217 SmartScreen disclosure document, and an explicit statement that Publication itself remains separate, later, and not performed by this draft or this ET. Not uploaded, posted, or otherwise published.

## 11. No-Publication Boundary Verification

No `git push` performed (`git rev-list --left-right --count origin/main...HEAD` unchanged at `0`/`55` before and after this ET's writes, except for the one local commit's own contribution — see §15). No `git tag` created (`git tag -l` → `v0.1.0`, `v0.2.0`, unchanged). No GitHub Release created. No checksum file, draft, or evidence uploaded anywhere outside the local filesystem. The staging-side manifest copy is a local file on the same machine, not a publication action.

## 12. Requirement / Blocker Non-Overclaim

Restated from §4, explicitly, as this ET's own record: **REQ-12214 is not declared Implemented by this ET** — its own text requires a *published* checksum, and this ET generates and drafts, but does not publish, one. **RB-4, RB-9, RB-10, and RB-11 are not declared Discharged by this ET.** ET-068 §4.18 item 1 (REQ-12214 engineering completion) is achieved only once this ET is **Closed and independently reviewed** — this Execution Record alone does not itself claim that completion; it records that the engineering work item 1 requires has now been performed, pending that review. No ambiguity was found in whether RB-4 may be discharged at the generation stage — GOV-020's own text and ET-068 §4.18 item 2 are unambiguous that RB-4 discharge is a separate, later, governance-layer (GOV) act, never automatic from underlying engineering evidence alone. This is recorded as settled, not as an open ambiguity requiring escalation.

## 13. Fresh Validation

Full record: `evidence/et-070/fresh-validation-evidence.txt`. Summary:

| Check | Result |
|---|---|
| `pytest -q -p no:cacheprovider` | **557 passed, 7 skipped, 2 warnings** (identical to every prior baseline in this Repository — GOV-020 §12, IR-093 §10, ET-068 ER §6, ET-069 ER §10, IR-096 §10, IR-097 §17) |
| `pip check` | `No broken requirements found.` |
| `git diff --check` | clean, exit 0 |
| Prohibited-file diff (`desktop_app`, `desktop_app.spec`, `war_pro`, `pyproject.toml`, `adr`, `tasks/RCR-*`, Catalog, Matrix, `config`, `schemas`, `tests`, `wheelhouse`, `release-readiness-checklist.md`) | empty |
| Tags | unchanged — `v0.1.0`, `v0.2.0` only |
| Binary tracked | none — all `evidence/et-070/*` files confirmed text/JSON |
| Staging artifact mutation | none — ZIP/EXE bytes unchanged before and after this ET (re-hashed identically, §6) |

## 14. Boundary Verification

`git status --short` immediately before the commit step shows exactly this ET's new untracked paths (`tasks/ET-070-*`, `evidence/et-070/`), plus the pre-existing `?? wheelhouse/`. No file outside the Authorized File Boundary (Work Order §11) was created, modified, or removed. No ZIP, EXE, `dist/`, or `build/` path exists anywhere inside the repository tree.

## 15. Staged File List

All Acceptance Criteria (Work Order §12) are met after IR-098 is produced. Exactly nine files are staged for the single local commit this ET's Work Order §15 authorizes:

- `tasks/ET-070-checksum-generation-and-publication-preparation-work-order.md`
- `tasks/ET-070-checksum-generation-and-publication-preparation-execution-record.md`
- `tasks/IR-098-et-070-checksum-generation-and-publication-preparation-review.md`
- `evidence/et-070/checksum-provenance.json`
- `evidence/et-070/provisional-vs-formal-comparison.txt`
- `evidence/et-070/WAR-Pro-v0.3.0-SHA256SUMS.txt`
- `evidence/et-070/release-notes-draft.md`
- `evidence/et-070/fresh-validation-evidence.txt`
- `evidence/et-070/sha256.json`

No other path. `wheelhouse/` remains untracked and unstaged, exactly as before this ET began. The external staging-side `WAR-Pro-v0.3.0-SHA256SUMS.txt` copy is not part of this commit (outside the repository tree, per design).

## 16. Supporting Review

`tasks/IR-098-et-070-checksum-generation-and-publication-preparation-review.md` — session-level only, explicitly not organization-independent.
