# ET-063 - Windows 11 Frozen Binary Smoke Test and Subprocess Validation (Work Order)

## 1. Identifier and status

| Field | Value |
|---|---|
| Status | **Authorized** — this session's own detailed execution instruction (naming the exact In/Out-of-Scope lists, the exact Authorized/Prohibited files, the sixteen smoke-test constraints, and the twenty-two Acceptance Criteria) is the authorization source, not a Repository-resident artifact. This is the same structural disclosure IR-058/IR-060/IR-062/IR-064/IR-073/IR-075/IR-076/GOV-009 through GOV-015 all recorded for their own authorizing instructions, and matches ET-062's own Work Order precedent (Status: Authorized directly, not a two-step Propose/Authorize GOV cycle). |
| Date | 2026-08-01 |
| Identifier | **ET-063** — `git ls-files "tasks/ET-063*"` and `git ls-files "tasks/IR-078*"` and `git ls-files "tests/test_desktop_app_windows_smoke.py"` all returned no hit before this session's own files were created; all three identifiers independently confirmed unclaimed. |
| Governing process | ADR-0012 (Accepted) Phase K item 7 ("Windows Smoke Test"); RCR-007 (Approved) REQ-12213, REQ-12215 |
| Trigger | IR-075 Finding F-2 ("no test in this Repository has yet launched the frozen `WAR Pro.exe` as its own OS subprocess and observed its own, self-set `sys.frozen`/`sys._MEIPASS` values... deferred to the future Windows 11 Smoke Test"); IR-077 §5 (`ET-063 is eligible... REQ-12213's residual explicitly points to it`) |
| Precedent | ET-054 through ET-062 established this Repository's own build/validation ET pattern; this is the seventh implementation-type ET in the Desktop MVP chain and the first to require a real OS subprocess launch of the frozen binary rather than an in-process or monkeypatched simulation |
| Baseline at authoring | Root `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`; branch `main`; HEAD `53110e048b52c4bcfc0edf3d42a91606e8258117` (IR-077); parent `64e5c3480e68a2225934302391260f2bbb12a1d6` (GOV-015); ahead 30 / behind 0 vs `origin/main`; untracked: `wheelhouse/` only |
| Type | **Verification-type Work Order.** Adds one new test module and its own governance documents only. No production code, `desktop_app.spec`, existing test, ADR, RCR, Catalog, Matrix, or prior ET/IR/GOV document is modified. |

## 2. Phase A — Repository Reconstruction Gate (performed before any file was created)

Independently re-verified, not accepted from the governing instruction's own stated clues:

