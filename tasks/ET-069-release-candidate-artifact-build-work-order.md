# ET-069 — Release Candidate Artifact Build (Work Order)

| Field | Value |
|---|---|
| Status | Authorized |
| Work type | Engineering / Release Candidate Artifact Build |
| Scope | One PyInstaller `--onedir` build + one ZIP-freeze + provisional-hash handoff staging. No checksum publication. |
| Repository baseline | HEAD `3f5513ee172ea64b590c741c43d845508a9717f6` |
| Review package | IR-096 (session-level; organization-independent review pending, future session) |
| Precedent basis | ET-062 (packaging spec, build command form), ET-063 (Windows smoke-test technique), ET-068 §4 (Release Artifact and Checksum Publication Strategy — governing), IR-095 (identifies the two gaps this ET closes: artifact handoff mechanism, ZIP-construction provenance), `evidence/et-066/provenance.json`/`sha256.json` (evidence-contract shape) |

## 1. Purpose

Execute the first of the two future ETs ET-068 §4.21 decomposed the future release-artifact work into: **(a) Release Candidate Artifact Build**. Run one PyInstaller `--onedir` build from a committed HEAD, construct and freeze the canonical `WAR-Pro-v0.3.0-windows-x64.zip`, compute provisional (non-published) identity hashes, stage the artifact at a fixed, cross-session-accessible external path with a verifiable handoff manifest, and smoke-test the actual generated `WAR Pro.exe`. This closes IR-095 Findings F-3 (undefined physical handoff mechanism) and F-4 (unnamed ZIP-construction provenance field) by defining and executing both, concretely, for the first time. It does **not** perform (b), the future Checksum Generation and Publication Preparation ET (ET-068 §4.21b) — no checksum is published, no Release Blocker is discharged, no requirement is marked implemented.

## 2. Repository Baseline (re-verified this session, not assumed)

`git rev-parse HEAD` → `3f5513ee172ea64b590c741c43d845508a9717f6`. `git log -1 --pretty=%s` → `docs(ir-095): independently review ET-068 release artifact strategy`. `git log -1 --pretty=%P` → `061be140772f97cc939826745fd82445841ee022`. `git rev-parse HEAD^{tree}` → `4e433e41977ff9fee01c220cad0c44cb14a1c7c4`. `git rev-list --left-right --count HEAD...origin/main` → `53 ahead / 0 behind`. `git status --short` → only `?? wheelhouse/`. `git diff --stat`, `git diff --cached --stat` both empty. `git diff --check` clean. `git tag -l` → `v0.1.0`, `v0.2.0` (no `v0.3.0`). None of these facts are carried over from any prior session, transcript, subagent report, or completion summary — all re-derived directly from git objects and the working tree in this session, immediately before authoring this Work Order.

## 3. Authorization Basis

