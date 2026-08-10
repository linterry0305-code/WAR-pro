# IR-116 - ET-072 Desktop Pre-root Startup Error GUI Presentation Session-Level Review

| Field | Value |
|---|---|
| Status | **Approved with Observation** |
| Date | 2026-08-10 |
| Scope | Review of ET-072: the Work Order, the Execution Record, the working-tree diff, and re-executed tests |
| Review independence | **Session-level review only.** Produced in the same working session, by the same agent, that authored the ET-072 Work Order and performed its execution. This document does not claim organization independence, and none was requested for this session |

## Independence limitation — read before relying on this review

```
Session-level review only
```

Per this Repository's established precedent (IR-055→IR-056, IR-059→IR-060, IR-063→IR-064, IR-114→IR-115), a further organization-independent review would ordinarily be required before ET-072 could be recorded `Closed`. **This session was explicitly instructed not to create an organization-independent review.** ET-072's status therefore remains `Complete — session-level review pending` and is **not** advanced to `Closed` by this document. No successor IR identifier is claimed or reserved by this review.

## 1. Baseline

Re-verified: root, branch `main`, HEAD at execution start `3b1b908f48ddd90701ff943fe8c7f303c07e2c97`, subject `docs(ir-115): ...`, working tree `?? wheelhouse/` only, `v0.2.0^{}`/`origin/main` both `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`, ahead 73/behind 0, no `v0.3.0` tag anywhere. **All match** the Work Order's §1.

## 2. Authorization

| Check | Result |
|---|---|
| Work Order identifies the exact RB-12 gap from source, not from the prompt's paraphrase | **Pass** — §2 traces the gap directly to `composition.py`'s `if root is not None:` gate and to RR-002 §5's current, re-read wording |
| ET-072/IR-116 unclaimed at authoring | **Pass** — `git ls-files "tasks/ET-072*" "tasks/IR-116*"` both empty before this work began |
| Authorization source disclosed, not self-claimed as Repository-verifiable | **Pass** — Execution Record §2 names the session instruction and states plainly it is not a tracked artifact |

## 3. Commit-scope verification (pre-commit, against the working diff)

`git status --short` before staging: `M desktop_app/shell/composition.py`, `M tests/test_desktop_app_shell_startup_errors.py`, `M tests/test_desktop_app_shell_validation_workflow.py`, `?? tasks/ET-072-...-work-order.md`, `?? tasks/ET-072-...-execution-record.md`, `?? tasks/IR-116-...-review.md` (this file), `?? wheelhouse/` (pre-existing, untouched).

| Exclusion | Verification | Result |
|---|---|---|
| No Catalog/Matrix edit | `git diff --name-only -- spec` → empty | Pass |
| No ADR/RCR edit | `git diff --name-only -- adr "tasks/RCR-007*"` → empty | Pass |
| No `AnalysisService`/`ExportService`/`ResourceLocator`/`run_controller.py` edit | `git diff --name-only -- desktop_app/application desktop_app/resource_locator.py desktop_app/shell/run_controller.py` → empty | Pass |
| No `main_window.py` edit | `git diff --name-only -- desktop_app/shell/main_window.py` → empty | Pass |
| No `pyproject.toml` edit | `git diff --name-only -- pyproject.toml` → empty | Pass |
| No packaging artifact | `git ls-files "*.spec" "build/*" "dist/*"` → empty | Pass |
| No pre-existing ET/IR/GOV document edited | `git diff --name-only -- tasks` shows only the two new ET-072 paths and this new IR-116 path | Pass |
| `wheelhouse/` | remains `??`, not staged | Pass |

## 4. Work Order compliance

§4–§13 (architecture decision, bootstrap design, Tkinter-only, authorized files, cleanup semantics, import inertness, fail-closed semantics, API compatibility) each independently re-checked against the actual diff, not accepted from the Execution Record's prose alone. The one departure from the Work Order's original §7 file list — adding `tests/test_desktop_app_shell_validation_workflow.py` — is itself documented as a Work Order amendment at §20, written *before* the file was touched, and is confirmed to touch exactly one pre-existing test. **Pass.**

## 5. Architecture re-derivation

