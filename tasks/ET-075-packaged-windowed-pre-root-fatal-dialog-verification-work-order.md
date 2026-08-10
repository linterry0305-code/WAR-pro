# ET-075 - Packaged Windowed Pre-root Fatal Dialog Verification (Work Order)

## 1. Identifier and status

| Field | Value |
|---|---|
| Status | **Authorized for execution.** Packaged-runtime verification exercise, executed within the same session that authored it, per explicit session-level instruction. It is not a rebuild, not a discharge, not a release action |
| Date | 2026-08-10 |
| Identifier | **ET-075** — `git ls-files "tasks/ET-075*"` empty at authoring time; highest pre-existing ET is ET-074 |
| Next review identifier | **IR-122** (session-level) — `git ls-files "tasks/IR-122*"` empty at authoring time; highest pre-existing IR is IR-121 |
| Baseline at authoring | Root `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`; branch `main`; HEAD `0e22a6165bfaa38bfde6ea17591de59148f07a6e`; Subject `docs(ir-121): organization-independently review et-074 formal checksum generation`; `git status --short` = `?? wheelhouse/` only; no `v0.3.0` tag locally or on `origin/main`; ahead 79 / behind 0 of `origin/main` |

## 2. RB-12 remaining criterion (quoted verbatim)

Per ET-072 §21 / IR-116 O-2 / IR-117 O-2, reconfirmed untouched by ET-074/IR-121:

> "No PyInstaller build, no `--noconsole` binary, and no real display were exercised in this session to confirm the dialog actually renders in a packaged, console-less build."

Narrow reading, binding for this ET: in a real PyInstaller `console=False`/windowed frozen binary, a pre-root fatal startup failure must produce a GUI-visible fatal-error surface while still failing closed. Only the pre-root path added by ET-072 (`bootstrap_root_factory` in `desktop_app/shell/composition.py`) is in scope. The existing-root failure path (ET-059) is already covered and is explicitly out of scope.

## 3. Authority basis

