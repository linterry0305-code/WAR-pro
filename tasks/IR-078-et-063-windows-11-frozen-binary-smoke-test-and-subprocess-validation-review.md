# IR-078 — Review of ET-063

## Windows 11 Frozen Binary Smoke Test and Subprocess Validation (Session-Level Review)

| Field | Value |
|---|---|
| Status | **Approved with Observation — session-level review only** |
| Date | 2026-08-01 |
| Review type | **Session-level review. This review is same-session with ET-063's own authoring and execution, and is explicitly NOT organization-independent.** |
| Object under review | ET-063 Work Order, ET-063 Execution Record, `tests/test_desktop_app_windows_smoke.py` |
| Supporting evidence treated as input, not authority | ADR-0012, RCR-007, ET-062 Work Order/Execution Record, IR-074, IR-075, GOV-014, IR-076, GOV-015, IR-077, the Requirements Catalog (v1.17.0), the Traceability Matrix (GOV-008 section) |

## 0. Independence Disclosure — read this first

| Question | Answer |
|---|---|
| Was this review produced by the same session and agent instance that performed the Repository Reconstruction Gate, wrote ET-063's Work Order, designed and wrote the smoke-test module, executed the real builds and subprocess launches, and wrote the Execution Record? | **Yes.** |
| Is this an organization-independent review? | **No.** |
| Does this review claim to fulfil ET-063's or REQ-12213/REQ-12215's eventual organization-independent-review requirement? | **No. It explicitly does not, and cannot.** |
| Does this review have authority to close ET-063 at an organization-independent tier, or to edit the Requirements Catalog / Traceability Matrix? | **No.** |
| Is a further, future organization-independent review (a different session, no participation in this ET's authoring/execution) recommended? | **Yes**, matching this Repository's own established two-tier pattern (e.g. IR-074→IR-075, IR-071→IR-072) for every implementation-type ET before it. |

This is a same-session self-review: a structured, adversarial pass by the author over its own work, useful for catching mechanical errors and for making the work legible to a genuine independent reviewer, and worth nothing as independence evidence in its own right.

## 1. Work Order Authority — re-checked, not accepted at face value

- Independently re-read ADR-0012's Consequences section: Phase K item 7 is verbatim "Windows Smoke Test." Independently re-read RCR-007: REQ-12215 verbatim requires "a Windows 11 smoke test (launch, run, exit)... before release." Independently re-read the current Catalog (v1.17.0): REQ-12215 still reads "not implemented"; REQ-12213's text still explicitly names "binary-level end-to-end UI acceptance... not completed" as the residual. Independently re-read IR-075 Finding F-2 in full: it names exactly this gap and defers it to "the future Windows 11 Smoke Test."
- Independently re-ran `git grep -n "ET-063"`: every one of the 11 pre-existing hits is a negative disclaimer; none defines a scope. Independently re-ran `git grep -n "GOV-016"`: same finding, no formal requirement exists for it.
- **Verdict: authority for this exact scope is independently confirmed derivable from ADR-0012 + RCR-007 + IR-075's own named residual — not invented, not merely asserted by the Work Order's own text.**

## 2. Scope Boundary — re-checked

`git status --short` at this review's own point of execution shows exactly: `tasks/ET-063-...-work-order.md`, `tasks/ET-063-...-execution-record.md`, `tests/test_desktop_app_windows_smoke.py` (all untracked, pre-commit), plus the pre-existing `wheelhouse/`. This file (IR-078) is the fourth and last Authorized File. No fifth untracked file exists. **No scope creep found.**

## 3. Prohibited File Compliance — re-checked

`git diff --name-only -- desktop_app desktop_app.spec war_pro pyproject.toml adr "tasks/RCR-*" spec/04-requirements-catalog.md spec/governance/traceability-matrix.md evidence decision committee reports` independently re-run by this review: **empty.** `tests/test_desktop_app_shell_validation_workflow.py` and every other pre-existing test file remain absent from `git status --short`'s modified-file list (only `??` untracked-new entries appear, never `M`). **No Prohibited File was touched.**

## 4. Real Build Evidence — re-checked

Independently re-read the Execution Record §4 and the smoke-test module's own fixture code: the build command matches ET-062's own established `--distpath`/`--workpath`-outside-`tmp_path_factory` pattern exactly, adapted only in its isolation-directory name (`et063-onedir-build`, distinct from ET-062's `et062-onedir-build`). The captured `bundle_dir`/`exe_path` values are real, absolute, `tmp`-rooted paths, independently confirmed structurally outside `ROOT` (`C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`) by simple string inspection. **No defect found.**

## 5. Real Subprocess Evidence — re-checked

Independently re-read the module: `subprocess.Popen([str(exe_path)], cwd=str(launch_cwd))` — a direct executable-path invocation, no `shell=True`, no import of `desktop_app.shell` or `desktop_app.__main__` anywhere in this test module (independently confirmed by reading its full import list: only `os`, `subprocess`, `sys`, `time`, `pathlib.Path`, `typing.Optional`, `pytest`, and, Windows-only, `ctypes`/`ctypes.wintypes`). `launch_cwd` is asserted `not launch_cwd.is_relative_to(ROOT)` before the subprocess is even started — a hard, executable check, not a comment. **No defect found.**

## 6. GUI Lifecycle Evidence — re-checked, including the highest-risk judgment call

The window-finding routine (`_find_window_by_pid`) is independently re-read line by line: it filters strictly on `GetWindowThreadProcessId(hwnd) == pid` before ever comparing the title, so a coincidentally-titled unrelated window cannot produce a false positive. It calls `IsWindowVisible` before accepting a match, so a hidden or not-yet-mapped window cannot short-circuit the wait. No screen coordinate, pixel color, or image comparison appears anywhere in this routine or in the rest of the module.

**A skeptical reading, disclosed rather than resolved unilaterally, matching IR-074's own precedent for its highest-risk item:** this test asserts the window's title is the literal string `"WAR Pro"` rather than importing `desktop_app.shell.main_window.WINDOW_TITLE`. This is disclosed in the Execution Record §15 Observation 2 as a deliberate choice (to keep this module's only interaction with the product external), but it does carry a real, disclosed maintenance risk: if a future change renames the window title without also updating this literal, this smoke test would begin failing for a reason unrelated to the frozen executable's actual health, and a maintainer would need to know to check this specific literal. This review does not consider it a defect — the alternative (importing the Shell module into the test process) would blur the "external observation only" property the whole design relies on for its "no host-process evidence" claim — but flags it as the item a future organization-independent reviewer should weigh most carefully, exactly as IR-074 did for ET-062's own Build-Tool Governance judgment call.

## 7. Clean Exit Evidence — re-checked

Independently re-read the assertion sequence: `process.wait(timeout=CLEAN_EXIT_TIMEOUT_SECONDS)` is called *before* any exit-code assertion; a `TimeoutExpired` is caught and turned into an explicit `pytest.fail`, never silently absorbed. `exit_code == 0` is asserted only on the path where `wait()` returned normally. The `finally` block's `process.kill()` is gated behind `if process.poll() is None:` — independently confirmed this can only be `True` if the assertions above did **not** already return/raise, meaning the kill path is structurally unreachable on a passing run. Both captured runs in the Execution Record (§10) show `exit_code=0` printed **before** the `finally` block would even be evaluated, and the diagnostic log contains no kill-related message on either run. **No defect found; the "kill is cleanup only" claim is independently verified true by control-flow, not merely asserted.**

## 8. Resource Isolation — re-checked

Both `onedir_bundle` (build output) and `launch_cwd` (subprocess working directory) are independently confirmed to be separate `tmp_path_factory.mktemp(...)` directories, each with its own explicit `assert ... is_relative_to`/`not ... is_relative_to` check against `ROOT`. `ROOT` itself is derived once, at module level, as `Path(__file__).resolve().parents[1]` — the same derivation pattern ET-062's own packaging test uses, independently re-confirmed correct (resolves to the Repository root, not `tests/`). **No defect found.**

## 9. Process Cleanup — re-checked

Independently re-ran `tasklist /FI "IMAGENAME eq WAR Pro.exe"` myself, after both opt-in runs recorded in the Execution Record had already completed: no matching task. This is a fresh, independent execution by this review, not merely a citation of the Execution Record's own claim. **No lingering process confirmed absent, independently.**

## 10. Artifact Cleanup — re-checked

Independently ran `git status --short`: shows only this session's four new files plus the pre-existing `wheelhouse/`. No `dist/`, `build/`, `.exe`, `.spec` (other than the pre-existing, unmodified `desktop_app.spec`), or any other generated artifact appears anywhere under `ROOT`. **No Repository pollution found.**

## 11. Regression Results — re-checked

Independently re-ran the full default suite in this review's own pass:

| Check | Result |
|---|---|
| `python -m pytest -q` | **556 passed, 1 failed, 7 skipped, 2 warnings** |
| The one failure | Same node, same cause as every prior cycle in this chain (Catalog version-guard, §12 of the Execution Record) — independently re-confirmed unchanged |
| `.venv\Scripts\python.exe -m pip check` | `No broken requirements found.` |
| `git diff --check` | Clean, exit 0 |

**Matches the Execution Record's own figures exactly. No undisclosed discrepancy found.**

## 12. Requirement Traceability, Overclaim, and Underclaim

Independently re-read the Execution Record §13 table against the actual Catalog v1.17.0 text and against IR-075 Finding F-2's own wording:

- **No overclaim found.** After this review's own requested tightening (Execution Record §13, REQ-12213 row), the record states evidence was produced, explicitly declines to declare REQ-12213 "satisfied, closed, or fully implemented," and explicitly reserves any Catalog-tier advancement for a future GOV cycle — matching exactly the discipline ET-062's own Execution Record used for REQ-12212 (independently re-verified: ET-062 ER §16 used the identical "not claimed implemented/satisfied/closed" phrasing this record now mirrors).
- **No underclaim found.** The record does not understate what was actually demonstrated: a real subprocess, a real window, a real clean exit at code `0`, independently re-verified in §4–§10 above.
- **REQ-12214/12216/12217/12218/REQ-12212** independently confirmed untouched, unclaimed, unchanged — no checksum, security-review, SBOM, signing, or Release Gate claim appears anywhere in the new module or the Execution Record.

## 13. Architecture Drift Check

Independently re-diffed against Prohibited Files (§3 above) and independently re-read `desktop_app/__main__.py`, `desktop_app/shell/composition.py`, `desktop_app/shell/main_window.py`, and `desktop_app.spec` at this review's own point of execution: all four are byte-identical to their state at ET-063's own Phase A baseline (HEAD `53110e048b52c4bcfc0edf3d42a91606e8258117`). **No architecture drift found** — no new diagnostic hook, no new command-line flag, no second runtime path, no change to `MainWindow`'s construction or `mainloop()`/`WM_DELETE_WINDOW` handling.

## 14. Governance Gap Check

- The Execution Record correctly declines to edit the Requirements Catalog or Traceability Matrix, correctly disclosing that as a future GOV cycle's act (matching ET-062's own precedent, in turn validated by IR-075/IR-076/IR-077 for that cycle).
- No GOV-016, Security/SBOM, Release Candidate, or version-bump artifact was found started, scoped, or implied anywhere in the new files (independently searched: `git grep -n "GOV-016\|Security scan\|SBOM\|Release Candidate" -- tasks/ET-063-*.md tests/test_desktop_app_windows_smoke.py` returns no hit).
- **No Governance Gap found.**

## Findings

| ID | Severity | Type | Blocking | Summary |
|---|---|---|---|---|
| **K-1** | Low | Test-maintenance judgment call, disclosed | No | The smoke test anchors on the literal window-title string `"WAR Pro"` rather than importing the production `WINDOW_TITLE` constant, to keep the test's only interaction with the product external (process/window observation, never a Python import of the Shell). A future rename of the window title without a matching update to this literal would make this test fail for a reason unrelated to the executable's actual health. Disclosed in the Execution Record (§15 Observation 2) and re-examined here (§6); not a defect in this ET's own evidence, but the item a future organization-independent reviewer should weigh first — matching the role IR-074 assigned its own Build-Tool Governance disclosure for ET-062. |
| **K-2** | Informational | Evidence-boundary disclosure, carried by design | No | This ET cannot observe the frozen child process's own `sys.frozen`/`sys._MEIPASS` values directly; external evidence (GUI-readiness-implies-resolution, on-disk bundle structure, clean lifecycle exit) is used instead, as Phase B (Work Order §4) found no legitimate seam exists without adding a new product-only hook, which is out of scope. Disclosed, not concealed, and consistent with the governing instruction's own explicit preference for external evidence over adding new hooks. |
| **H-1 (carried forward, not this review's own finding)** | Informational | Test-suite hygiene | No | The Catalog version-guard test remains the Repository's one disclosed, pre-existing, non-blocking baseline failure, unchanged by this ET (§11 above; §12 of the Execution Record). |

No Defect, no Condition, and no finding rises to blocking. K-1 and K-2 are disclosed judgment calls / evidence-boundary notes, not correctness defects; H-1 is carried forward, not newly raised.

## Final Review Decision

```
ET-063: Approved with Observation — session-level only, NOT organization-independent.
```

**Basis.** Every substantive claim in ET-063's Work Order and Execution Record — the Repository Reconstruction Gate, the ADR-0012/RCR-007 authority derivation, the Phase A/Phase B findings (including the "no legitimate seam, no new hook" determination), the real build evidence, the real subprocess evidence, the GUI-lifecycle and clean-exit evidence, the resource-isolation and cleanup evidence, the regression figures, and the Requirements Traceability table — was independently re-derived in this same session by direct re-reading of the actual files, direct re-execution of `git status`/`git diff`/`pytest`/`pip check`/`tasklist`, and line-by-line re-reading of the new test module's control flow, and found accurate, with no overclaim and no underclaim. The two findings above (K-1, K-2) are disclosed, non-blocking judgment calls, consistent with this Repository's own established practice of surfacing rather than hiding the highest-risk item in a same-session review. **A future organization-independent review (a different session, no participation in ET-063's authoring or execution) is recommended before this evidence is cited in any Catalog/Matrix registration act**, matching this Repository's own two-tier precedent for every prior implementation-type ET.

## Acceptance Criteria 20–21 (from the governing instruction)

| # | Criterion | Result |
|---|---|---|
| 20 | IR-078 explicitly same-session, not organization-independent | **Met** — §0 above |
| 21 | IR-078 finds no Defect, no blocking Condition | **Met** — Findings table above |

## Files Created

- `tasks/IR-078-et-063-windows-11-frozen-binary-smoke-test-and-subprocess-validation-review.md` (this file)

## Explicit Non-Actions

| Non-action | Confirmed |
|---|---|
| Production code, `desktop_app.spec`, existing tests, ADR, RCR, Catalog, or Matrix modified | **No** |
| Catalog version-guard test remediated | **No** |
| GOV-016 started | **No** |
| Security/SBOM started | **No** |
| Push, tag, or release | **No** |
| A new PyInstaller build performed by this review | **No** — this review re-read the Execution Record's captured evidence and independently re-ran `tasklist`/`pytest`/`pip check`/`git status`/`git diff`, but did not re-run the opt-in smoke-test build itself (that would be a third execution beyond the two already recorded; this review's own re-verification is at the file/control-flow/regression level, disclosed as such, not a third build) |

## Traceability

IR-078 (this review — same-session, NOT organization-independent); ET-063 (Work Order, Execution Record, both treated as objects under review here), files not yet committed at the time of this review's own authoring; trigger: IR-075 Finding F-2, IR-077 §5; ADR-0012 (Accepted, unmodified since `05e5a76`); RCR-007 (Approved, unmodified since `05e5a76`); ET-062 (Closed, `fc8c47a4`, unmodified); IR-074, IR-075 (unmodified, sealed); GOV-014 (Closed, `a516372a`, unmodified); IR-076 (unmodified, sealed); GOV-015 (`64e5c34`, unmodified); IR-077 (`53110e0`, unmodified, sealed); DOC-004 v1.17.0 (**unmodified**); `spec/governance/traceability-matrix.md` (**unmodified**); GOV-016, Security/SBOM, Release Candidate (**not started, not authorized, out of scope**); a future organization-independent review of ET-063 (**recommended, not performed here**).
