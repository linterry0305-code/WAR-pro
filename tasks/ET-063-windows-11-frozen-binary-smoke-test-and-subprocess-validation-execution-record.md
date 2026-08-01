# ET-063 - Windows 11 Frozen Binary Smoke Test and Subprocess Validation (Execution Record)

| Field | Value |
|---|---|
| Work Order | `tasks/ET-063-windows-11-frozen-binary-smoke-test-and-subprocess-validation-work-order.md` |
| Date | 2026-08-01 |
| Baseline | HEAD `53110e048b52c4bcfc0edf3d42a91606e8258117` (IR-077); see Work Order §2 for the full Repository Reconstruction Gate |
| Discharges | IR-075 Finding F-2 (real OS-subprocess launch of the frozen `.exe`, never before performed in this Repository); REQ-12213's named residual; REQ-12215 evidence |
| Does **not** discharge | Any release blocker beyond RB-1/RB-5's direct evidence; REQ-12214/12216/12217 remain not implemented; no checksum, security review, SBOM, signing, or Release Gate is claimed; Catalog/Matrix are not updated by this record (reserved for a future GOV cycle, per this Repository's own established discipline) |

## 1. Environment

| Field | Value |
|---|---|
| OS | Microsoft Windows 11 Home, Version `10.0.26200` (independently re-confirmed via `wmic os get Caption,Version` at execution time, not assumed from any prior session header) |
| Python | `3.14.2` (`tags/v3.14.2:df79316, Dec 5 2025`), `win32`, MSC v.1944 64-bit (AMD64) — the Repository's own `.venv` interpreter |
| PyInstaller | `6.21.0` — already present in `.venv` from ET-062; independently re-confirmed via `pip show pyinstaller`; **not** reinstalled, upgraded, or re-acquired by this ET |
| pytest | `9.1.1` |

## 2. Files changed

| File | Action |
|---|---|
| `tests/test_desktop_app_windows_smoke.py` | Created |
| `tasks/ET-063-...-work-order.md` | Created |
| `tasks/ET-063-...-execution-record.md` | Created (this file) |
| `tasks/IR-078-...md` | Created (see separate document) |

`git diff --name-only -- desktop_app desktop_app.spec war_pro pyproject.toml adr tasks/RCR-* spec/04-requirements-catalog.md spec/governance/traceability-matrix.md evidence decision committee reports` → empty, independently confirmed after every edit in this cycle. `tests/test_desktop_app_shell_validation_workflow.py` and every other pre-existing test file are byte-unmodified (confirmed by `git status --short` never listing them as `M`).

## 3. Smoke-test design and rationale

Full design rationale is recorded in the module's own docstring (`tests/test_desktop_app_windows_smoke.py`). Summary of the key judgment calls:

