# IR-079 — Organization-Independent Review of ET-063

## Windows 11 Frozen Binary Smoke Test and Subprocess Validation

| Field | Value |
|---|---|
| Status | **Approved with Observation** |
| Date | 2026-08-03 |
| Review type | **Organization-independent review.** A new, freshly-started session with no transcript continuity to ET-063's authoring/execution or to IR-078. No prior background agent's transcript, progress, exploration results, or Completion Summary was consulted or relied upon — see §0. |
| Object under review | ET-063 Work Order, ET-063 Execution Record, `tests/test_desktop_app_windows_smoke.py`, IR-078 |
| Supporting evidence treated as input, not authority | ADR-0012, RCR-007, `spec/04-requirements-catalog.md` (v1.17.0), `spec/governance/traceability-matrix.md` (GOV-008 section), `desktop_app/__main__.py`, `desktop_app/shell/composition.py`, `desktop_app/shell/main_window.py`, `desktop_app.spec` |

## 0. Independence Disclosure

| Question | Answer |
|---|---|
| Participated in ET-063 Work Order authoring? | **No.** |
| Participated in ET-063 Execution Record authoring? | **No.** |
| Participated in designing, writing, or modifying `tests/test_desktop_app_windows_smoke.py`? | **No.** |
| Participated in IR-078 authoring? | **No.** |
| Transcript continuity to ET-063 authoring/execution or IR-078 review? | **No.** This session was started fresh, explicitly instructed not to resume, read, or rely on any prior background agent's transcript, progress, exploration results, or Completion Summary — and did not. |
| Relies on any prior Claude Code session, background agent, summary, Completion Report, memory, or review conclusion? | **No.** This reviewer's own memory system contains no entry referencing this Repository, ET-063, or IR-078. Every finding below was independently re-derived from the Repository, Git commit objects, and this session's own command executions. |

**Verdict: organization-independent per this Repository's own established two-tier pattern (IR-074→IR-075, IR-071→IR-072, IR-076→IR-077, etc.). Proceeding.**

## 1. Repository Baseline — independently re-acquired

| Field | Value |
|---|---|
| Repository root | `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill` |
| Branch | `main` |
| HEAD (full SHA) | `9894068d38044ebb1c5b1e10f44880747f64fee9` |
| HEAD subject | `test(et-063): validate frozen Windows executable lifecycle` |
| HEAD parent | `53110e048b52c4bcfc0edf3d42a91606e8258117` — independently confirmed to be IR-077's own commit, subject `docs(ir-077): independently review GOV-015 registration` |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` |
| Ahead / behind | 31 ahead / 0 behind (31, not the Work Order's recorded 30-at-authoring figure, because ET-063's own commit itself is the 31st — expected, not a discrepancy) |
| Tags | `v0.1.0`, `v0.2.0` — no unexpected tag |
| `git status --short` (session start) | `?? wheelhouse/` only |
| `git diff --check` (session start) | Clean, exit 0 |
| Staged files | None |
| Unstaged tracked modifications | None |
| Untracked files | `wheelhouse/` (pip wheel cache, file timestamps 2026-07-22, predating ET-063 by 10 days — pre-existing repository infrastructure, not ET-063 or a prior-agent artifact) |
| Worktrees | One — the primary worktree only, no additional worktree |
| Stash | Empty |
| Prior background-agent leftovers (IR-079 draft, build/dist artifacts, extra commits, staged files) | **None found.** No `tasks/IR-079*` file existed before this session created one. No `dist/`, `build/`, or `.exe` under Repository root. No extra commit beyond HEAD. No worktree beyond the primary one. |

**No unattributable change found. No Stop Condition triggered. Proceeding.**

## 2. ET-063 Commit-Object Verification — independent

| Check | Result |
|---|---|
| `git show --stat 9894068d...` | 4 files changed, 762 insertions(+), 0 deletions — matches the Execution Record's own "Files changed" table exactly |
| `git diff-tree --no-commit-id --name-status -r` on the commit | `A tasks/ET-063-...-execution-record.md`, `A tasks/ET-063-...-work-order.md`, `A tasks/IR-078-...-review.md`, `A tests/test_desktop_app_windows_smoke.py` — **exactly** the four Authorized Files (Work Order §9), nothing else |
| Parent commit identity | `53110e0...` subject independently confirmed `docs(ir-077): independently review GOV-015 registration` — matches the Work Order's own "Baseline at authoring" claim |
| Work Order / Execution Record / production code / spec / test consistency | Consistent — see §5–§8 below |
| Does IR-078 correctly describe this commit object? | **Yes** — IR-078 §2/§3's `git status`/`git diff --name-only` scope claims independently re-run in this session (§4 below) and found accurate |
| Uncommitted-evidence dependency | **None** — every claim traced below is either re-derived from the committed files themselves or from this session's own fresh command execution, not from any working-tree state that predates or lacks a commit |

