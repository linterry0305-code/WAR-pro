# ET-074 — Formal Checksum Generation for the ET-073 Fresh v0.3.0 Release Candidate (Execution Record)

| Field | Value |
|---|---|
| Work Order | `tasks/ET-074-formal-checksum-generation-work-order.md` |
| Baseline | HEAD `93a3d0b0b37d8d6ac7dd7786d918ad5a57814726` |
| Status | Complete — session-level review only (IR-120); organization-independent review pending |

## 1. Repository Reconstruction Gate (re-verified, not assumed)

`git rev-parse HEAD` → `93a3d0b0b37d8d6ac7dd7786d918ad5a57814726`. `git log -1 --pretty=%s` → `docs(ir-119): organization-independently review et-073 v0.3.0 release-candidate fresh rebuild`. `git log -1 --pretty=%P` → `cece814362962580568dfbd7b3c57bf666624467`. `git rev-parse origin/main` → `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`; `git rev-list --left-right --count origin/main...HEAD` → `0` behind / `77` ahead. `git status --short` → only `?? wheelhouse/` before this ET's own writes began. `git diff --stat`/`git diff --cached --stat` both empty. `git diff --check` clean. `git tag -l` → `v0.1.0`, `v0.2.0`. None of these facts were carried over from the Mission prompt's own "ET-074/IR-120" locators, or from any prior session, transcript, or completion summary — all re-derived directly from git objects and the working tree this session.

## 2. Document ID Derivation

Highest `tasks/ET-*` before this ET → `ET-073`. Highest `tasks/IR-*` before this ET → `IR-119`. No `tasks/ET-074*`, `tasks/IR-120*`, or `evidence/et-074` path existed prior to this ET. Next unused, non-colliding identifiers, confirmed by direct listing before creation: **ET-074**, **IR-120**. The Mission prompt's candidate "ET-074 / IR-120" numbering matched this independent derivation exactly, but was treated as an unverified locator, not a fact, until this re-derivation confirmed it.

## 3. Governing Authority Reconstruction

Re-read in full this session: `tasks/ET-073-*-work-order.md`, `-execution-record.md`, `tasks/IR-118-*.md`, `tasks/IR-119-*.md`, `tasks/ET-070-*-work-order.md`, `-execution-record.md` (structural precedent), `tasks/IR-098-*.md`, `tasks/IR-099-*.md`, `evidence/et-070/checksum-provenance.json`, `evidence/et-070/sha256.json`, `tasks/RR-002-v0.3.0-release-readiness-review.md` (D12 Item 1, RB table). Findings: (1) IR-119 §26 records ET-073 "Approved with Observation — organization-independent," with no unresolved Defect, and explicitly names a future "Checksum Generation and Publication Preparation ET" as not-yet-started, not-yet-authorized *by ET-073 itself* — this ET is that eligible next step, scoped narrower per its own Mission (§10 of the Work Order); (2) ET-070's own precedent (structure, evidence-contract shapes, RB/REQ non-overclaim discipline) is directly reusable, adjusted only for the narrower Release-Notes-excluded scope; (3) this ET's authorized actions are limited to: re-verify the ET-073 frozen artifact, generate the formal Checksum Manifest, generate binding evidence — no Release Notes draft, no publication, no RB/REQ/Catalog/Matrix change. No Stop Condition triggered at this gate.

## 4. Requirement / Blocker Baseline (re-confirmed from primary text, not summarized)

- **REQ-12214** (`spec/04-requirements-catalog.md`, re-confirmed unmodified this session; text requires a *published* SHA-256 checksum). This ET generates the checksum but does **not** publish it. REQ-12214 is **not** declared Implemented or Published by this ET.
- **RB-4** (SHA-256 checksum of the release binary): Standing prior to this ET, per `tasks/RR-002-v0.3.0-release-readiness-review.md` RB table ("Standing (GOV-021: engineering evidence exists, but REQ-12214's `published` condition is unmet...)"). Not discharged by this ET — RB-4 discharge remains a separate, later governance-layer (GOV) act.
- **RB-9** (ADR-0012 D12 binary-asset Release Gate): Standing. Not attempted by this ET.
- **RB-10** (Standing, sole remaining constituent REQ-12214): Not discharged by this ET.
- **RB-11** (push/tag/Release authorization boundary): Standing, unaffected — no push, tag, or publication action performed (§11).
- **RB-12** (pre-root startup fatal-error presentation policy): Standing, per IR-119 §21 (independently re-read, itself unaffected by this ET, which touches no `desktop_app/**` path).