| Check | Observed | Expected | Result |
|---|---|---|---|
| Repository root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` | same | Match |
| Branch | `main` | `main` | Match |
| HEAD | `53110e048b52c4bcfc0edf3d42a91606e8258117` | IR-077 commit | **Match** |
| HEAD subject | `docs(ir-077): independently review GOV-015 registration` | same | Match |
| HEAD^ | `64e5c3480e68a2225934302391260f2bbb12a1d6` (GOV-015) | GOV-015 commit | **Match** |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` | same | Match |
| Ahead / behind | 30 / 0 | 30 / 0 | Match |
| `git status --short` (before this session's writes) | Exactly `?? wheelhouse/` | only `wheelhouse/` | **Match** |
| Tracked modifications | None | None | Match |
| Staged changes | None | None | Match |
| Tags | `v0.1.0`, `v0.2.0` only | no unexpected tag | Match |
| `git diff --check` | Clean, exit 0 | Clean | Match |
| `tasks/ET-063*`, `tasks/IR-078*`, `tests/test_desktop_app_windows_smoke.py` | None exist | Unclaimed | **Match** |

**No divergence found against any provided clue. No Stop Condition triggered. Proceeding to Phase A authority reconstruction.**

## 3. Phase A — Authority Reconstruction

Re-read in full this session: ADR-0012, RCR-007, the current Requirements Catalog (`spec/04-requirements-catalog.md`, v1.17.0), the current Traceability Matrix (GOV-008 section), ET-062 Work Order, ET-062 Execution Record, IR-074, IR-075, GOV-014 (Work Order, Execution Record, Closure Evidence), IR-076, GOV-015 (Work Order, Execution Record, Baseline Freeze Evidence), IR-077.

| Question | Independent finding |
|---|---|
| Does ADR-0012 name a "Windows Smoke Test" phase? | **Yes.** Consequences section, Phase K sequence, item 7: "...PyInstaller Packaging, **Windows Smoke Test**, Security and SBOM, Release Candidate and Publication." |
| Is REQ-12215 an approved, un-implemented requirement matching this scope? | **Yes.** RCR-007 verbatim: "The v0.3.0 release binary SHALL complete a Windows 11 smoke test (launch, run, exit) before release." Catalog v1.17.0 confirms REQ-12215 still **not implemented**. |
| Does REQ-12213 have an explicit, named residual pointing to this exact work? | **Yes.** IR-075 Finding F-2, independently re-read: "no test... has launched the frozen `WAR Pro.exe` as its own OS subprocess and observed its own, self-set `sys.frozen`/`sys._MEIPASS` values... explicitly assigned to the future Windows 11 Smoke Test (ADR-0012 D12/REQ-12215)." Catalog v1.17.0's REQ-12213 sentence, independently re-read, preserves this exact residual unchanged through GOV-014/GOV-015. |
| Does any prior document claim this work already done? | **No.** `git grep -n "subprocess"` across `tests/test_desktop_app_pyinstaller_packaging.py` and `tests/test_desktop_app_resource_locator.py` confirms neither launches the frozen `.exe` as an OS process — both simulate frozen state via `monkeypatch` on the host interpreter, independently confirmed by direct reading. |
| Is `ET-063` reserved or defined anywhere as a scope? | **No** — independently re-confirmed by `git grep -n "ET-063"`: every prior occurrence (11 files) is a negative disclaimer ("not authorized, not scoped, not derived, not started"); ADR-0012 Non-goals explicitly states it "does not create, rename, or reserve any `ET-0XX` execution ticket." The scope used here is derived from ADR-0012 Phase K item 7 + REQ-12213/REQ-12215 directly, not from any reservation of the number "063" itself — the number is this session's own sequential-numbering convention, applied only after confirming it is unclaimed (§2 above). |

**Verdict: Repository authority for this exact scope (Windows 11 Smoke Test / frozen-binary subprocess validation, closing REQ-12213's named residual and producing REQ-12215's evidence) is independently confirmed derivable. No Stop Condition triggered. Proceeding to Phase B.**

## 4. Phase B — Architecture Reconstruction

Re-read in full: `desktop_app/__main__.py`, `desktop_app/shell/composition.py`, `desktop_app/shell/main_window.py`, `desktop_app/resource_locator.py`, `desktop_app/shell/run_controller.py` (partial, for lifecycle-relevant sections), `desktop_app.spec`, `tests/test_desktop_app_pyinstaller_packaging.py`, `tests/test_desktop_app_pyinstaller_spec.py`, and `tests/test_desktop_app_resource_locator.py`'s frozen-simulation fixture (for contrast only).

| # | Item | Finding |
|---|---|---|
| 1 | Executable entry point | `desktop_app/__main__.py` — thin: `from desktop_app.shell import main; if __name__ == "__main__": raise SystemExit(main())`. No argument parsing, no second entry surface. |
| 2 | Composition root | `desktop_app.shell.composition.build_services()` — the single place `AnalysisService()`/`ExportService()` are constructed; called only from `composition.main()`, never at import time. |
| 3 | `MainWindow` lifecycle | `composition.main()`: `services_factory()` → `root_factory()` (creates `tk.Tk()`) → `window_factory(root, services)` (constructs `MainWindow`, which sets `root.title("WAR Pro")` and builds all widgets) → **only then**, outside the startup try/except, `window.start()` is called, which is exactly `self._root.mainloop()`. `main()` returns `EXIT_OK = 0` once `mainloop()` returns; `mainloop()` returns once the root is destroyed. |
| 4 | `ResourceLocator` frozen-mode resolution | `_frozen_base_candidates()` searches `sys._MEIPASS`, then the executable's own directory, then that directory's `_internal/` subdirectory (covering both PyInstaller 5.x and 6.x onedir layouts); `config_dir()` verifies all four required `config/*.yaml` files are present or raises `ResourceError`. Unmodified since ET-056; not touched by this ET. |
| 5 | PyInstaller onedir output structure | `desktop_app.spec`: `EXE(..., exclude_binaries=True)` + `COLLECT(...)`, name `"WAR Pro"`, `console=False`. Independently re-confirmed by this session's own real build: output is `<distpath>/WAR Pro/WAR Pro.exe` plus `<distpath>/WAR Pro/_internal/config/{decision_weights,evidence_lifetime,extraction_rules,source_trust}.yaml` and the rest of the PyInstaller-managed `_internal/` payload. |
| 6 | Does a legitimate, repeatable start/clean-exit path exist without modifying production behavior? | **Yes.** No `root.protocol("WM_DELETE_WINDOW", ...)` override exists anywhere in `main_window.py` or `composition.py` (independently confirmed absent by direct reading) — Tk's own, unmodified default handler (`destroy()`) governs window close. A native `WM_CLOSE` message delivered to the window's own handle (by handle, not by screen coordinate) triggers exactly this existing, already-shipping path — the same one a user's title-bar click or Alt+F4 would trigger. This requires **no** production code change. |
| 7 | Does an existing, non-invasive observability seam exist? | **Yes, indirectly, and no new hook is needed.** `composition.main()`'s own ordering (services composed strictly before any window exists) makes the window's mere appearance — externally observable via its OS-level title, with no code change — structural proof that `AnalysisService()`'s construction, and therefore `ResourceLocator().config_dir()`'s resolution, already succeeded. No direct read of the child process's `sys.frozen`/`sys._MEIPASS` is possible or attempted; this is disclosed as a limitation, not concealed. |
| 8 | What ET-062 already proved vs. left unproven | **Proved**: a real onedir build succeeds; the real, unmodified `ResourceLocator`, invoked in the *test's own hosting interpreter* with `sys.frozen`/`sys.executable` monkeypatched to point at the real bundle, resolves all four config files, byte-identical to source, CWD- and source-tree-independent (ET-062 §8, IR-075 §4). **Left unproven (IR-075 Finding F-2, this ET's own trigger)**: that the actual frozen `WAR Pro.exe`, run as its own OS process with no monkeypatch of any kind, reaches a working GUI state and exits cleanly through its own lifecycle. |

