# ET-069 — Release Candidate Artifact Build (Execution Record)

| Field | Value |
|---|---|
| Work Order | `tasks/ET-069-release-candidate-artifact-build-work-order.md` |
| Baseline | HEAD `3f5513ee172ea64b590c741c43d845508a9717f6` |
| Status | Complete — session-level review only (IR-096); organization-independent review pending |

## 1. Repository Baseline (re-verified, not assumed)

`git rev-parse HEAD` → `3f5513ee172ea64b590c741c43d845508a9717f6`. `git log -1 --pretty=%s` → `docs(ir-095): independently review ET-068 release artifact strategy`. `git log -1 --pretty=%P` → `061be140772f97cc939826745fd82445841ee022`. `git rev-parse HEAD^{tree}` → `4e433e41977ff9fee01c220cad0c44cb14a1c7c4`. `git rev-parse origin/main` → `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`; `git rev-list --left-right --count HEAD...origin/main` → `53 ahead / 0 behind`. `git status --short` → only `?? wheelhouse/` before this ET's own writes began. `git diff --stat`/`git diff --cached --stat` both empty. `git diff --check` clean. `git tag -l` → `v0.1.0`, `v0.2.0`. Re-checked again immediately before the PyInstaller build and again immediately after freeze: identical, no drift at any point. None of these facts were carried over from any prior session, transcript, subagent report, or completion summary — the two research subagents used earlier in this session to locate and summarize primary-source documents (§3) reported document *contents*, which were then independently spot-re-verified against the actual files (`desktop_app.spec` hash, `pyproject.toml`, ET-068/IR-095 text) before being relied upon; no repository-state fact (HEAD, tags, git status) was taken from a subagent report.

## 2. Document ID Derivation

`ls tasks/ | grep -oE "^ET-[0-9]+" | sort -u | tail -1` → `ET-068`. `ls tasks/ | grep -oE "^IR-[0-9]+" | sort -u | tail -1` → `IR-095`. Next unused, non-colliding identifiers, re-checked directly against the actual `tasks/` listing (not assumed): **ET-069**, **IR-096**. `ADR-0012`'s `ET-053` reservation does not apply (not adjacent to this range).

## 3. Precedent Re-confirmation

Re-read in full this session: `tasks/ET-068-release-artifact-and-checksum-publication-strategy-work-order.md`, `-execution-record.md`, `tasks/IR-094-*.md` (summarized via subagent, cross-checked), `tasks/IR-095-*.md` (summarized via subagent, cross-checked), `adr/ADR-0012-windows-desktop-mvp-architecture.md`, `tasks/RCR-007-windows-desktop-mvp-authorization.md`, `tasks/IR-058-*.md` §23, `tasks/GOV-020-*.md`, `tasks/IR-093-*.md`, `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md`, `desktop_app.spec` (full text read directly, not just hashed), `tasks/ET-062-*.md`, `tasks/ET-063-*.md`, `tests/test_desktop_app_windows_smoke.py` (full text read directly), `tasks/IR-078-*.md` through `IR-081-*.md`, `tasks/GOV-016-*.md`, `tasks/GOV-017-*.md`, `spec/governance/release-readiness-checklist.md`, `pyproject.toml`, `evidence/et-066/provenance.json`, `evidence/et-066/sha256.json`. Findings matched Work Order §4 exactly; `desktop_app.spec`'s independently re-hashed SHA-256 (`b72d97b8...fd7dc`) matched the value already on record in `evidence/et-066/provenance.json`, confirming no drift since ET-066.

## 4. Toolchain and Environment (captured fresh, `evidence/et-069/environment-manifest.json`)

Python `3.14.2`, PyInstaller `6.21.0` (both already installed in `.venv`, re-verified via `python -V` and `pip show pyinstaller`, no reinstall performed). `desktop_app.spec` SHA-256 `b72d97b8b03502d2d23671f81f0d68be1078e982ca512222a55535dd3c2fd7dc`. OS: Microsoft Windows 11 Home, build 10.0.26200. CPU: x64 (AMD64). Locale `zh-TW`, timezone Taipei Standard Time (UTC+8). Full record: `evidence/et-069/environment-manifest.json`.

## 5. Build Execution

Staging root created: `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-release-staging\v0.3.0\` (fixed, persistent, sibling to the repository, outside git tree, per Work Order §10).

Command (run from repository root, `.venv` active, against the committed HEAD above):
```
.venv/Scripts/python.exe -m PyInstaller desktop_app.spec --noconfirm --clean \
  --distpath "<staging>/v0.3.0/dist" --workpath "<staging>/v0.3.0/build"