No ambiguity requiring escalation was found in this baseline.

## 5. Frozen Artifact Preflight — Fail-Closed Result

Performed exactly as specified in this ET's Work Order §5, before any write. **Result: MATCH across all three independently recomputed values** (canonical ZIP, onedir EXE, ZIP-internal EXE — the latter two computed by two independently implemented tools each, per Work Order §5 step 3), against ET-073's recorded provisional hashes and IR-119's own independent confirmation. Toolchain binding (`desktop_app.spec` SHA-256 `b72d97b8b03502d2d23671f81f0d68be1078e982ca512222a55535dd3c2fd7dc`, `source_commit_sha` `151d482e6fe5e98f969840b589401f2d76cf2a28` confirmed the direct parent of ET-073's own build commit) independently re-verified unchanged. `handoff-manifest.json` repository/staging copies independently re-diffed: byte-identical. Full detail: Work Order §5 (same session, same findings, not repeated here). **No Stop Condition triggered.**

## 6. Formal Checksum Generation

Computed fresh this session, directly from the raw bytes at the staging path (never read from ET-073's, IR-118's, or IR-119's own recorded text as authoritative, and never from the Mission prompt, which supplied no inline hash values of its own):

| Artifact | Method | SHA-256 |
|---|---|---|
| `WAR-Pro-v0.3.0-windows-x64.zip` | GNU coreutils `sha256sum` (Git Bash) | `76624b2c18fd4bbe50044528715178c449c50e7fd3d4c8c735edcd3f84249d0a` |
| `WAR-Pro-v0.3.0-windows-x64.zip` | PowerShell `Get-FileHash -Algorithm SHA256` (independent .NET implementation) | `76624B2C18FD4BBE50044528715178C449C50E7FD3D4C8C735EDCD3F84249D0A` |
| `WAR Pro.exe` (onedir copy) | GNU coreutils `sha256sum` | `d2b82df810c574cddbd35ff371bbabda955286e69e37c5014b5984cd6243e77f` |
| `WAR Pro.exe` (onedir copy) | PowerShell `Get-FileHash -Algorithm SHA256` | `D2B82DF810C574CDDBD35FF371BBABDA955286E69E37C5014B5984CD6243E77F` |
| `WAR Pro.exe` (ZIP-internal, via `zipfile.read`) | Python 3.10 `zipfile.ZipFile.read()` + `hashlib.sha256`, `testzip()` → `None` immediately prior | `d2b82df810c574cddbd35ff371bbabda955286e69e37c5014b5984cd6243e77f` |

All values agree (case-insensitivity aside) across three independently implemented computation paths, for both files.

## 7. Provisional-vs-Formal Comparison

Full record: `evidence/et-074/provisional-vs-formal-comparison.txt`. **Result: MATCH** on every value against ET-073's provisional hashes recorded in `evidence/et-073/handoff-manifest.json`. No mismatch; no chain-of-custody failure. This ET's formal checksum is its own fresh derivation (§6), not a copy of ET-073's provisional value — the two are identical, as expected for an unmutated frozen artifact, and that identity is itself the evidence of no mutation since ET-073's freeze.

## 8. Checksum Manifest

`WAR-Pro-v0.3.0-SHA256SUMS.txt`, exactly two lines, `sha256sum`-compatible format, UTF-8 no BOM, LF-only with trailing newline (independently verified: 175 bytes, no `\r`, final three bytes `.exe` + `\n`). Two copies produced and independently `diff`-verified byte-identical: `evidence/et-074/WAR-Pro-v0.3.0-SHA256SUMS.txt` (committed) and `<staging>\v0.3.0-et073\WAR-Pro-v0.3.0-SHA256SUMS.txt` (external, uncommitted). Filename is identical to ET-070's own historical manifest only because the evidence-directory (`et-074` vs. `et-070`) and staging-root (`v0.3.0-et073` vs. `v0.3.0`) identities differ — `evidence/et-070/WAR-Pro-v0.3.0-SHA256SUMS.txt` is untouched.

## 9. Binding Evidence

`evidence/et-074/checksum-provenance.json` records the full artifact/commit/toolchain/comparison binding (§4–§8 above). `evidence/et-074/sha256.json` records the SHA-256 of every other file in `evidence/et-074/`, mirroring the `evidence/et-070/sha256.json` precedent shape.

## 10. Release Notes Boundary Verification

No Release Notes draft authored or modified by this ET, per Work Order §10/§16 and the governing Mission's own explicit Release Notes Boundary instruction. `evidence/et-070/release-notes-draft.md` re-confirmed unmodified this session (`git status --short` shows no path under `evidence/et-070/`).

## 11. No-Publication Boundary Verification

No `git push` performed (`git rev-list --left-right --count origin/main...HEAD` unchanged at `0`/`77` before this ET's writes and before its own commit — see §14). No `git tag` created (`git tag -l` → `v0.1.0`, `v0.2.0`, unchanged). No GitHub Release created. No checksum file or evidence uploaded anywhere outside the local filesystem. The staging-side manifest copy is a local file on the same machine, not a publication action.

## 12. Requirement / Blocker Non-Overclaim

Restated from §4, explicitly, as this ET's own record: **REQ-12214 is not declared Implemented or Published by this ET.** **RB-4, RB-9, RB-10, RB-11, and RB-12 are not declared Discharged by this ET.** This Execution Record records that fresh, artifact-current engineering checksum evidence for the current (ET-073) v0.3.0 release-candidate bytes now exists, superseding ET-070's own evidence (which remains valid only as a description of ET-069's superseded bytes, unmodified, not overwritten). Whether/how this supersession is reconciled into REQ-12214's Catalog text or the Traceability Matrix is explicitly left to a future, separate governance-layer (GOV) act — not decided, and not silently assumed, by this ET.

## 13. Fresh Validation

Full record: `evidence/et-074/fresh-validation-evidence.txt`. Summary:

| Check | Result |
|---|---|
| `pytest -q -p no:cacheprovider` | **565 passed, 7 skipped, 2 warnings** (up from ET-070's 557-passed baseline, consistent with ET-071/ET-072 test additions landing in between; skip/warning counts unchanged) |
| `pip check` | `No broken requirements found.` |
| `git diff --check` | clean, exit 0 |
| Prohibited-path diff (`desktop_app`, `desktop_app.spec`, `war_pro`, `pyproject.toml`, `adr`, `tasks/RCR-*`, Catalog, Matrix, `config`, `schemas`, `tests`, `evidence/et-070/**`, `evidence/et-073/**`, `wheelhouse`) | empty |
| Tags | unchanged — `v0.1.0`, `v0.2.0` only |
| Binary tracked | none — all `evidence/et-074/*` files confirmed text/JSON |
| Staging artifact mutation | none — ZIP/EXE bytes re-hashed identically after all evidence-generation activity (§6, and a final independent re-hash in `evidence/et-074/fresh-validation-evidence.txt`) |

## 14. Boundary Verification

`git status --short` immediately before the commit step shows exactly this ET's new untracked paths (`tasks/ET-074-*`, `tasks/IR-120-*`, `evidence/et-074/`), plus the pre-existing `?? wheelhouse/`. No file outside the Authorized File Boundary (Work Order §11) was created, modified, or removed. No ZIP, EXE, `dist/`, or `build/` path exists anywhere inside the repository tree.

## 15. Staged File List

All Acceptance Criteria (Work Order §12) are met after IR-120 is produced. Exactly eight files are staged for the single local commit this ET's Work Order §15 authorizes:

- `tasks/ET-074-formal-checksum-generation-work-order.md`
- `tasks/ET-074-formal-checksum-generation-execution-record.md`
- `tasks/IR-120-et-074-formal-checksum-generation-session-level-review.md`
- `evidence/et-074/checksum-provenance.json`
- `evidence/et-074/provisional-vs-formal-comparison.txt`
- `evidence/et-074/WAR-Pro-v0.3.0-SHA256SUMS.txt`
- `evidence/et-074/fresh-validation-evidence.txt`
- `evidence/et-074/sha256.json`

No other path. `wheelhouse/` remains untracked and unstaged, exactly as before this ET began. The external staging-side `WAR-Pro-v0.3.0-SHA256SUMS.txt` copy is not part of this commit (outside the repository tree, per design).

## 16. Supporting Review

`tasks/IR-120-et-074-formal-checksum-generation-session-level-review.md` — session-level only, explicitly not organization-independent.