Read `desktop_app/shell/composition.py`'s new `else` branch directly: `bootstrap_root_factory()` is called only when `root is None` at the point of failure; `root_factory`'s own default and `bootstrap_root_factory`'s own default are both `create_root`, but are two independently injectable parameters, confirmed by their distinct entries in `inspect.signature(composition.main).parameters`. The `if root is not None:` branch (ET-059) is textually unchanged. No second GUI toolkit, no new module, no new abstraction beyond one parameter and one branch. **Pass.**

## 6. Bootstrap presentation behaviour, re-verified independently

Re-executed directly (not merely re-read from the Execution Record):

- Pre-root service failure (`services_factory` raises): bootstrap root created, `withdraw()` attempted, `visible_error_reporter` called once with that root, root destroyed, `stderr` fired, exit code `EXIT_STARTUP_FAILED`, `mainloop()` never called. Matches `test_pre_root_service_failure_attempts_bootstrap_presentation`, re-run and passing.
- Pre-root `root_factory` failure: same bootstrap path fires. Matches `test_root_factory_failure_attempts_bootstrap_presentation`, re-run and passing.
- Bootstrap factory itself also failing: no exception escapes `main()`, `visible_error_reporter` never called, `stderr` still fires exactly once, exit code unchanged. Matches `test_root_factory_failure_with_failing_bootstrap_falls_back_to_stderr_only`, re-run and passing.
- Visible-reporter failure on a successfully bootstrapped root: swallowed at the presentation boundary only; root still destroyed; `stderr` still fires. Matches `test_a_failing_visible_error_reporter_during_bootstrap_does_not_prevent_the_stderr_signal`, re-run and passing.
- Bootstrap-root `destroy()` itself failing: does not suppress the already-delivered visible presentation or the `stderr` signal, and does not change the exit code. Matches `test_a_failing_bootstrap_root_destroy_does_not_prevent_the_stderr_signal`, re-run and passing.
- Existing-root failure (ET-059) and the success path (ET-058): `bootstrap_root_factory` confirmed never invoked in either, by direct assertion. Matches `test_window_construction_failure_does_not_invoke_bootstrap_root_factory` and `test_successful_startup_does_not_invoke_bootstrap_root_factory`, both re-run and passing.

**Pass — every claim in Execution Record §6–§12 independently reproduced, not merely trusted.**

## 7. The one changed pre-existing test

Independently confirmed by direct read: `tests/test_desktop_app_shell_validation_workflow.py`'s renamed test's *old* body asserted `visible_calls == []` for a pre-root failure — a direct, named lock-in of the exact gap ET-072 exists to close. Its replacement asserts the opposite, using the same fake-bootstrap pattern as the primary test file, and is not weaker in any respect (it still asserts destroy count, call count, and the exact object identity of the bootstrap root). No other assertion in that file was touched; the three neighbouring existing-root-branch tests were re-run unmodified and still pass. **This is the correct disposition of the one pre-existing test whose outcome had to change, not a scope violation.**

## 8. Test-hang risk, independently assessed

This reviewer independently confirms the risk the Execution Record names at §13 is real and was correctly mitigated: the default parameter combination introduced by this ET (`bootstrap_root_factory=create_root`, `visible_error_reporter=show_error_dialog`) would, if exercised on a real display without an injected fake, construct a real `Tk()` root and invoke a real blocking `messagebox.showerror`. Every pre-root-failure test in the two touched test files — pre-existing or new — now supplies an explicit fake for `bootstrap_root_factory`. `git grep -n "composition.main(" -A 4 -- tests` was independently re-read in full for both files; no remaining pre-root-failure call site was found relying on the unfaked default.

## 9. Regression evidence

Re-executed independently in this session, not copied from the Execution Record:

| Suite | Recorded | Re-executed |
|---|---|---|
| `test_desktop_app_shell_startup_errors.py` | 22 passed | **22 passed** |
| Full regression | 565 passed, 7 skipped, 2 warnings | **565 passed, 7 skipped, 2 warnings** |
| `pip check` | clean | **`No broken requirements found.`** |
| `git diff --check` | exit 0 | **exit 0** (benign CRLF warnings only) |

The +8 over the 557 baseline is fully explained by the 8 new ET-072 tests in the primary file; the one renamed test in the second file occupies its pre-existing slot, not an additional one. Skip count (7) and warning count (2) are identical to the pre-ET-072 baseline. **Pass.**

## 10. Static boundary

Independently re-run: no new GUI-toolkit import; no forbidden-file diff (§3); `git ls-files "*.spec" "build/*" "dist/*"` empty. **Pass.**