ADR-0012 D4 (PyInstaller `--onedir`, distributed as `WAR-Pro-v0.3.0-windows-x64.zip`); RCR-007 REQ-12214 (checksum requirement — not addressed by this ET); ET-068 §4.21(a) (explicit description of exactly this future ET: "authorized to run `pyinstaller desktop_app.spec` against a committed HEAD, producing `WAR-Pro-v0.3.0-windows-x64.zip` and its internal `WAR Pro.exe`, and to record the provenance evidence... Produces no checksum, no manifest, no claim toward REQ-12214"); IR-095 (organization-independent review of ET-068, identifies the two gaps this ET's §9/§12 close). This ET is the concrete instantiation ET-068 §4.21(a) pre-authorized; it does not need a separate ADR or RCR because it introduces no architecture or requirement-text change (§18 below).

## 4. Primary Sources (re-read in full this session)

`tasks/ET-068-release-artifact-and-checksum-publication-strategy-work-order.md`, `tasks/ET-068-release-artifact-and-checksum-publication-strategy-execution-record.md`, `tasks/IR-094-et-068-release-artifact-and-checksum-publication-strategy-review.md`, `tasks/IR-095-organization-independent-review-of-et-068-release-artifact-and-checksum-strategy.md`, `adr/ADR-0012-windows-desktop-mvp-architecture.md`, `tasks/RCR-007-windows-desktop-mvp-authorization.md`, `tasks/IR-058-gov-010-independent-governance-closure-review.md` §23, `tasks/GOV-020-*-work-order.md`/`-execution-record.md`, `tasks/IR-093-*.md`, `spec/04-requirements-catalog.md` (REQ-12212–12218 rows, v1.22.0), `spec/governance/traceability-matrix.md` (GOV-008 section), `desktop_app.spec`, `tasks/ET-062-*-work-order.md`/`-execution-record.md`, `tasks/ET-063-*-work-order.md`/`-execution-record.md`, `tests/test_desktop_app_windows_smoke.py`, `tasks/IR-078-*.md`, `tasks/IR-079-*.md`, `tasks/IR-080-*.md`, `tasks/IR-081-*.md`, `tasks/GOV-016-*.md`, `tasks/GOV-017-*.md`, `spec/governance/release-readiness-checklist.md`, `tasks/RC-001`/`RA-001`/`RP-001`/`FR-001` (v0.2.0-era, structural precedent only), `pyproject.toml`, `evidence/et-066/provenance.json`, `evidence/et-066/sha256.json`. No conclusion of ET-068 or IR-095 is taken on faith; each cited fact above (e.g. REQ-12214's verbatim text, RB-4/RB-9/RB-10's Standing status) was independently re-confirmed by reading the cited file directly, not inferred from a prior summary.

## 5. Exact Build — Commit Binding

The build must be run against `HEAD 3f5513ee172ea64b590c741c43d845508a9717f6`, re-verified immediately before invoking PyInstaller and again immediately after, with a clean tracked working tree (only the pre-existing `?? wheelhouse/` untracked entry permitted, per ET-068 §4.9). If `HEAD` or any tracked file differs at either check, this ET stops before building (§15).

## 6. Toolchain Binding

- Python: `.venv\Scripts\python.exe` → `Python 3.14.2` (already installed; re-verified this session, no reinstall).
- PyInstaller: `6.21.0` (already installed in `.venv`; re-verified via `pip show pyinstaller` this session, no reinstall).
- `desktop_app.spec` content SHA-256: `b72d97b8b03502d2d23671f81f0d68be1078e982ca512222a55535dd3c2fd7dc` (re-hashed this session — **identical** to the value recorded in `evidence/et-066/provenance.json`, confirming the spec has not changed since ET-066).
- OS: Microsoft Windows 11 Home, build 10.0.26200 (10.0.26200.26200). CPU: x64 (AMD64).
- Working directory for the build invocation: repository root (`C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill`).
- Locale: `zh-TW`. Time zone: Taipei Standard Time (UTC+8). Recorded because evidence timestamps below use this zone.
- All of the above recorded fresh in `evidence/et-069/environment-manifest.json`, not reused from any prior ET's record without independent re-verification (done above).

## 7. Canonical Artifact Definition

Per ET-068 §4.2–§4.3 (governing, unchanged by this ET): the canonical downloadable release artifact is **`WAR-Pro-v0.3.0-windows-x64.zip`**; `WAR Pro.exe` is its internal onedir entry point, not separately distributed. This ET produces exactly these two identities from one build — no installer, no `--onefile`, no alternate distribution form, no rename.

## 8. ZIP Construction Procedure (fixed before build; never re-decided mid-execution)

- **Tool**: Python 3.14.2 standard-library `zipfile` module, invoked via a one-time script.
- **Compression**: `ZIP_DEFLATED`, default `compresslevel` (6).
- **Input directory**: the onedir bundle produced by this build at `<staging>\v0.3.0\dist\WAR Pro\` (contains `WAR Pro.exe` and `_internal\`).
- **Output path**: `<staging>\v0.3.0\WAR-Pro-v0.3.0-windows-x64.zip`, where `<staging>` = `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-release-staging` (§10).
- **ZIP top-level structure**: a single top-level directory `WAR Pro/` inside the archive (mirrors the onedir folder name), so extracting the ZIP reproduces `WAR Pro\WAR Pro.exe` and `WAR Pro\_internal\...` exactly. No convention for this existed before this ET; this choice is fixed here and must not be changed by any future rebuild of this artifact.
- **Path separator behavior**: archive entry names use forward slashes (`/`), the ZIP-format-standard separator, regardless of the host OS backslash convention — `zipfile`'s default behavior when given `arcname` strings built with `/`.
- **Entry ordering**: deterministic — `os.walk` over the input directory with `dirnames.sort()` and `filenames.sort()` applied at every level before entries are written, so the archive's internal entry order is stable and reproducible within this session/toolchain.
- **Timestamp handling**: each entry's stored timestamp is the source file's own filesystem mtime (`zipfile`'s default `ZipInfo.from_file` behavior) — not normalized/zeroed, since this ET does not claim cross-machine byte-reproducibility (§9 below), only intra-session mutation detection.
- **Overwrite behavior**: the script aborts with an error (does not overwrite, does not append) if `WAR-Pro-v0.3.0-windows-x64.zip` already exists at the output path.
- **Hidden files**: none expected in a fresh PyInstaller onedir output; none are excluded by special-case logic — every file under the input directory is included.
- **Temporary files**: none expected; the script does not filter by extension, since PyInstaller's own `--clean` build produces no editor/OS temp files in `dist\`.
- **Encoding**: filenames are ASCII/UTF-8-safe (PyInstaller's own output uses only ASCII names except the top-level `WAR Pro` folder/exe name itself, which is ASCII with a space — `zipfile` handles this natively).
- **Newline effects**: none — no text files are individually rewritten; all bytes are copied verbatim from source files into the archive.
- **Repeated execution**: not permitted against the same output path (see Overwrite behavior above) — a second attempt requires either a fresh staging subdirectory or explicit deletion of the prior attempt, which this ET does not perform automatically.
- **Post-build integrity**: the ZIP is opened read-only immediately after creation (`zipfile.ZipFile(...).testzip()` plus a full `namelist()` capture) to verify structural integrity before freezing (§9). No re-compression, no repackaging with a different tool, ever.
- **Script lifecycle**: written to the scratchpad directory (outside both the repository and the staging path), executed exactly once, deleted immediately after use. It is never committed and never left on disk after this ET completes — matching the user's standing rule for one-time scripts, and keeping the Authorized File Boundary (§13) exact.

## 9. Artifact Freeze Rules

Per ET-068 §4.7 (governing, unchanged): the Freeze Point is **Build Output** — immediately after the one PyInstaller invocation (§6) and the one ZIP-construction step (§8) both complete and the ZIP's structural integrity is verified (§8, Post-build integrity). From that instant: the ZIP's bytes and the EXE's bytes (both inside the ZIP and in the onedir `dist\WAR Pro\` copy) must never be modified, re-zipped, re-signed, re-timestamped, or rebuilt under the same filename. If any defect is found after freezing, the correct response is to discard the frozen artifact and restart the entire build-to-freeze sequence from a fresh PyInstaller invocation into a new, distinguishably-named location — never to patch frozen bytes in place. This ET does not claim cross-machine reproducibility (ET-068 §4.8's own disclaimer); it only guarantees that, once frozen in this session, the bytes staged for handoff remain byte-identical until the next ET consumes them.

## 10. Artifact Handoff Mechanism

**Staging root**: `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-release-staging\v0.3.0\` — a fixed, named, persistent directory, sibling to the repository (not inside it, not a system temp directory, not subject to any automatic cleanup), created by this ET if it does not already exist. This path is chosen because: (a) it is outside the git-tracked tree, satisfying ET-068 §4.15's "never committed to the Repository" rule for binaries; (b) unlike `tmp_path_factory` (used by `tests/test_desktop_app_windows_smoke.py`), it survives across sessions and process exits; (c) it is not a Windows/system temp path subject to OS-level periodic cleanup.

**Staging layout**:
```
C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-release-staging\v0.3.0\
├── dist\WAR Pro\WAR Pro.exe          (onedir bundle, kept — §11)
├── dist\WAR Pro\_internal\...
├── WAR-Pro-v0.3.0-windows-x64.zip    (canonical frozen artifact)
└── handoff-manifest.json             (staging copy, byte-identical to the repo copy)
```
The `build\` PyInstaller workpath cache used during the build is deleted after a successful build (§11) — it is pure intermediate output, not part of artifact identity.

**Handoff manifest** (`evidence/et-069/handoff-manifest.json`, committed to the repository, plus a byte-identical copy at `<staging>\v0.3.0\handoff-manifest.json`) records at minimum: artifact logical name, exact ZIP filename, absolute staging path, source commit SHA and tree hash, `desktop_app.spec` SHA-256, Python version, PyInstaller version, exact build command, exact ZIP-construction procedure summary, build-completion and freeze timestamps, ZIP and EXE file sizes, provisional SHA-256 of both, complete ZIP entry inventory, the expected next-ET (Checksum Generation) verification procedure, and explicit `no_rebuild`, `no_overwrite`, and `no_publication_status` boolean/text fields. A future Checksum Generation ET must: locate this exact staging path, verify the ZIP and EXE exist, recompute their SHA-256, compare against this manifest's recorded provisional hashes, verify the source-commit/toolchain binding still matches its own re-derivation, and stop (not rebuild) on any mismatch.

## 11. Evidence Boundary

Only text/JSON evidence is committed to the repository, under `evidence/et-069/` (mirrors the `evidence/et-066/` convention): `build-provenance.json`, `environment-manifest.json`, `build-command-log.txt`, `artifact-inventory.txt`, `zip-inventory.txt`, `handoff-manifest.json`, `smoke-test-evidence.txt`, `fresh-validation-evidence.txt`. No binary, no secret, no credential, no full build cache, and no copy of `dist/`/`build/` is committed. Absolute paths appearing in evidence are disclosed as machine-local (this specific Windows account/session), not portable guarantees. The onedir bundle (`dist\WAR Pro\`) is **kept** in the staging directory (not deleted) after this ET completes, since it costs little and aids future inspection/re-verification; the PyInstaller `build\` workpath cache is **deleted** after a successful build, since it is pure intermediate tool cache with no artifact-identity role.

## 12. Smoke-Test Plan

`tests/test_desktop_app_windows_smoke.py` (ET-063, unmodified — this ET does not touch `tests/**`) always builds its own fresh, independently-isolated onedir bundle via `tmp_path_factory`; it has no parameter to point at an already-built exe. Given the prohibition on modifying `tests/**`, this ET uses a two-part smoke-test plan:

1. **Recipe-level corroboration**: run the existing opt-in pytest smoke test once (`ET063_RUN_WINDOWS_SMOKE_TEST=1 .venv\Scripts\python.exe -m pytest -q -v tests/test_desktop_app_windows_smoke.py`), fresh in this session, against the same committed HEAD and toolchain. This is **not** cited as pass evidence for this ET's own artifact — it corroborates that the same spec/commit/toolchain combination reliably produces a launchable, cleanly-exiting build.
2. **Artifact-level evidence** (the actual requirement): a throwaway, non-test ad hoc Python script — written to the scratchpad, never committed, deleted after use — applying the same technique ET-063 established (`subprocess.Popen` direct-path launch, `ctypes`/`user32.dll` `EnumWindows`+`GetWindowThreadProcessId`+`GetWindowTextW` PID-matched window detection, `PostMessageW(WM_CLOSE)`, `process.wait()` with an explicit timeout, exit-code assertion, post-exit window-gone re-poll, `finally`-gated cleanup-only kill) run directly against **this ET's own** `<staging>\v0.3.0\dist\WAR Pro\WAR Pro.exe`. Only the script's captured output (PID, window-found timestamp, exit code, timing, no-residual-process confirmation) is retained as evidence (`evidence/et-069/smoke-test-evidence.txt`); the script itself is not retained.

A failure in part 2 is a Stop Condition (§15); a failure in part 1 alone (with part 2 passing) is disclosed but not automatically a Stop Condition, since part 1's build is not the artifact being shipped.

## 13. Authorized File Boundary

Only these eleven new files may be created (all under `tasks/` or `evidence/et-069/`):

- `tasks/ET-069-release-candidate-artifact-build-work-order.md` (this file)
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

No other repository path may be created or modified. In particular: `desktop_app/**`, `war_pro/**`, `tests/**`, `schemas/**`, `config/**`, `adr/**`, every pre-existing `tasks/*.md` file, `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md`, `pyproject.toml`, `desktop_app.spec`, `release-readiness-checklist.md`, `wheelhouse/**`, and `.venv/**` are all out of bounds. Outside the repository, only the fixed staging path (§10) is written to; no other location on disk is modified except the scratchpad (for the two one-time, deleted-after-use scripts).

## 14. Acceptance Criteria

1. Repository Reconstruction Gate re-verified before build and after build, with no drift (§5).
2. Document IDs (ET-069, IR-096) correctly re-derived from the actual repository listing, not assumed.
3. Build executed against the exact committed HEAD, using the unmodified `desktop_app.spec` and the recorded toolchain versions (§6).
4. Onedir output verified to contain `WAR Pro.exe` and `_internal\config\*.yaml` (all four required config files).
5. Canonical ZIP constructed exactly per §8, structurally verified, and frozen per §9 with no subsequent mutation.
6. Provisional SHA-256 of ZIP and EXE computed and recorded, explicitly labeled non-published/non-REQ-12214 evidence (§16).
7. Handoff manifest written (repo + staging copies, byte-identical), containing every field §10 requires.
8. Both parts of the smoke-test plan (§12) executed against real, freshly-built artifacts; part 2 (artifact-level) passes with no residual process.
9. Fresh validation clean: full `pytest -q`, `pip check`, `git diff --check`, changed-file/prohibited-file checks, no binary tracked, no tag, no push.
10. Authorized File Boundary (§13) respected exactly — no other repository path touched.
11. No claim made that REQ-12214 is implemented, or that RB-4, RB-9, or RB-10 is discharged, or that v0.3.0 is release-ready (§16, §18).
12. Session-level Review (IR-096) produced, explicitly disclosing it is not organization-independent.
13. Exactly one local commit made, containing only the eleven Authorized-File-Boundary paths, if and only if items 1–12 are all met.

## 15. Stop Conditions

- Repository root, branch, or HEAD does not match §2 at any re-check (before build, after build, before commit).
- Any staged file, unexpected tracked modification, or untracked file beyond the pre-existing `wheelhouse/` and this ET's own authorized outputs.
- The PyInstaller build command fails, or its output does not structurally match §7/§8's expectations.
- `desktop_app.spec` or any production/test source file is found to require modification to complete the build.
- The ZIP's structure, top-level directory name, or filename does not match §7/§8 exactly.
- Any attempt or need to modify, re-zip, rename, or overwrite the ZIP after the Freeze Point (§9).
- Recomputing the provisional SHA-256 of the ZIP or EXE after freezing produces a different value than first recorded.
- The staging path (§10) cannot be created, is not writable, or is not stable/persistent across a re-check.
- The artifact-level smoke test (§12 part 2) fails, hangs past its timeout, or leaves a residual `WAR Pro.exe` process.
- `pytest -q`, `pip check`, or `git diff --check` fails or shows an unexplained deviation from the pre-existing baseline.
- The changed-file set exceeds the Authorized File Boundary (§13) at any point.
- Any need arises for a new governance judgment (Catalog/Matrix/ADR/RCR change) not already resolved by ET-068's governing Strategy.

Any one of these halts execution before the commit step (§17); only findings up to and including the triggering check are preserved in the Execution Record; no claim of completion or release-readiness follows a halt.

## 16. Release-Readiness Boundary

Per ET-068 §4.18 (governing, unchanged by this ET): REQ-12214 engineering completion, RB-4 discharge, RB-10 discharge, RB-9 discharge, and v0.3.0 publication authorization are five distinct, non-implying gates. **This ET advances none of them.** It produces the frozen artifact and its provisional identity hashes that a future Checksum Generation ET (ET-068 §4.21b) will consume — REQ-12214's engineering completion is only achieved once that future ET is Closed and independently reviewed with a correct, evidenced, published-in-form checksum, which this ET does not attempt. This ET makes no Requirements Catalog, Traceability Matrix, RB, or release-readiness claim of any kind.

## 17. Commit Boundary

If and only if all Acceptance Criteria (§14) are met, including a clean Fresh Validation re-run and a passing artifact-level smoke test, exactly one local commit is made, containing only the eleven files listed in §13. No `git push`, no `git tag`, no GitHub Release action, no `--amend`, no rebase, no history rewrite under any outcome. If any criterion is not met, the Execution Record and IR-096 are still produced (documenting the failure/halt), but no commit is made.

## 18. Explicit Non-Goals

This ET does **not**: compute or publish a REQ-12214 checksum manifest; declare REQ-12214 implemented; declare RB-4, RB-9, or RB-10 discharged; declare v0.3.0 release-ready or released; create a git tag; create a GitHub Release; push to any remote; amend, rebase, or rewrite history; modify the Requirements Catalog, Traceability Matrix, any ADR, RCR, or any existing ET/IR/GOV document; introduce an installer, MSI, or `--onefile` packaging; commit any binary artifact (`dist/`, `build/`, ZIP, or EXE) to the repository; perform an offline security scan, SBOM generation, or any RB-6/RB-7/RB-9 disposition; or begin any organization-independent review (that is explicitly future, separate-session work).