Commit contents were verified from the commit object itself (`git show`, `git diff-tree`), not inferred from the working tree.

## 3. Files Reviewed (this session, in full)

`tasks/ET-063-...-work-order.md`, `tasks/ET-063-...-execution-record.md`, `tasks/IR-078-...-review.md`, `tests/test_desktop_app_windows_smoke.py` (all 277 lines), `desktop_app/__main__.py`, `desktop_app/shell/composition.py`, `desktop_app/shell/main_window.py` (grep-verified for `WM_DELETE_WINDOW`/`protocol`/`mainloop`/`WINDOW_TITLE`), `desktop_app.spec`, `adr/ADR-0012-windows-desktop-mvp-architecture.md` (Phase K sequence), `tasks/RCR-007-windows-desktop-mvp-authorization.md` (REQ-12213/REQ-12215 text), `spec/04-requirements-catalog.md` (v1.17.0, REQ-12213/REQ-12215 and changelog rows 1.12.0–1.17.0).

## 4. Windows 11 Environment Evidence — independently re-confirmed

| Field | This session's own measurement | ET-063 Execution Record claim | Match |
|---|---|---|---|
| Caption | `Microsoft Windows 11 家用版` (Home edition) | Windows 11 Home | Yes |
| Version | `10.0.26200` | `10.0.26200` | Yes |
| Architecture | 64-bit | 64-bit (AMD64) | Yes |
| Python | `3.14.2`, `win32`, MSC v.1944 64-bit (AMD64) | identical | Yes |
| PyInstaller | `6.21.0` (pip show, not reinstalled) | `6.21.0` | Yes |
| pytest | `9.1.1` | `9.1.1` | Yes |

Measured via `Get-CimInstance Win32_OperatingSystem` and `pip show`, independently of any value stated in the Execution Record. Edition, version, build, and architecture are all present and consistent.

## 5. Default Test Result — independently re-run

```
.venv\Scripts\python.exe -m pytest -q tests/test_desktop_app_windows_smoke.py -rs
```
Result: **2 skipped**, both with the reason *"ET-063 builds a real PyInstaller onedir bundle and launches it as its own OS process; opt in with ET063_RUN_WINDOWS_SMOKE_TEST=1..."* — matches the Execution Record §9 claim exactly.

## 6. Full Regression Result — independently re-run

```
.venv\Scripts\python.exe -m pytest -q
```
Result: **556 passed, 1 failed, 7 skipped, 2 warnings** — matches both the Execution Record §11 and IR-078 §11 figures exactly. The one failure is `tests/test_desktop_app_shell_validation_workflow.py::test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1`, independently re-read: it asserts the stale literal `"| Version | 1.14.0 |"` against the now-`1.17.0` Catalog — the same pre-existing, disclosed, non-blocking failure carried since GOV-013, unrelated to ET-063 and not touched by it.

`pip check`: `No broken requirements found.` `git diff --check`: clean, exit 0. Both independently re-run.

## 7. Opt-in Smoke-Test Result — independently, actually executed (not skipped, not simulated)

Two full, independent executions performed in this session:

| Run | Command | Result | Wall time | Subprocess PID | Window handle | Exit code |
|---|---|---|---|---|---|---|
| 1 (cold, real build) | `ET063_RUN_WINDOWS_SMOKE_TEST=1 pytest -q -s -v tests/test_desktop_app_windows_smoke.py` | **2 passed** | 37.40s | 35056 | 394590 | 0 |
| 2 (warm, real build) | same | **2 passed** | 16.39s | 40732 | 1181006 | 0 |

Both runs produced fresh, real `WAR Pro.exe` onedir builds under `tmp_path_factory` directories (`C:\tmp\pytest-of-林豐穎\pytest-158\...`, `pytest-159\...`), launched the actual `.exe` as a genuine `subprocess.Popen` (never an import of `desktop_app.shell`/`desktop_app.__main__`), located the window by exact-PID match, sent a native `WM_CLOSE`, and observed the process exit on its own with code `0` before the `finally`-block kill path was ever reached (diagnostic logs show no kill message on either run). These PIDs/hwnds are new and distinct from the ones recorded in the Execution Record (23656/724110) and confirm this is a fresh, independent re-execution, not a citation of the prior evidence.

**No test was skipped, simulated, or assumed passing.**

