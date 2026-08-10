# ET-075 - Packaged Windowed Pre-root Fatal Dialog Verification (Execution Record)

| Field | Value |
|---|---|
| Work Order | `tasks/ET-075-packaged-windowed-pre-root-fatal-dialog-verification-work-order.md` |
| Date | 2026-08-10 |
| Baseline | HEAD `0e22a6165bfaa38bfde6ea17591de59148f07a6e` ("docs(ir-121): organization-independently review et-074 formal checksum generation") |
| Status | Complete — session-level review only (IR-122); organization-independent review pending |

## 1. Repository Reconstruction Gate

`git rev-parse HEAD` → `0e22a6165bfaa38bfde6ea17591de59148f07a6e`; `git branch --show-current` → `main`; `git status --short` → `?? wheelhouse/` only, before this ET's own writes began; `git ls-files "tasks/ET-075*" "tasks/IR-122*"` both empty at start. Highest pre-existing ET was `ET-074`; highest pre-existing IR was `IR-121`. **ET-075 / IR-122 confirmed unclaimed.** No collision, no drift at any point during execution (re-checked after every phase; final re-check §16 below).

## 2. RB-12 remaining criterion (recap)

Per ET-072 §21 / IR-116 O-2 / IR-117 O-2: *"No PyInstaller build, no `--noconsole` binary, and no real display were exercised in this session to confirm the dialog actually renders in a packaged, console-less build."* This ET supplies exactly that missing evidence, narrowly, for the pre-root path only (ET-072's `bootstrap_root_factory` branch). The existing-root path (ET-059) is out of scope and was not re-tested.

## 3. Step 1 — Pre-test artifact integrity re-verification

Two independent tools, both matching the ET-074/IR-121 recorded values exactly:

| Tool | ZIP SHA-256 | EXE SHA-256 |
|---|---|---|
| `sha256sum` | `76624b2c18fd4bbe50044528715178c449c50e7fd3d4c8c735edcd3f84249d0a` | `d2b82df810c574cddbd35ff371bbabda955286e69e37c5014b5984cd6243e77f` |
| PowerShell `Get-FileHash` | `76624B2C18FD4BBE50044528715178C449C50E7FD3D4C8C735EDCD3F84249D0A` | `D2B82DF810C574CDDBD35FF371BBABDA955286E69E37C5014B5984CD6243E77F` |

Sizes: ZIP `11847372` bytes, EXE `2300273` bytes — both exact matches. Full detail: `evidence/et-075/artifact-checksum-reverification.txt`. **No Stop Condition. Proceeded.**

## 4. Step 2 — Fault-trigger derivation from source

Read directly (not assumed): `desktop_app/shell/composition.py`, `desktop_app/application/analysis_service.py`, `desktop_app/resource_locator.py`. `composition.main()` calls `services = services_factory()` (default `build_services`) strictly before `root = root_factory()`. `build_services()` constructs `AnalysisService()`, which — when no `config_dir` is supplied — calls `ResourceLocator().config_dir()`. `config_dir()` (`resource_locator.py:164-183`) requires all four `REQUIRED_CONFIG_FILENAMES` present under the resolved `config/` directory, raising `ResourceError` (a named `STARTUP_FAILURES` member) if any is missing.

**Chosen trigger:** rename `_internal\config\decision_weights.yaml` → `decision_weights.yaml.et075-removed` in the disposable copy only. This fires inside `services_factory()`, before `root_factory()` is ever called, so `root` stays `None` — exactly the branch ET-072 added. Full rationale: Work Order §6; `evidence/et-075/fault-injection-manifest.json`. `desktop_app.spec:62` independently confirmed `console=False` — the authoritative artifact is a windowed build (`evidence/et-075/noconsole-build-confirmation.txt`).

## 5. Step 3 — Work Order authored before any EXE launch

`tasks/ET-075-...-work-order.md` written and saved before step 4 below was executed, per the mandated sequence.

## 6. Step 4 — Normal-path smoke test (unmodified original artifact)

Real OS subprocess via PowerShell `Start-Process`, launched from an isolated scratchpad `cwd` outside the Repository. Window enumeration adapted from ET-063's `ctypes`/`user32.dll` technique (`EnumWindows`/`GetWindowThreadProcessId`/`GetWindowTextW`/`PostMessageW`), reimplemented in a PowerShell C# `Add-Type` P/Invoke helper (scratch-only, deleted at cleanup).

| Field | Value |
|---|---|
| Exe | `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-release-staging\v0.3.0-et073\dist\WAR Pro\WAR Pro.exe` (unmodified original) |
| PID | `40768` |
| Window found | hwnd `1117038`, title `"WAR Pro"`, class `"TkTopLevel"`, visible, rect `(52,52,1441,522)` → 1389×470px |
| Close method | `WM_CLOSE` (`0x0010`) via `PostMessageW` to the window's own handle |
| Exit | process exited on its own within 15s; exit code `0` |
| Orphan check | no child process under pid `40768`; pid absent from process list post-exit |

**Result: PASS.** Full log: `evidence/et-075/normal-path-smoke-log.txt`. This establishes the baseline main-window signature (class `TkTopLevel`, title `"WAR Pro"`, ~1389×470) used for comparison against the faulted run.

## 7. Step 5 — Disposable copy creation

| Field | Value |
|---|---|
| Source | `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-release-staging\v0.3.0-et073\dist\WAR Pro` |
| Destination | `C:\tmp\claude\G---------Obsidian-Vault\b29432c0-b8d1-47ae-bce6-a4d268ad4b83\scratchpad\et-075-disposable\WAR Pro` |
| Copy window (UTC) | `2026-08-10T09:45:22Z` → `2026-08-10T09:45:24Z` |
| Pre-mutation inventory | 949 files, 26,712,959 bytes |
| Post-copy inventory | 949 files, 26,712,959 bytes — exact match |

Destination is outside both the Repository and the release-staging directory. Full manifest: `evidence/et-075/disposable-copy-manifest.json`.

## 8. Step 6 — Fault trigger applied

`_internal\config\decision_weights.yaml` renamed to `decision_weights.yaml.et075-removed` in the disposable copy only. Immediately re-verified the original's `_internal\config\` still contained all four required files, unchanged. Detail: §4 above; `evidence/et-075/fault-injection-manifest.json`.

## 9. Steps 7–12 — Faulted launch, window enumeration, dialog identification, cleanup, fail-closed verification

Two launches of the faulted disposable copy were performed (attempt 1: `WM_CLOSE` then `taskkill` fallback; attempt 2: `BM_CLICK` on the dialog's own OK button, then `WM_CLOSE`, then `taskkill` fallback — added because attempt 1's plain `WM_CLOSE` alone did not dismiss the dialog within 10s, and a more targeted signal was worth trying before relying on `taskkill`). Both attempts reproduced the identical window signature.

| Field | Attempt 1 | Attempt 2 |
|---|---|---|
| PID | `31956` | `11992` |
| Window | hwnd `921954`, title `"WAR Pro"`, class `"#32770"`, visible, rect `(529,331,1023,549)` → 494×218px | hwnd `330656`, title `"WAR Pro"`, class `"#32770"`, visible, rect `(529,331,1023,549)` → 494×218px (identical) |
| Child button found | — (not attempted this run) | hwnd `919754`, title `"確定"` (OK/Confirm), class `"Button"` |
| Close sequence attempted | `WM_CLOSE` → (no exit within 10s) → `taskkill /PID` (no `/F`) | `BM_CLICK` on OK button → (no exit within 10s) → `WM_CLOSE` → (no exit within 10s) → `taskkill /PID` (no `/F`) |
| Outcome | Process exited on its own after `taskkill`'s request (`WaitForExit` succeeded — the forced `.Kill()` fallback branch was **never** reached) | Same — process exited on its own; `.Kill()` fallback **never** reached |
| Final exit code | `1` | `1` |
| Orphan check | No child process; pid absent post-exit | No child process; pid absent post-exit |

**Disclosed limitation:** `WM_CLOSE` alone did not dismiss the native `#32770` dialog within 10s in either attempt (unlike the normal-path Tk root, which responded immediately). Because multiple graceful-close signals (`BM_CLICK`, `WM_CLOSE`, `taskkill`'s own close request) were in flight before either process exited, this ET cannot cleanly attribute the exit to exactly one signal in isolation — disclosed here rather than overclaimed. What is not in doubt in either attempt: a real, visible, dialog-class window appeared, owned by the exact launch PID, distinct in class and size from the baseline; no main application window (`TkTopLevel`/`"WAR Pro"`/~1389×470) ever appeared; the process never reached `EXIT_OK`; `.Kill()`/`TerminateProcess` was never invoked in either attempt; no orphan process remained after either attempt. Full logs: `evidence/et-075/faulted-run-attempt1-log.txt`, `evidence/et-075/faulted-run-attempt2-log.txt`.

### Dialog identification verdict

**Strong evidence tier** (Work Order §8 item 5's hierarchy): same exact PID as this ET's own launch, a new visible top-level window distinct in **both** class (`TkTopLevel` vs `#32770`) and size (1389×470 vs 494×218) from the baseline, plus direct visual confirmation of the dialog's own error text. Full comparison: `evidence/et-075/window-enumeration-comparison.json`.

### Visual evidence

Two screenshots were captured (`System.Drawing.Graphics.CopyFromScreen` over the dialog's own `GetWindowRect` rectangle), both showing: a small dialog titled `"WAR Pro"`, a red error icon, and the text *"WAR Pro could not start: Required config file(s) missing from resource root: decision_weights.yaml: ..."* — the literal `str()` of the `ResourceError` raised by `ResourceLocator.config_dir()`, routed through `composition.main()`'s `message = str(exc)` into `show_error_dialog`'s `messagebox.showerror(...)` call (confirmed by direct source read, not inferred from the screenshot alone). No main application window is visible in either screenshot. Both PNGs were described, hashed, and then deleted per this repository's flat text/json evidence convention (no binary screenshot committed). Full description: `evidence/et-075/dialog-visual-evidence.txt`.

## 10. Fail-closed assessment

| Check | Result |
|---|---|
| Exit code non-zero in both faulted attempts | **Met** — `1` in both |
| No main application window ever appeared in either faulted attempt | **Met** — only the `#32770` dialog was observed for either PID |
| No orphan process survives either attempt | **Met** — confirmed via `Get-CimInstance Win32_Process -Filter ParentProcessId=...` and `tasklist`/`Get-Process` re-checks |

**RB-12 packaged-criterion verdict: PASS.** A real, windowed (`console=False`), PyInstaller-packaged pre-root startup failure produces a GUI-visible fatal-error surface (a native dialog carrying the exact `ResourceError` text) while still failing closed (non-zero exit, no main window, no orphan). This is the specific gap ET-072 §21 / IR-116 O-2 named as remaining.

## 11. Step 13 — Post-test artifact re-verification

| Tool | ZIP SHA-256 | EXE SHA-256 |
|---|---|---|
| PowerShell `Get-FileHash` (post-test) | `76624B2C18FD4BBE50044528715178C449C50E7FD3D4C8C735EDCD3F84249D0A` | `D2B82DF810C574CDDBD35FF371BBABDA955286E69E37C5014B5984CD6243E77F` |

Identical to pre-test and to the ET-074/IR-121 recorded values. Directory-level re-check: 949 files, 26,712,959 bytes, all four `_internal\config\*.yaml` files present at the authoritative path. **The original artifact was never mutated; the disposable copy was fully isolated.** Full detail: `evidence/et-075/artifact-checksum-reverification.txt`.

## 12. Step 14 — Cleanup

Disposable copy directory, all scratch `.ps1` helper scripts, their `.log` outputs, both screenshot PNGs, and all launch-`cwd` scratch directories were deleted from the scratchpad after their content was transcribed verbatim into `evidence/et-075/`. Full record: `evidence/et-075/cleanup-and-orphan-verification.txt`. Post-cleanup scratchpad listing: empty.

## 13. Step 15 — Optional normal-smoke recheck

**Not performed, and not necessary.** All fault-testing tooling (PowerShell process launches, window messages, screenshot capture) operated exclusively against the disposable copy's own subprocess PIDs and windows; nothing wrote to, or altered any environment state shared with, the original artifact or any future launch of it. The pre/post-test checksum match at the byte level (§3, §11) is itself the strongest possible confirmation that no shared state was affected. A further normal-smoke rerun would add no new evidence beyond what §6 and §11 already establish.

## 14. Boundary / Non-Overclaim (mirrors ET-074 §12 style)

- **No PyInstaller rebuild.** No `.spec` change, no binary/ZIP regeneration, no invocation of PyInstaller by this ET.
- **No checksum regeneration.** ET-074's `evidence/et-074/WAR-Pro-v0.3.0-SHA256SUMS.txt` was read and cross-checked against, never modified or recomputed as a "new" formal manifest.
- **No production or test code changed.** `git diff --name-only -- desktop_app tests` is empty for this ET; no path under either directory appears in this ET's own diff.
- **No other RB touched.** RB-1 through RB-11 are unmentioned beyond citation; this ET's only subject is RB-12's named remaining packaging-stage gap.
- **No Catalog/Matrix edit.** `spec/04-requirements-catalog.md` and `spec/governance/traceability-matrix.md` are untouched by this ET.
- **RB-12 is not discharged by this ET.** Engineering evidence for the packaged, windowed, pre-root fatal-dialog criterion is now **complete and eligible for governance disposition**, but the formal RB state change (Standing → Discharged, or whatever wording a future GOV cycle chooses) is reserved for a later, separate GOV cycle — exactly as ET-063's own REQ-12213/REQ-12215 evidence was reserved for a future GOV act, and exactly as the Work Order §10/§16 required in advance.
- **No Requirement status change.** No `REQ-*` is declared Implemented, Published, or otherwise advanced by this document.
- **No publication action.** No tag, no push, no GitHub Release.

## 15. Validation

| Check | Result |
|---|---|
| `.venv\Scripts\python.exe -m pytest -q` (full regression) | **565 passed, 7 skipped, 2 warnings, 0 failed** |
| `.venv\Scripts\python.exe -m pip check` | **`No broken requirements found.`** |
| `git diff --check` | **Clean, exit 0** |

## 16. Full Regression / pip check / diff check / final repo state

Run after all evidence above was captured, before commit:

```
565 passed, 7 skipped, 2 warnings in 2.95s
```

The two warnings are the pre-existing, unrelated `jsonschema.RefResolver` deprecation warning (`tests/test_knowledge_repository_runtime.py:7`), identical in count to prior ETs' baselines. `0 failed` — no new failure, and the Catalog-version-guard failure recorded as a known, disclosed pre-existing condition in ET-063 §12 is not present in this run (resolved by a later, unrelated cycle prior to this ET; not investigated or claimed by this ET, since `spec/**` is out of scope here). No package installed, upgraded, or removed by this ET. `git status --short` before commit: `?? evidence/et-075/`, `?? tasks/ET-075-...-work-order.md`, `?? tasks/ET-075-...-execution-record.md`, plus the pre-existing `?? wheelhouse/` — no `desktop_app/**` or `tests/**` path appears at any point in this ET.

## 17. Acceptance Criteria Results (against Work Order §12)

| # | Criterion | Result |
|---|---|---|
| 1 | Original artifact SHA-256 matches before/after | **Met** (§3, §11) |
| 2 | Normal-path smoke: window found, clean exit 0, no orphan | **Met** (§6) |
| 3 | Disposable copy created and isolated, pre-mutation inventory recorded | **Met** (§7) |
| 4 | Fault trigger applied to disposable copy only, deterministic, no production-code change | **Met** (§8) |
| 5 | Faulted launch: PID captured, window enumeration vs baseline | **Met** (§9) |
| 6 | Dialog identification verdict with disclosed evidence tier | **Met — strong tier** (§9) |
| 7 | Dialog closed safely | **Met with disclosed limitation** — graceful signals only, no forced `Kill()`, but exact attributing signal ambiguous (§9) |
| 8 | Fail-closed: non-zero exit, no main window, no orphan | **Met** (§10) |
| 9 | Original artifact re-hashed post-test, matches | **Met** (§11) |
| 10 | Disposable copy and scratch scripts deleted | **Met** (§12) |
| 11 | RB-12 non-discharge boundary stated | **Met** (§14) |
| 12 | No other RB/Catalog/Matrix/GOV touched | **Met** (§14) |
| 13 | `pytest`/`pip check`/`git diff --check` run and reported | **Met** (§16) |
| 14 | No rebuild/tag/push/Release | **Met** (§14) |

**All 14 criteria Met. RB-12 packaged-criterion verdict: PASS (§10).**

## 18. Final status

```
Complete — same-session review (IR-122) performed; organization-independent review still recommended for a future session
```

## Traceability

ET-075 (this record); ET-075 Work Order (Authorized, unedited); IR-122 (`tasks/IR-122-...md`, same-session, explicitly not organization-independent); RB-12 (IR-060 O-10 → ET-059 → IR-063/IR-064 → RR-002 §5 → ET-072 → IR-116/IR-117 O-2, now additionally advanced by real packaged-runtime evidence — not discharged); ET-073 (frozen release-candidate artifact, unmodified); ET-074/IR-121 (formal checksum evidence, unmodified, re-verified not re-derived); ET-072 (`desktop_app/shell/composition.py`'s `bootstrap_root_factory` branch, unmodified by this ET); ET-063 (windowed real-subprocess methodology, reused/adapted); `evidence/et-075/*` (this ET's own evidence, newly created).