**Verdict: a legitimate, reproducible, non-UI-automation, non-kill clean-exit path exists, requires no production-code change, and no new diagnostic hook is needed. No Stop Condition triggered. Proceeding to build the smoke-test module.**

## 5. Objective

Launch the real ET-062 PyInstaller onedir bundle's `WAR Pro.exe` as a genuine OS subprocess (never an import of `desktop_app.shell`/`desktop_app.__main__`), from a working directory that is not the Repository root, and gather external, non-invasive evidence that: the executable identity is real; the process reaches a working GUI state (a visible, OS-enumerable top-level window titled `"WAR Pro"`, owned by that exact process ID); the packaged `config/*.yaml` resources are resolved inside the frozen bundle (via the window's existence, per composition ordering, and independently via on-disk bundle-structure inspection); the process is independent of the Repository source tree and of the Repository root as a working directory; and the process exits cleanly (exit code `0`) through its own existing, unmodified `WM_DELETE_WINDOW`/`mainloop()` lifecycle in response to a native `WM_CLOSE` message sent to its own window handle — never via `kill`/`terminate`, never via coordinate-based UI automation, and never via a host-interpreter monkeypatch of `sys.frozen`/`sys._MEIPASS`.

## 6. Primary Requirements

- **REQ-12215** — Windows 11 smoke-test evidence (launch, run, exit), currently not implemented.
- **REQ-12213** — closes its named residual (frozen binary end-to-end / real OS-subprocess validation, IR-075 Finding F-2); does not claim any advancement beyond that residual.