## 8. Frozen Resource-Resolution Finding

Two independent evidence lines re-verified:

1. **Structural** — `desktop_app/shell/composition.py::main()` composes `ApplicationServices` (which resolves the config directory via `ResourceLocator`) strictly before `root_factory()`/`window_factory()` are called; independently re-read, confirmed true by the actual control flow (§3 files reviewed). A visible window titled `"WAR Pro"` cannot exist unless that resolution already succeeded.
2. **Filesystem** — `test_the_onedir_bundle_contains_the_required_packaged_config_files` passed on both of this session's own opt-in runs, and this session independently inspected `_internal/config/` on the surviving run-2 bundle: all four required `.yaml` files present.

**Disclosed, non-blocking limitation, independently reconfirmed as still true:** neither this ET nor this review reads the child process's own `sys.frozen`/`sys._MEIPASS` values directly — no legitimate seam exists for that without adding a new product-only diagnostic hook, and none was added. External, behavioral, and on-disk evidence is what actually exists; it is real and reproducible, but narrower than a hypothetical direct memory read.

## 9. Window-Identity / False-Positive Finding

`_find_window_by_pid` independently re-read line-by-line: it filters strictly on `GetWindowThreadProcessId(hwnd) == pid` **before** ever comparing the window title, and requires `IsWindowVisible(hwnd)` to be true. A coincidentally-titled unrelated window (a stale prior run, another Tkinter app, an unrelated process) cannot produce a false positive because the PID filter is evaluated first and is exact-match, not fuzzy. No screen coordinate, pixel color, or image comparison exists anywhere in the module. **False-positive risk is adequately controlled by test design.** The one disclosed, non-blocking maintenance risk (K-1, carried forward from IR-078 §6): the title is checked against the literal `"WAR Pro"` rather than the production `WINDOW_TITLE` constant, so a future rename of the window title without updating this literal would fail the test for a reason unrelated to the executable's actual health. This is a real, disclosed risk, not a defect in the evidence produced today.

## 10. Subprocess Lifecycle / WM_CLOSE / Exit-Code Finding

Subprocess PID and window owner PID are tied by construction (`GetWindowThreadProcessId(hwnd) == pid`, exact match, not inferred). `WM_CLOSE` (`user32.PostMessageW`) is sent to the exact `hwnd` found via that PID-filtered enumeration — independently confirmed addressed by handle, never by coordinate. `process.wait(timeout=15.0)` is called immediately after; on both of this session's own runs the process exited on its own well within timeout, exit code `0` obtained via `Popen.wait()`'s own return value (not inferred, not defaulted). The `finally`-block `process.kill()` path is gated behind `if process.poll() is None:`, which independently re-confirmed by control-flow reading can only be reached after the pass-path assertions have already failed — on both of this session's passing runs, that branch was structurally unreached (`kill` never printed, `poll()` was already non-`None`). **No defect found; exit code obtained and verified on both independent runs.**

## 11. Process-Tree / Residual-Process Finding

`tasklist /FI "IMAGENAME eq WAR Pro.exe"`, independently re-run by this session after both opt-in runs: no matching task. **No lingering process confirmed, independently.**

**New evidence this review adds, beyond what ET-063/IR-078 themselves produced:** ET-063's own Execution Record (§15 Observation 3) discloses that it checks only the one subprocess it launched (`Popen.pid` + `tasklist` by image name), not a full process-tree enumeration, since `psutil` is outside the ADR-0008/RCR-001 eight-package runtime closure. This review independently supplemented that boundary: a `WAR Pro.exe` instance was launched manually from the same onedir bundle type, and `Get-CimInstance Win32_Process -Filter "Name='WAR Pro.exe'"` / `-Filter "ParentProcessId=<pid>"` were used to check for any child or descendant process. **Result: exactly one process, no child process spawned** — this onedir build does not fork a second bootloader/child process, confirming (rather than merely assuming) the "single-process" judgment call ET-063 disclosed but did not itself verify by process-tree inspection. This strengthens, rather than undermines, the "no residual" claim.

## 12. Temporary-Artifact Cleanup Finding