- **GUI-readiness evidence doubles as resource-resolution evidence.** `desktop_app.shell.composition.main()` composes `ApplicationServices` (which resolves the frozen `config/` directory through `ResourceLocator`) strictly before creating any `Tk` root or window (independently re-confirmed by direct reading, Work Order §4 item 3). A visible, OS-enumerable top-level window titled `"WAR Pro"`, owned by the exact subprocess PID this test launched, is therefore treated as structural proof that resolution already succeeded — without reading the child process's own memory.
- **Clean exit via the application's own, unmodified lifecycle.** No `root.protocol("WM_DELETE_WINDOW", ...)` override exists anywhere in `desktop_app/shell/main_window.py` or `desktop_app/shell/composition.py` (independently confirmed absent by direct reading, Work Order §4 item 6) — Tk's own default handler (`destroy()`) governs window close. A native `WM_CLOSE` message (`user32.PostMessageW`, addressed by window handle, never by screen coordinate) triggers exactly this pre-existing path.
- **Window identity, not screen scraping.** The window is located by `ctypes`/`user32.dll` `EnumWindows`, filtered by `GetWindowThreadProcessId` matching the exact subprocess PID and `GetWindowTextW` matching the literal title `"WAR Pro"` — no coordinate, no mouse event, no image-based matching anywhere in the module.
- **Kill is disclosed as cleanup only.** The `finally` block's `process.kill()` path is reached only after the pass-path assertions (window-appear, clean-exit-within-timeout, exit-code-zero, window-gone) have already failed via `pytest.fail`/`assert`. It is never treated as, or substituted for, clean-exit evidence — documented both in the module's own docstring and in this record.
- **Disclosed limitation.** This module cannot and does not read the child process's own `sys.frozen`/`sys._MEIPASS` values directly. Doing so would require adding a new, product-only diagnostic hook, which the governing instruction explicitly forbids absent a pre-existing legitimate seam — and Phase B (Work Order §4) found none exists. The evidence used instead is external: subprocess identity, on-disk bundle structure, GUI-lifecycle readiness (which structurally implies resolution succeeded), and a clean, zero-exit-code shutdown through the application's own existing close path.
- **Dedicated opt-in flag.** `ET063_RUN_WINDOWS_SMOKE_TEST` is a new, ET-063-only environment variable; it is never read or set by `tests/test_desktop_app_pyinstaller_packaging.py` (ET-062's own `ET062_RUN_PYINSTALLER_BUILD`), and neither flag activates the other module.

## 4. Real PyInstaller Build Evidence

| Field | Value |
|---|---|
| Build command | `<.venv python> -m PyInstaller <ROOT>/desktop_app.spec --noconfirm --clean --distpath <isolated>/dist --workpath <isolated>/build`, `cwd=<ROOT>`, `timeout=600` |
| Isolation | `tmp_path_factory.mktemp("et063-onedir-build")` — a fresh directory per test-module run, independently confirmed outside `ROOT` both by construction (pytest's own base temp directory, e.g. `C:\tmp\pytest-of-林豐穎\...`) and by this ET's own explicit `assert` in the fixture |
| Build output location (second, warm run, captured verbatim) | `C:\tmp\pytest-of-林豐穎\pytest-148\et063-onedir-build0\dist\WAR Pro` |
| Executable path (same run) | `C:\tmp\pytest-of-林豐穎\pytest-148\et063-onedir-build0\dist\WAR Pro\WAR Pro.exe` |
| Build result | `returncode == 0` on both executions of the opt-in suite (§8 below); bundle directory and `WAR Pro.exe` both confirmed present by `assert` inside the fixture itself |
| Packaged resource evidence (filesystem-level, external) | `test_the_onedir_bundle_contains_the_required_packaged_config_files` independently confirmed `_internal/config/{decision_weights.yaml, evidence_lifetime.yaml, extraction_rules.yaml, source_trust.yaml}` all present in the built bundle — **passed** |

## 5. Real Executable Subprocess Evidence

| Field | Value |
|---|---|
| Subprocess command | `subprocess.Popen([str(exe_path)], cwd=str(launch_cwd))` — the executable path invoked directly, no shell, no import of `desktop_app.shell`/`desktop_app.__main__` |
| Launch `cwd` (second run, captured verbatim) | `C:\tmp\pytest-of-林豐穎\pytest-148\et063-launch-cwd0` — independently asserted `not launch_cwd.is_relative_to(ROOT)` before launch |
| Subprocess PID (second run, captured verbatim) | `23656` |
| Timeouts | Window-appear `30.0s`; clean-exit `15.0s`; window-gone-after-exit `5.0s`; build `600s` |
| Process launched from source tree or Repository root? | **No** — `exe_path` resolves inside the isolated `tmp_path_factory` bundle directory; `cwd` is a separate, independent `tmp_path_factory` directory; neither is `ROOT` or any subdirectory of it |

## 6. GUI Readiness and Lifecycle Evidence

| Field | Value |
|---|---|
| Detection method | `ctypes`/`user32.dll`: `EnumWindows` filtered by `GetWindowThreadProcessId(hwnd) == subprocess.pid` and `GetWindowTextW(hwnd) == "WAR Pro"`; polled every `0.25s` up to the window-appear timeout |
| Window handle found (second run, captured verbatim) | `hwnd = 724110`, found well inside the 30s timeout on both runs |
| Exit mechanism | `user32.PostMessageW(hwnd, WM_CLOSE=0x0010, 0, 0)` — a native Windows close message addressed to the window's own handle, routed by Tk's own, unmodified `WM_DELETE_WINDOW` default handler (`destroy()`) |
| Exit wait | `process.wait(timeout=15.0)` — no `TimeoutExpired` raised on either run; the process exited **on its own** |
| Exit code (both runs) | `0` |
| Post-exit window check | `_find_window_by_pid(pid, "WAR Pro", timeout=5.0)` returned `None` on both runs — no window titled `"WAR Pro"` remained for that PID after exit |
| `finally`-block kill path invoked? | **No, on either run** — `process.poll()` was already non-`None` (process already exited) by the time the `finally` block executed; the kill/cleanup branch was never entered |

## 7. Frozen Resource Resolution Evidence

Two independent, non-invasive pieces of evidence, neither reading the child process's own memory:

1. **Structural (GUI-readiness-implies-resolution) argument** — see §3 above; independently re-verified this session by direct reading of `desktop_app/shell/composition.py`'s actual call ordering, not assumed.
2. **Filesystem-level (on-disk bundle structure)** — `test_the_onedir_bundle_contains_the_required_packaged_config_files` (§4 above) independently confirmed all four required `config/*.yaml` files physically present under `_internal/config/` in the real built bundle.

**Disclosed limitation, not a defect:** neither piece of evidence reads `sys.frozen`/`sys._MEIPASS` from inside the running frozen process. No legitimate, pre-existing observability seam for that was found in Phase B (Work Order §4 item 7), and none was added. This limitation is the same one IR-075 Finding F-2 named as this ET's own reason for existing, and it is now closed to the extent achievable without a new product hook — external, behavioral, on-disk, and lifecycle evidence, not internal state inspection.

## 8. Process and Artifact Cleanup Evidence

| Check | Result |
|---|---|
| `tasklist /FI "IMAGENAME eq WAR Pro.exe"` (run after the full opt-in test session) | No matching task — independently confirmed no lingering `WAR Pro.exe` process |
| `git status --short` (after both opt-in runs) | Exactly `?? tests/test_desktop_app_windows_smoke.py` (this ET's own new file) plus the pre-existing `?? wheelhouse/` — **no** `dist/`, `build/`, `.exe`, or any other generated artifact appears under the Repository root at any point |
| Build/launch directories | Both created exclusively via `tmp_path_factory` — pytest's own temp-directory lifecycle management, entirely outside `ROOT`; no manual cleanup step was required or performed by this ET |

## 9. Default Test Results

```
.venv\Scripts\python.exe -m pytest -q tests/test_desktop_app_windows_smoke.py -rs
```
Result: **2 skipped** — both cases skipped with the reason: *"ET-063 builds a real PyInstaller onedir bundle and launches it as its own OS process; opt in with ET063_RUN_WINDOWS_SMOKE_TEST=1..."* — clear and stable across repeated runs.

## 10. Opt-in Windows Smoke-Test Results

Two independent executions, both **passed**:

| Run | Command | Result | Notable timing |
|---|---|---|---|
| 1 (cold) | `ET063_RUN_WINDOWS_SMOKE_TEST=1 .venv\Scripts\python.exe -m pytest -q -v tests/test_desktop_app_windows_smoke.py` | **2 passed** | 40.49s (includes a cold PyInstaller build) |
| 2 (warm, `-s` for full diagnostic capture) | `ET063_RUN_WINDOWS_SMOKE_TEST=1 .venv\Scripts\python.exe -m pytest -q -s -v tests/test_desktop_app_windows_smoke.py` | **2 passed** | 17.48s |

Captured diagnostic output (run 2, verbatim):
```
[ET-063] bundle_dir=C:\tmp\pytest-of-林豐穎\pytest-148\et063-onedir-build0\dist\WAR Pro
[ET-063] exe_path=C:\tmp\pytest-of-林豐穎\pytest-148\et063-onedir-build0\dist\WAR Pro\WAR Pro.exe
[ET-063] launch_cwd=C:\tmp\pytest-of-林豐穎\pytest-148\et063-launch-cwd0
[ET-063] subprocess pid=23656
[ET-063] window handle found: hwnd=724110
[ET-063] sending WM_CLOSE (0x0010) to hwnd=724110
[ET-063] process exited on its own with exit_code=0
```

## 11. Full Regression / pip check / diff check

Re-run before and after this ET's own edits, in the pre-existing `.venv` — no package installed, upgraded, or removed:

| Check | Before this ET | After this ET (default, no opt-in) |
|---|---|---|
| `git status --short` | `?? wheelhouse/` | `?? tests/test_desktop_app_windows_smoke.py`, `?? wheelhouse/` |
| `.venv\Scripts\python.exe -m pip check` | `No broken requirements found.` | `No broken requirements found.` |
| `python -m pytest -q` (full regression) | 556 passed, **1 failed**, 5 skipped, 2 warnings | 556 passed, **1 failed**, **7 skipped**, 2 warnings |
| `git diff --check` | Clean, exit 0 | Clean, exit 0 |

**Reconciliation:** `+2` skipped = this ET's own two new, Windows-only, opt-in-gated cases, correctly skipped by default. `0` new failures. The one known failure's node ID and cause are unchanged (§12 below).

## 12. Known Catalog Version Guard Failure — Disposition

`tests/test_desktop_app_shell_validation_workflow.py::test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1` — byte-unmodified, not touched by this ET (Prohibited Files, Work Order §10). Fails for the same, already-disclosed, temporally-obsolete reason first recorded in GOV-013 Execution Record §8 (its own assertion that the Catalog `Version` field is still `1.14.0`, now `1.17.0`), carried through IR-073 (G-2), IR-075/IR-076 (H-1 lineage), and IR-077 (H-1, carried forward). **Not** remediated here — explicitly out of this ET's scope (Work Order §8), and explicitly forbidden from being bundled into this ET by the governing instruction.

## 13. Requirements Traceability

| Requirement | Before this ET | After this ET | Evidence |
|---|---|---|---|
| REQ-12215 | Not implemented | **Windows 11 smoke-test evidence now exists**: real onedir build, real OS-subprocess launch, GUI-readiness confirmed, clean exit with code 0, confirmed via §4–§10 above. This Execution Record does not itself edit the Catalog — that registration act is reserved for a future GOV cycle, per this Repository's own established discipline. | §4–§10 |
| REQ-12213 | Partially implemented; frozen binary end-to-end / real-subprocess residual explicitly open (IR-075 Finding F-2) | **Evidence now exists that discharges the specific gap F-2 named** — a real OS subprocess of the frozen `WAR Pro.exe` was launched, reached a working GUI state, and exited cleanly. This Execution Record supplies that engineering evidence only; it does **not** itself declare REQ-12213 satisfied, closed, or fully implemented, and it does not edit the Catalog or Matrix — whether this evidence is sufficient to advance REQ-12213's registered tier is a determination reserved for a future GOV cycle, exactly as ET-062's own evidence was for REQ-12212. | §5–§7, §10 |
| REQ-12212, REQ-12214, REQ-12216, REQ-12217, REQ-12218 | Unchanged | **Unchanged** — none touched, none claimed, no checksum/security/SBOM/signing/Release Gate evidence produced by this ET | — |

**No requirement is added, withdrawn, renumbered, or reworded. No Catalog or Matrix text is edited by this record. No release-readiness claim is made — RB-1..RB-11/RB-12 are not discharged by this record; this record only supplies the engineering evidence a future GOV cycle may cite for RB-1/RB-5.**

## 14. Acceptance Criteria Results

| # | Criterion | Result |
|---|---|---|
| 1 | Repository Reconstruction Gate passed | **Met** (Work Order §2) |
| 2 | ADR-0012/RCR-007 authority re-verified | **Met** (Work Order §3) |
| 3 | Real PyInstaller onedir build succeeded | **Met** (§4) |
| 4 | Real Windows executable launched by OS subprocess | **Met** (§5) |
| 5 | Test `cwd` is not the Repository root | **Met** (§5) |
| 6 | Executable does not depend on source-tree import or Repository path | **Met** (§4, §5 — isolated `tmp_path_factory` paths throughout) |
| 7 | Packaged resources resolved in frozen runtime | **Met** (§7, via structural + filesystem evidence) |
| 8 | GUI runtime reached an observable normal state | **Met** (§6 — window titled `"WAR Pro"` found for the exact PID) |
| 9 | Executable exited via existing legitimate lifecycle | **Met** (§6 — `WM_CLOSE` → Tk's unmodified default handler → `mainloop()` return → `EXIT_OK`) |
| 10 | Exit code `0` | **Met** (§6, both runs) |
| 11 | No lingering child process | **Met** (§8 — `tasklist` confirms none) |
| 12 | No Repository build/dist pollution | **Met** (§8) |
| 13 | Default full suite has no new failure | **Met** (§11) |
| 14 | Only allowed failure remains the stale Catalog version guard | **Met** (§12) |
| 15 | No production code modified | **Met** (§2 of this record; `desktop_app/**` absent from every diff) |
| 16 | `desktop_app.spec` not modified | **Met** |
| 17 | Catalog/Matrix/ADR/RCR/prior governance documents not modified | **Met** |
| 18 | Version-guard remediation not bundled | **Met** (§12) |
| 19 | ET-063 Work Order and Execution Record complete | **Met** (this document and its Work Order) |
| 20 | IR-078 explicitly same-session, not organization-independent | **Met** — see `tasks/IR-078-...md` |
| 21 | IR-078 finds no Defect, no blocking Condition | **Met** — see `tasks/IR-078-...md` §Findings |
| 22 | Commit boundary contains only the four Authorized Files | To be confirmed at commit time (§ commit-boundary check, post-commit) |

**All 21 criteria checkable prior to commit are Met. No criterion failed. ET-063 is eligible to be marked Completed once IR-078 (§20–§21) and the commit boundary (§22) are also confirmed.**

## 15. Observations, Limitations, Judgment Calls

1. **Disclosed limitation (not a defect):** this ET cannot and does not read the frozen process's own `sys.frozen`/`sys._MEIPASS` values directly — no legitimate seam exists for that without a new product-only hook, and none was added (Work Order §4 item 7). External, behavioral evidence (GUI-readiness-implies-resolution, on-disk bundle structure, clean lifecycle exit) is used instead, and is disclosed here as narrower than a hypothetical direct memory read would be.
2. **Judgment call — window title as identity anchor.** `"WAR Pro"` is used as a literal in the test module rather than imported from `desktop_app.shell.main_window.WINDOW_TITLE`, specifically so this module's only interaction with the product is external process/window observation, never a Python-level import of the Shell into the test's own process. This is a deliberate, disclosed choice, not an oversight; a future maintainer changing `WINDOW_TITLE` in production would need to update this literal too.
3. **Judgment call — single-process assumption.** Onedir builds (unlike onefile) are not expected to spawn a second bootloader/child process; this ET verifies only the one subprocess it launched (via `Popen.pid` and `tasklist` by image name), not a full process-tree enumeration, since `psutil` is not part of the ADR-0008/RCR-001 eight-package runtime closure and was not added. This is disclosed as the evidence boundary actually used, not silently assumed to be exhaustive.
4. **Observation — two runs, not a large sample.** The opt-in suite was executed twice in this session (§10), both passing with identical qualitative results (window found, clean exit, code 0) and no flakiness observed. This is disclosed as the actual sample size; a future reviewer may choose to run it further times for additional confidence, which this record does not preclude.
5. **No Stop Condition was triggered at any phase of this ET.** Both Phase A and Phase B gates passed on first evaluation; no production-code change was found necessary at any point.

## 16. Final status

```
Complete — same-session review (IR-078) performed; organization-independent review still recommended for a future session
```

## Traceability

ET-063 (this record); ET-063 Work Order (Authorized, unedited); IR-078 (`tasks/IR-078-...md`, same-session, explicitly not organization-independent); trigger: IR-075 Finding F-2, IR-077 §5; ADR-0012 (Accepted, unmodified since `05e5a76`) Phase K item 7, D7, D12; RCR-007 (Approved, unmodified since `05e5a76`) REQ-12213, REQ-12215; ET-062 (Closed, `fc8c47a4`, unmodified) — bundle-build precedent reused, not re-derived; IR-074, IR-075 (unmodified, sealed); GOV-014 (Closed, `a516372a`, unmodified); IR-076 (unmodified, sealed); GOV-015 (`64e5c34`, unmodified); IR-077 (`53110e0`, unmodified, sealed); DOC-004 v1.17.0 (**unmodified by this ET**); `spec/governance/traceability-matrix.md` (**unmodified by this ET**); GOV-016 (**not started, not authorized, out of scope**); Security/SBOM, Release Candidate, checksum publication (**not started, not authorized, out of scope**).