```
Exit code `0`. Full stdout/stderr captured to `evidence/et-069/build-command-log.txt`. Build completed in the same session, immediately following the Work Order's authorization, against an unmodified tracked working tree.

Onedir output verified: `dist/WAR Pro/WAR Pro.exe` present (2,299,778 bytes); `dist/WAR Pro/_internal/config/` contains all four required files (`decision_weights.yaml`, `evidence_lifetime.yaml`, `extraction_rules.yaml`, `source_trust.yaml`). Total onedir: 949 files, 26,712,464 bytes. Full inventory: `evidence/et-069/artifact-inventory.txt`. The PyInstaller `build\` workpath cache was deleted immediately after the successful build (Work Order §11 decision — pure intermediate, no artifact-identity role); only `dist\WAR Pro\` was retained.

## 6. ZIP Construction and Freeze

Per Work Order §8: a one-time Python 3.14.2 stdlib `zipfile` script (`ZIP_DEFLATED`, `compresslevel=6`), written to the scratchpad directory, walked `dist/WAR Pro` with `dirnames.sort()`/`filenames.sort()` applied at every level, writing each entry as `WAR Pro/<relpath>`. The script aborted-on-existing-output guard was in place (untriggered — no prior ZIP existed at the output path). Output: `WAR-Pro-v0.3.0-windows-x64.zip`, 949 entries, 11,847,110 bytes. Immediately after construction, `zipfile.ZipFile.testzip()` returned `None` (no bad entry) and `namelist()` length matched the expected 949. Full entry-by-entry inventory (CRC32, compressed size, uncompressed size, arcname): `evidence/et-069/zip-inventory.txt`. First entry: `WAR Pro/WAR Pro.exe`. The script was deleted immediately after this single use — it was never committed and does not exist on disk after this ET.

**Freeze Point** (Work Order §9): reached the instant the integrity check above passed. From that point forward, no write occurred to the ZIP or to the onedir `WAR Pro.exe`, in either the staging directory or the (never-created) repository tree — verified by the unchanged provisional hashes recomputed in §7 below and by `git status --short` showing no path outside `evidence/et-069/` and `tasks/ET-069-*` throughout.

## 7. Provisional Identity Hashes

Computed once, immediately after freeze, via `sha256sum`:

| Artifact | SHA-256 (provisional) | Size |
|---|---|---|
| `WAR-Pro-v0.3.0-windows-x64.zip` | `6d0c6626913dec621c9316cfea3c626bdd8f4b7d1d6c7ef794ed11b346ab71ba` | 11,847,110 bytes |
| `WAR Pro/WAR Pro.exe` (inside the ZIP; byte-identical to the onedir copy) | `50a9648847d42c630808fddb5fb4e48dbaf74c11add0cc6ca95a3042f182d313` | 2,299,778 bytes |

**These are PROVISIONAL ENGINEERING IDENTITY HASHES ONLY** — computed and recorded solely for artifact handoff and mutation detection between this ET and the future Checksum Generation and Publication Preparation ET (ET-068 §4.21b). **They are not the REQ-12214 published SHA-256 checksum.** They have not been written to any Release Notes, have not been published anywhere, and do not discharge RB-4, RB-9, or RB-10. `HEAD` was re-verified unchanged (`3f5513ee172ea64b590c741c43d845508a9717f6`) at the moment these hashes were computed. Full record: `evidence/et-069/build-provenance.json`.

## 8. Artifact Handoff

Handoff manifest written in two byte-identical copies (independently `diff`-verified identical): `evidence/et-069/handoff-manifest.json` (committed to the repository) and `<staging>/v0.3.0/handoff-manifest.json` (alongside the artifact). Contains: artifact logical name and exact filename, absolute staging path, source commit SHA and tree identity, `desktop_app.spec` SHA-256, Python/PyInstaller versions, exact build command, ZIP-construction procedure summary, build-completion and freeze timestamps, both artifacts' sizes and provisional SHA-256 values, the ZIP entry count with a pointer to the full inventory file, a six-step next-ET verification procedure, and explicit `no_rebuild_rule`, `no_overwrite_rule`, and `no_publication_status` fields. This closes IR-095 Finding F-3 (previously undefined physical artifact-handoff mechanism between the two decomposed future ETs) — a concrete, cross-session-verifiable mechanism now exists and has been exercised once.

## 9. Smoke-Test Results

Both parts of the Work Order §12 plan executed; full evidence: `evidence/et-069/smoke-test-evidence.txt`.

1. **Recipe-level corroboration**: `ET063_RUN_WINDOWS_SMOKE_TEST=1 .venv/Scripts/python.exe -m pytest -q -v tests/test_desktop_app_windows_smoke.py` (unmodified test file) → **2 passed in 17.98s**. This ran the test's own fresh, independently-isolated build (`tmp_path_factory`), not this ET's staged artifact — retained as corroboration only, not cited as pass evidence for this ET's own artifact.
2. **Artifact-level evidence**: a throwaway ad hoc script (scratchpad, deleted after use), reusing ET-063's exact technique, launched **this ET's own** `<staging>/v0.3.0/dist/WAR Pro/WAR Pro.exe` directly: real subprocess (pid `17080`), window found by PID-matched `EnumWindows` within the timeout (hwnd `196611266`), `WM_CLOSE` sent, process exited on its own with `exit_code=0`, no lingering window on re-poll. **RESULT=PASS.**
3. **No-residual-process re-check** (independent, after both parts): `Get-Process -Name "WAR Pro"` → no matching process.

No smoke-test Stop Condition was triggered.

## 10. Fresh Validation

Full record: `evidence/et-069/fresh-validation-evidence.txt`. Summary:

| Check | Result |
|---|---|
| `pytest -q -p no:cacheprovider` | **557 passed, 7 skipped, 2 warnings** (identical to GOV-020 §12 / IR-093 §10 / ET-068 ER §6 baseline; both warnings are the pre-existing, unrelated `jsonschema.RefResolver` deprecation notice) |
| `pip check` | `No broken requirements found.` |
| `git diff --check` | clean, exit 0 |
| HEAD drift (before build vs. after all evidence written) | none |
| Prohibited-file diff (`desktop_app`, `desktop_app.spec`, `war_pro`, `pyproject.toml`, `adr`, `tasks/RCR-*`, Catalog, Matrix, `config`, `schemas`, `tests`, `wheelhouse`, `release-readiness-checklist.md`) | empty |
| Tags | unchanged — `v0.1.0`, `v0.2.0` only |
| Push | none — still 53 ahead / 0 behind |
| Binary tracked | none — `evidence/et-069/*` confirmed all text/JSON |
| Residual process | none |

## 11. Boundary Verification

`git status --short` immediately before the commit step (§13) shows exactly this ET's eleven Authorized-File-Boundary paths as new/untracked, plus the pre-existing `?? wheelhouse/`. No file outside the Authorized File Boundary (Work Order §13) was created, modified, or removed. No ZIP, EXE, `dist/`, or `build/` path exists anywhere inside the repository tree at any point — the only such paths ever created were under the external staging root.

## 12. Release-Readiness Boundary

Per ET-068 §4.18 (governing, unchanged): this ET advances **none** of REQ-12214 engineering completion, RB-4 discharge, RB-10 discharge, RB-9 discharge, or v0.3.0 publication authorization. It produces the frozen artifact and provisional identity hashes a future Checksum Generation and Publication Preparation ET (ET-068 §4.21b) will independently re-verify and consume. No Requirements Catalog, Traceability Matrix, or Release Blocker change is made by this ET.

## 13. Requirements Claim Boundary

**Not claimed by this ET**: REQ-12214 implemented; checksum published; RB-4, RB-9, or RB-10 discharged; v0.3.0 release-ready; v0.3.0 released. **Claimed**: a Release Candidate Artifact — `WAR-Pro-v0.3.0-windows-x64.zip` — was built, frozen, and staged with a verifiable cross-session handoff mechanism; the actual frozen `WAR Pro.exe` was smoke-tested and passed; organization-independent review remains pending (a future, separate session).

## 14. Acceptance Criteria Results (against Work Order §14)

| # | Criterion | Result |
|---|---|---|
| 1 | Repository Reconstruction Gate re-verified before/after build, no drift | **Met** (§1, §5–§7) |
| 2 | Document IDs correctly re-derived | **Met** (§2) |
| 3 | Build executed against exact committed HEAD, unmodified spec, recorded toolchain | **Met** (§4–§5) |
| 4 | Onedir output verified (exe + all four config files) | **Met** (§5) |
| 5 | Canonical ZIP constructed per §8, verified, frozen, no mutation | **Met** (§6) |
| 6 | Provisional SHA-256 computed and recorded, explicitly labeled non-published | **Met** (§7) |
| 7 | Handoff manifest written (repo + staging, byte-identical), all required fields | **Met** (§8) |
| 8 | Both smoke-test parts executed; artifact-level passes, no residual process | **Met** (§9) |
| 9 | Fresh validation clean | **Met** (§10) |
| 10 | Authorized File Boundary respected exactly | **Met** (§11) |
| 11 | No REQ-12214/RB-4/RB-9/RB-10/release-ready claim | **Met** (§12–§13) |
| 12 | Session-level Review (IR-096) produced, disclosed as not organization-independent | See `tasks/IR-096-et-069-release-candidate-artifact-build-review.md` |
| 13 | Exactly one local commit, only the eleven authorized paths, iff 1–12 met | See §15 below |

## 15. Staged File List

All Acceptance Criteria §1–12 above are met after IR-096 is produced. Exactly eleven files are staged for the single local commit this ET's Work Order §17 authorizes:

- `tasks/ET-069-release-candidate-artifact-build-work-order.md`
- `tasks/ET-069-release-candidate-artifact-build-execution-record.md`
- `tasks/IR-096-et-069-release-candidate-artifact-build-review.md`
- `evidence/et-069/build-provenance.json`
- `evidence/et-069/environment-manifest.json`
- `evidence/et-069/build-command-log.txt`
- `evidence/et-069/artifact-inventory.txt`
- `evidence/et-069/zip-inventory.txt`
- `evidence/et-069/handoff-manifest.json`
- `evidence/et-069/smoke-test-evidence.txt`
- `evidence/et-069/fresh-validation-evidence.txt`

No other path. `wheelhouse/` remains untracked and unstaged, exactly as before this ET began.

## 16. Supporting Review

`tasks/IR-096-et-069-release-candidate-artifact-build-review.md` — session-level only, explicitly not organization-independent.