- ET-073 (`tasks/ET-073-v0.3.0-release-candidate-fresh-rebuild-work-order.md` / `-execution-record.md`) — produced the frozen release-candidate artifact this ET verifies.
- ET-074 (`tasks/ET-074-formal-checksum-generation-execution-record.md`) — produced the formal SHA-256 Checksum Manifest (`evidence/et-074/WAR-Pro-v0.3.0-SHA256SUMS.txt`) this ET re-verifies against.
- IR-121 (`tasks/IR-121-...md`) — organization-independent confirmation of ET-074's hashes.
- ET-072 (`desktop_app/shell/composition.py`'s `bootstrap_root_factory` branch) — the source-level remediation this ET verifies in packaged form.
- ET-063 (`tasks/ET-063-windows-11-frozen-binary-smoke-test-and-subprocess-validation-*.md`) — reused methodology: real-subprocess launch, PID-scoped `EnumWindows`/`GetWindowThreadProcessId`/`GetWindowTextW`, `WM_CLOSE` (`0x0010`) via `user32.dll` P/Invoke.

## 4. Authoritative artifact (read-only for this ET)

`C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-release-staging\v0.3.0-et073\`

| File | Recorded size | Recorded SHA-256 |
|---|---|---|
| `WAR-Pro-v0.3.0-windows-x64.zip` | 11,847,372 bytes | `76624b2c18fd4bbe50044528715178c449c50e7fd3d4c8c735edcd3f84249d0a` |
| `dist\WAR Pro\WAR Pro.exe` | 2,300,273 bytes | `d2b82df810c574cddbd35ff371bbabda955286e69e37c5014b5984cd6243e77f` |

Never mutated by this ET (no delete/rename/repack/unzip-in-place/timestamp change). Not to be confused with ET-069's separate staging root `...\v0.3.0\` (no `-et073` suffix).

## 5. Immutability and disposable-copy rule

All fault injection happens on a disposable copy of the `dist\WAR Pro\` onedir tree, created under `C:\tmp\claude\G---------Obsidian-Vault\b29432c0-b8d1-47ae-bce6-a4d268ad4b83\scratchpad\et-075-disposable\WAR Pro\` — outside both the repository and the release-staging directory. The original artifact is re-hashed before and after all testing (§13/§16 below); any mismatch is a Stop Condition.

## 6. Fault-injection trigger (chosen this session, from direct code reading)

`desktop_app/shell/composition.py::main()` calls `services = services_factory()` (default `build_services`) **before** `root = root_factory()`. `build_services()` constructs `AnalysisService()`, whose constructor (`desktop_app/application/analysis_service.py:100-101`) calls `ResourceLocator().config_dir()` when no `config_dir` is supplied. `ResourceLocator.config_dir()` (`desktop_app/resource_locator.py:164-183`) requires all four `REQUIRED_CONFIG_FILENAMES` (`decision_weights.yaml`, `evidence_lifetime.yaml`, `extraction_rules.yaml`, `source_trust.yaml`) to be present as files under the resolved `config/` directory, raising `ResourceError` — one of `STARTUP_FAILURES` (`composition.py:41-45`) — if any is missing.

**Chosen trigger:** rename `_internal\config\decision_weights.yaml` to `decision_weights.yaml.et075-removed` in the disposable copy only.

**Rationale:**
- Fires strictly inside `services_factory()`, i.e. before `root_factory()` is ever called — `root` stays `None` at the point of failure, which is exactly the `else` branch ET-072 added (`composition.py:138-154`, the `bootstrap_root_factory` path).
- `ResourceError` is a named member of `STARTUP_FAILURES`, so this is not a bare/wildcard exception path.
- A rename (not a delete) keeps the fault trivially, losslessly reversible and auditable within the disposable copy itself, though the whole copy is discarded at cleanup regardless.
- No production code, `.spec` file, or PyInstaller invocation is touched — only one data file inside an already-built, disposable copy of a frozen bundle.
- This is the smallest deterministic change: one file, one rename, one required-config entry removed from `REQUIRED_CONFIG_FILENAMES`'s check.

## 7. Normal-path smoke plan

Launch the unmodified original `WAR Pro.exe` (or a byte-hash-verified throwaway copy) as a real `subprocess.Popen`-equivalent OS process via PowerShell `Start-Process`, capture the exact PID, poll `EnumWindows` filtered by that PID for a visible top-level window, confirm GUI readiness, send `WM_CLOSE` (`0x0010`) via `user32.PostMessageW` to that window's handle, wait with a timeout for process exit, confirm exit code `0`, confirm no child process remains under that PID's process tree (`Get-CimInstance Win32_Process -Filter "ParentProcessId=<pid>"`).

## 8. Fault-injection plan

1. Copy `dist\WAR Pro\` from the authoritative staging path into the scratchpad disposable path; record source, destination, copy timestamp, pre-mutation file count and total size.
2. Rename `_internal\config\decision_weights.yaml` → `decision_weights.yaml.et075-removed` in the disposable copy only.
3. Launch `...\et-075-disposable\WAR Pro\WAR Pro.exe` as a real OS subprocess, capture PID, cap window-appearance wait at ~15-20s.
4. PID-scoped `EnumWindows`: record every top-level window owned by that exact PID — hwnd, title, class name (via `GetClassNameW`), visibility — compared against the normal-run baseline (which has a large main app window; the faulted run should not, and should instead show a small dialog-shaped window).
5. Evidence hierarchy for dialog identification: strong = same PID + new visible top-level window + dialog-like title/class + visual confirmation; fallback = baseline-had-no-such-window vs faulted-run-has-a-new-visible-window-owned-by-exact-PID, plus the process remaining alive (not exited) until that window closes. Window class is recorded as observed, not assumed in advance.
6. Attempt a screenshot of the screen region containing the window via `System.Drawing.Graphics.CopyFromScreen`, saved as PNG into the scratchpad only (never committed, never added to the evidence dir as binary — described in text instead, per this repository's flat-text evidence convention, evidence/et-069 through et-074 being entirely text/json).
7. Close the dialog via the safest available method for whatever window class is actually found (`WM_CLOSE` to the dialog hwnd, or `BM_CLICK`/Return-key to its default button if it is a native `MessageBox`-style dialog), wait for process exit with a timeout; on timeout, `taskkill /PID <pid>` (no `/F` unless graceful terminate fails), and confirm no orphan remains either way.
8. Fail-closed verification: exit code non-zero (record whatever it actually is), no main application window ever appeared during the faulted run, no orphan process survives.

## 9. Checksum re-verification plan

Before any testing (step 1 of the execution sequence) **and** again after all fault-injection testing completes (§16), recompute SHA-256 of both the ZIP and the onedir EXE at the authoritative `v0.3.0-et073` path via `Get-FileHash` (PowerShell) and cross-checked with a second tool (`sha256sum`); must match the recorded values in both cases. A mismatch at either point is an immediate Stop Condition.

## 10. Explicit no-governance-discharge boundary

This ET does **not** discharge RB-12, regardless of outcome. Even on full success, RB-12 engineering evidence is stated as complete/eligible for governance disposition but formal RB state change is reserved for a later, separate GOV cycle. No other RB (RB-1..RB-11), no Catalog (`spec/04-requirements-catalog.md`), no Traceability Matrix (`spec/governance/traceability-matrix.md`), and no other governance disposition is touched by this ET.

## 11. Boundaries (hard, violating any is a Stop Condition)

- No PyInstaller invocation; no regeneration or modification of ET-074's checksum evidence.
- No mutation of the authoritative original artifact in any way.
- No production/application source-code change.
- No touch to other RBs, Catalog, Matrix, RR-002, or any GOV disposition.
- No tag, push, or GitHub Release.
- All scratch helper scripts (PowerShell for window enumeration, dialog closing, screenshot capture) are written into the scratchpad only and deleted after use — never left in the repository or the release-staging directory.

## 12. Acceptance Criteria

| # | Criterion |
|---|---|
| 1 | Original artifact SHA-256 (ZIP + EXE) matches ET-074/IR-121 recorded values, verified before and after testing |
| 2 | Normal-path smoke: real subprocess launched, GUI window found for that PID, clean `WM_CLOSE`, exit code `0`, no orphan |
| 3 | Disposable copy created and isolated from the original, with a recorded pre-mutation inventory |
| 4 | Fault trigger applied to the disposable copy only, deterministically, without touching production code |
| 5 | Faulted launch: PID captured, window enumeration performed and compared against baseline |
| 6 | Dialog identification verdict reached with disclosed evidence tier (strong / fallback) |
| 7 | Dialog closed safely (or the run recorded as a legitimate failed criterion if no dialog ever appears) |
| 8 | Fail-closed: non-zero exit code, no main window ever appeared, no orphan process |
| 9 | Original artifact re-hashed post-test and still matches |
| 10 | Disposable copy and all scratch scripts deleted at cleanup |
| 11 | RB-12 non-discharge boundary explicitly stated in the Execution Record and IR-122 |
| 12 | No other RB, Catalog, Matrix, or GOV disposition touched |
| 13 | `pytest -q`, `pip check`, `git diff --check` all run and reported accurately |
| 14 | No rebuild, no tag, no push, no Release |

## 13. Stop Conditions

| # | Stop condition |
|---|---|
| S-1 | Original artifact checksum mismatch at pre-test or post-test verification |
| S-2 | Disposable copy cannot be isolated safely from the original |
| S-3 | The pre-root fault cannot be triggered deterministically without touching production code |
| S-4 | No dialog/window is observed at all for the faulted run — a legitimate possible outcome (RB-12 packaged criterion FAILS), reported honestly, not reinterpreted |
| S-5 | The faulted process cannot be safely cleaned up (orphan that cannot be killed) |
| S-6 | Fault injection somehow affects the original artifact |
| S-7 | Anything requires a production-code change or a rebuild |
| S-8 | Unexpected repository drift (HEAD moved, uncommitted changes appearing from something other than this ET's own new files) or an ET-075/IR-122 filename collision |

## 14. Review plan

Session-level review only: **IR-122**, explicitly self-disclosed as same-session, not organization-independent, per this repository's established convention (e.g. IR-116, IR-118, IR-120).

## 15. Validation plan

`pytest -q` (full regression, reported as-is, no attempt to fix unrelated pre-existing failures), `pip check`, `git diff --check`. Confirm no artifact mutation, no tag, no push, no GitHub Release after all steps.

## 16. Commit rule

One local commit, exactly: the ET-075 Work Order, the ET-075 Execution Record, the new `evidence/et-075/` files, and IR-122. No production code, no test code, no artifact/checksum files, no Catalog/Matrix changes, no binary screenshots. No amend, no push, no tag.

## Traceability

RB-12 (IR-060 O-10 → ET-059 → IR-063/IR-064 → RR-002 §5 → ET-072 → IR-116/IR-117 O-2, packaging-stage verification named as the remaining gap); ET-073 (frozen release-candidate artifact at `v0.3.0-et073`, unmodified); ET-074/IR-121 (formal checksum evidence, unmodified, re-verified not re-derived); ET-072 (`desktop_app/shell/composition.py`'s `bootstrap_root_factory` branch, unmodified by this ET); ET-063 (windowed real-subprocess methodology, reused/adapted).