## 7. In Scope

1. A real PyInstaller onedir build, executed entirely inside a pytest `tmp_path_factory` directory (outside the Repository source tree).
2. Confirming the built `WAR Pro.exe` and its required bundled resources (`_internal/config/*.yaml`, all four) exist on disk.
3. Launching `WAR Pro.exe` as a real OS subprocess (`subprocess.Popen`, never an import of the entry point) from a working directory that is not the Repository root.
4. Polling for a visible, OS-level top-level window titled `"WAR Pro"` owned by that exact subprocess's PID (via `ctypes`/`user32.dll` `EnumWindows`/`GetWindowThreadProcessId`/`GetWindowTextW` — no screen coordinate, no mouse event, no image match).
5. Treating that window's appearance as GUI-readiness evidence and, by `composition.main`'s own construction-ordering, as resource-resolution evidence.
6. Additionally confirming packaged-resource presence by direct, external filesystem inspection of the built bundle (`_internal/config/*.yaml`).
7. Sending a native `WM_CLOSE` message (`user32.PostMessageW`) to the found window handle, and waiting (with an explicit timeout) for the process to exit on its own.
8. Asserting the process's own exit code is `0`.
9. Confirming no window titled `"WAR Pro"` remains for that PID after exit.
10. Confirming, via `finally`-block cleanup logic (disclosed as cleanup only, never as pass evidence), that no process is left running if the assertions above have already failed.
11. Confirming all build/dist/work artifacts are created only under pytest's own temporary-directory management and never under the Repository root.
12. One new, Windows-only, opt-in-gated test module: `tests/test_desktop_app_windows_smoke.py`.
13. This Work Order, its Execution Record.
14. A same-session supporting review, `tasks/IR-078-...md`, explicitly disclosing itself as **not** organization-independent.

## 8. Out of Scope

Security scan; SBOM; checksum publication; SmartScreen/unsigned-binary disclosure; Release Candidate; version bump; push; tag; GitHub Release; Catalog/Matrix update; GOV-016; Catalog version-guard remediation; Installer; code signing; any `war_pro/**` change; any new runtime dependency; any production-behavior change; any test-only product feature; manual/human testing in place of automated verification.

## 9. Authorized Files

- `tests/test_desktop_app_windows_smoke.py` (created)
- `tasks/ET-063-windows-11-frozen-binary-smoke-test-and-subprocess-validation-work-order.md` (this file)
- `tasks/ET-063-windows-11-frozen-binary-smoke-test-and-subprocess-validation-execution-record.md`
- `tasks/IR-078-et-063-windows-11-frozen-binary-smoke-test-and-subprocess-validation-review.md`

## 10. Prohibited Files

`desktop_app/**`; `desktop_app.spec`; `war_pro/**`; `pyproject.toml`; `requirements*`; `spec/04-requirements-catalog.md`; `spec/governance/traceability-matrix.md`; `adr/**`; `tasks/RCR-*`; every pre-existing ET/IR/GOV document; `tests/test_desktop_app_shell_validation_workflow.py`; every other pre-existing test file; `evidence/**`; `reports/**`; `decision/**`; `committee/**`; any GitHub workflow file; any release document. **None of these was found to require modification (§4 above); none was touched.**

## 11. Smoke-test design constraints (all sixteen, as instructed)