## 11. Import inertness / fail-closed / stderr

Re-confirmed by direct source read: `bootstrap_root_factory` is referenced only inside `main()`'s failure branch; the default is a bare function reference. `error_reporter` is called unconditionally after the `if/else` block in every failure case, independent of any bootstrap-presentation outcome. **Pass.**

## 12. Release-evidence and RB-12 state accuracy

Cross-checked Execution Record §18–§22 against ET-069/ET-070's own file existence (unchanged, untouched — `git diff --name-only` confirms no path under either record was modified) and against RR-002 §5's current RB-12 wording (re-read directly, quoted accurately in the Work Order §2). The Execution Record's "further advanced, not discharged" framing is the correct one: no PyInstaller build, no `--noconsole` binary, and no real display were exercised this session, so the packaging-stage verification concern RR-002/IR-064 already identified remains genuinely open. **No overclaim found anywhere in ET-072's own documents.**

## 13. Findings

**Blocking findings:** None. **Defects:** None. **Conditions:** None.

**Non-blocking observations:**

| ID | Observation |
|---|---|
| **O-1** | **Session-level only.** This review does not discharge the organization-independence requirement this Repository's own precedent would otherwise call for; per this session's explicit instruction, no such review is created here, and ET-072 stays `Complete — session-level review pending` |
| **O-2** | **No literal packaged-binary or real-display verification was performed** for the pre-root bootstrap dialog — a deliberate, disclosed choice (Execution Record §13, §21) to avoid the exact real-dialog hang risk this ET's own tests were built to guard against. A future packaging-stage ET should verify the bootstrap dialog actually renders in a `--noconsole` PyInstaller build, which is the only way RB-12 can move from "advanced" to "discharged" |
| **O-3** | **Catalog/Matrix now understate RB-12's advancement**, the same structural, safe-direction (underclaim) staleness pattern already named once by IR-064 §9 after ET-059. Not reconciled here; not authorized here — a future GOV item's work |

## 14. Decision

```
Approved with Observation
```

ET-072 implemented exactly its authorized scope, with one disclosed, minimal, necessary scope amendment (§7 here, §20 of the Work Order). No architecture drift, no forbidden-file touch, no requirement or RB overclaim, no import-inertness or fail-closed regression, no test-hang risk left unmitigated. Full regression is 565 passed / 7 skipped / 2 pre-existing warnings, with every pre-existing test's outcome unchanged except the one whose change is this ET's own stated purpose.

| Assessment | Verdict |
|---|---|
| Authorization compliance | Pass |
| Scope confinement (with disclosed amendment) | Pass |
| Tkinter boundary | Pass |
| Bootstrap-root design and behaviour | Pass |
| Cleanup semantics | Pass |
| Import inertness | Pass |
| Fail-closed / stderr | Pass |
| Success-path preservation | Pass |
| Existing-root-path preservation | Pass |
| Test-hang risk mitigation | Pass |
| Regression counts | Pass |
| Static guards | Pass |
| Release-evidence staleness disclosure | Pass |
| RB-12 state accuracy | Pass |
| No rebuild / no push / no tag / no Release | Pass |
| Organization-independent review | **Not satisfied — see O-1, by explicit session instruction** |

## 15. Status statements

| Item | Status |
|---|---|
| ET-072 | **Complete — session-level review pending.** Not Closed |
| RB-12 | **Standing, further advanced** — pre-root path now has a best-effort visible dialog; packaging-stage verification still outstanding |
| RB-1..RB-11 | Unaffected, unchanged by this ET |
| ET-069 / ET-070 evidence | **Stale for future v0.3.0 publication**, unmodified, not invalidated |
| Push / Tag / GitHub Release | Not performed, not ready |

## Traceability

IR-116 (this review, **session-level, not organizationally independent, by explicit session instruction**); ET-072 Work Order (`Authorized for execution`, with §20 scope amendment) and ET-072 Execution Record (`Complete — session-level review pending`), both treated as objects under review; RB-12 (IR-060 O-10 → ET-059 → IR-063/IR-064 → RR-002 §5 → this ET, further advanced); ET-058 (`fd03b4e8`) and ET-059 (`64e95472`), both unmodified in substance; GOV-026/IR-115 (`3b1b908f`), baseline continuity only.