`git status --short`, independently re-run after both of this session's own opt-in runs: exactly `?? wheelhouse/` (the pre-existing, unrelated wheel cache) — no `dist/`, `build/`, `.exe`, or any other generated artifact appears under Repository root at any point. Both build and launch directories were created exclusively via `tmp_path_factory`, entirely outside `ROOT`; cleanup is pytest's own temp-directory lifecycle, never a manual step that could touch a pre-existing file. **No risk of deleting existing files found** — the cleanup surface (subprocess kill on failure only, pytest's own tmp-dir teardown) never targets any path under Repository root.

## 13. REQ-12215 Finding — engineering evidence

**Sufficient, real, and independently reproduced.** A real onedir build, a real OS-subprocess launch, real GUI-readiness detection by exact-PID window match, a real `WM_CLOSE`-triggered clean exit at code `0`, and a confirmed absence of residual process — all independently reproduced twice in this session, with fresh PIDs/hwnds distinct from ET-063's own recorded evidence. This is engineering evidence for "launch, run, exit," matching REQ-12215's own wording.

## 14. REQ-12213 Finding — frozen-binary residual

The specific gap IR-075 Finding F-2 named (no test had ever launched the frozen `.exe` as its own OS subprocess and observed a full lifecycle) is now discharged by real, reproduced evidence. This review does **not** find that REQ-12213 as a whole is "satisfied, closed, or fully implemented" — nor does ET-063's own Execution Record or IR-078 claim that; both explicitly reserve that determination for a future GOV cycle. This review agrees that reservation is correct: engineering evidence for the named residual exists; broader release-verification (checksum, security scan, SBOM, signing) does not, and was correctly never claimed.

## 15. Catalog / Matrix Closure Boundary

`spec/04-requirements-catalog.md` (v1.17.0) and `spec/governance/traceability-matrix.md` (GOV-008 section) are **unmodified by ET-063** — independently confirmed both by the commit-object diff (§2 above) and by direct reading: REQ-12215 still reads "not implemented" and REQ-12213 still reads "partially implemented" with the same residual language predating ET-063. This is correct and disclosed, not a defect: ET-063's own Work Order (§8, Out of Scope) explicitly excludes any Catalog/Matrix update, reserving it for a future GOV-016 cycle, which independently confirmed (`git grep -n "GOV-016"`) does not yet exist anywhere in this Repository. **Formal governance closure of REQ-12213/REQ-12215 has not occurred and is correctly not claimed to have occurred.**

## 16. Release-Readiness Boundary

No release-readiness overclaim found. Neither the Work Order, the Execution Record, nor IR-078 claims checksum publication, security scan, SBOM, signing, or Release Gate satisfaction — all explicitly listed as Out of Scope (Work Order §8) and independently confirmed absent from the new files (`git grep -n "GOV-016\|Security scan\|SBOM\|Release Candidate"` returns no hit in the ET-063/IR-078 files, re-run by this session). The Catalog's own v1.17.0 text (independently read, §15 above) states v0.3.0 "remains not release-ready." **This review agrees: v0.3.0 is not release-ready, and ET-063 does not claim otherwise.**

## Findings

| ID | Severity | Type | Blocking | Summary |
|---|---|---|---|---|
| **K-1 (carried forward, independently re-examined)** | Low | Test-maintenance judgment call, disclosed | No | The smoke test anchors on the literal `"WAR Pro"` rather than importing `desktop_app.shell.main_window.WINDOW_TITLE`, by design (to keep the test's only interaction with the product external). A future window-title rename without updating this literal would fail the test for a reason unrelated to the executable's actual health. Independently re-verified as accurately disclosed in Execution Record §15 and IR-078 §6; not a defect. |
| **K-2 (carried forward, independently re-examined)** | Informational | Evidence-boundary disclosure | No | The frozen child process's own `sys.frozen`/`sys._MEIPASS` values are not read directly; external evidence (GUI-readiness, on-disk bundle structure, clean lifecycle exit) is used instead. Independently re-verified as accurate and as the actual evidence boundary used, not silently assumed broader. |
| **I-1 (new, this review, informational, strengthening)** | Informational | Test-coverage gap, independently supplemented | No | ET-063's own process-cleanup evidence checks only `tasklist` by image name, not a process-tree walk, disclosed as a boundary (ER §15 Observation 3). This review independently launched an instance of the same onedir bundle and confirmed via `Win32_Process`/`ParentProcessId` that no child/descendant process is spawned — the "single-process" assumption is empirically correct, not merely plausible. Recommend a future ET fold an in-test child-process check (e.g., via `Win32_Process` queried through `ctypes`/`wmi`, or `psutil` if the dependency closure is ever revisited) into the automated suite itself, so this evidence is captured by the test rather than by a reviewer's one-off manual check. |
| **H-1 (carried forward, not this review's finding)** | Informational | Test-suite hygiene | No | The Catalog version-guard test (`test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1`) remains the Repository's one disclosed, pre-existing, non-blocking baseline failure, unchanged by ET-063 and independently re-confirmed unchanged by this review (§6 above). |

No Defect and no finding rises to blocking.

## 17. Final ET-063 / IR-079 Decision

Determinations are kept separate, as required:

| Determination | Result |
|---|---|
| ET-063 implementation/execution status | **Complete** — real build, real subprocess, real GUI-lifecycle, real clean exit at code 0, independently reproduced twice more by this review with fresh evidence |
| Organization-independent review decision (this IR-079) | **Approved with Observation** |
| REQ-12215 engineering evidence | **Sufficient** — independently reproduced |
| REQ-12215 formal governance closure | **Not done** — Catalog still reads "not implemented"; reserved for a future GOV cycle |
| REQ-12213 frozen-binary residual (IR-075 F-2) evidence | **Discharged** — independently reproduced |
| REQ-12213 formal governance closure | **Not done** — Catalog still reads "partially implemented"; reserved for a future GOV cycle |
| Catalog / Matrix reconciliation | **Still required** — no GOV-016 or equivalent exists yet |
| Release readiness (v0.3.0) | **Not release-ready** — correctly not claimed otherwise by ET-063 |

**ET-063 is not treated as Approved merely because its own Execution Record marks it "Complete."** This review independently re-derived and independently re-executed the underlying evidence and found it accurate, real, and reproducible, with two low/informational disclosed judgment calls (K-1, K-2) and one new, strengthening, informational supplement (I-1) added by this review. No overclaim, no underclaim, no architecture drift (production files independently re-diffed against the commit's own baseline and found untouched), and no Prohibited File touched.

```
IR-079 Decision: Approved with Observation
```

## 18. Files Changed by This Session

| File | Action |
|---|---|
| `tasks/IR-079-organization-independent-review-of-et-063-windows-11-frozen-binary-smoke-test-and-subprocess-validation.md` | Created (this file) |

No other file was created, modified, staged, committed, pushed, or tagged by this session. No production code, existing test, ADR, RCR, Catalog, Matrix, ET-063 Work Order/Execution Record, or IR-078 was modified.

## 19. Final Git State

| Field | Value |
|---|---|
| Final HEAD | `9894068d38044ebb1c5b1e10f44880747f64fee9` (unchanged — this review created no commit) |
| Final branch | `main` |
| Final `git status --short` | `?? tasks/IR-079-organization-independent-review-of-et-063-windows-11-frozen-binary-smoke-test-and-subprocess-validation.md`, `?? wheelhouse/` |
| Staged files | None |
| Modified tracked files | None |
| Untracked files | The new IR-079 file (this session's only output) plus the pre-existing `wheelhouse/` |
| IR-079 created? | **Yes** |
| IR-079 path | `tasks/IR-079-organization-independent-review-of-et-063-windows-11-frozen-binary-smoke-test-and-subprocess-validation.md` |
| Any file other than IR-079 modified? | **No** |
| Staged? | **No** |
| Committed? | **No** |
| Pushed? | **No** |
| Tagged? | **No** |
| Temporary build artifacts cleaned | Both opt-in runs' `dist`/`build`/exe trees live under pytest's own `tmp_path_factory` base (`C:\tmp\pytest-of-林豐穎\pytest-15{7,8,9}\...`), outside `ROOT`; pytest's own temp-directory retention policy governs their lifecycle, not this review — none required or performed manual cleanup under Repository root because none was ever created there |
| Artifacts not cleaned / not appropriate to clean | The `pytest-of-林豐穎` base temp directories (outside `ROOT`, pytest-managed, not Repository state) and the pre-existing, unrelated `wheelhouse/` (left untouched, as its provenance predates and is unrelated to ET-063) |

## Traceability

IR-079 (this review — organization-independent); ET-063 (Work Order, Execution Record, both objects under review, commit `9894068d38044ebb1c5b1e10f44880747f64fee9`, unmodified by this review); IR-078 (`tasks/IR-078-...md`, same-session, explicitly not organization-independent — the review this IR-079 was commissioned to supply); trigger: IR-075 Finding F-2, IR-077 §5, ADR-0012 (Accepted) Phase K item 7 / D12, RCR-007 (Approved) REQ-12213/REQ-12215; ET-062 (Closed, `fc8c47a4`, unmodified) — bundle-build precedent this ET reused; DOC-004 v1.17.0 (**unmodified by ET-063 and by this review**); `spec/governance/traceability-matrix.md` (**unmodified by ET-063 and by this review**); GOV-016 (**not started, not authorized by this review**); Security/SBOM, Release Candidate (**not started, not authorized by this review**); a future GOV cycle (**recommended, not performed here**) to register this evidence's Catalog/Matrix-tier consequence, matching this Repository's own established two-tier discipline.