1. Windows-only (`pytest.mark.skipif(sys.platform != "win32", ...)`).
2. Default-skipped.
3. Opt-in via a dedicated environment variable, `ET063_RUN_WINDOWS_SMOKE_TEST`, distinct from ET-062's `ET062_RUN_PYINSTALLER_BUILD`.
4. Build/dist/work output entirely inside `tmp_path_factory` directories.
5. No pollution of the Repository root.
6. No dependency on any previously-left `build/`/`dist/`.
7. Uses the Repository's existing, unmodified `desktop_app.spec`.
8. Launches the real executable path as a subprocess.
9. Launch `cwd` is not the Repository root (explicitly asserted).
10. Explicit timeouts throughout (build 600s, window-appear 30s, clean-exit 15s, window-gone 5s).
11. Reliable child-process cleanup on timeout/failure/assertion error (`finally` block, `kill()` + bounded `wait()`).
12. Confirms no lingering window/process for that PID after the test.
13. Failure diagnostics included in every assertion message and via diagnostic `print()` statements, none of which emit any sensitive data (paths and PIDs only).
14. No UI-automation coordinate clicking.
15. No `kill`/`terminate` used as clean-exit evidence — the `finally`-block kill path is reached only after the pass-path assertions have already failed, and is documented as cleanup, not evidence.
16. No host-process monkeypatch of `sys.frozen`/`sys._MEIPASS` anywhere in this module — the real subprocess is the only source of exit/lifecycle evidence.

## 12. Validation commands

```
git status --short
git diff --check
.venv\Scripts\python.exe -m pip check
.venv\Scripts\python.exe -m pytest -q
.venv\Scripts\python.exe -m pytest -q tests/test_desktop_app_windows_smoke.py
$env:ET063_RUN_WINDOWS_SMOKE_TEST="1"; .venv\Scripts\python.exe -m pytest -q -s -v tests/test_desktop_app_windows_smoke.py; Remove-Item Env:ET063_RUN_WINDOWS_SMOKE_TEST
```

## 13. Definition of Done

1. Phase A and Phase B gates both passed and recorded (§2, §4).
2. Smoke-test module created exactly per §11's sixteen constraints.
3. Default `pytest -q tests/test_desktop_app_windows_smoke.py` skips both cases with a clear, stable reason and no opt-in flag set.
4. Full default regression shows no new failure beyond the pre-existing, disclosed Catalog version-guard failure.
5. Opt-in run performs a real build, a real subprocess launch, real GUI-readiness detection, a real `WM_CLOSE`-triggered clean exit with exit code `0`, and confirms no lingering window/process.
6. Execution Record discloses every command, path, PID, timeout, and result verbatim, plus all Observations/Limitations/Judgment Calls.
7. `tasks/IR-078-...md` created, explicitly disclosing itself as same-session and **not** organization-independent, and finding no Defect / no blocking Condition.
8. Exactly one local commit, containing only the four Authorized Files, subject `test(et-063): validate frozen Windows executable lifecycle`. No push, no tag, no Catalog/Matrix/ADR/RCR/production/`desktop_app.spec`/existing-test change.

## Traceability

ET-063 (this Work Order); trigger: IR-075 Finding F-2, IR-077 §5; ADR-0012 (Accepted) Phase K item 7, D7, D12; RCR-007 (Approved) REQ-12213, REQ-12215; ET-062 (Closed, `fc8c47a4`, unmodified) — the bundle-build precedent this ET reuses; IR-074, IR-075 (unmodified, sealed); GOV-014 (Closed, `a516372a`, unmodified); IR-076 (unmodified, sealed); GOV-015 (`64e5c34`, unmodified) — Baseline v2 Frozen, unmodified by this ET; IR-077 (`53110e0`, unmodified, sealed) — the review this ET's authority reconstruction re-verified; DOC-004 v1.17.0 (unmodified by this ET); `spec/governance/traceability-matrix.md` (unmodified by this ET); GOV-016 (**not started, not authorized by this ET**); Security/SBOM, Release Candidate (**not started, not authorized by this ET**).
