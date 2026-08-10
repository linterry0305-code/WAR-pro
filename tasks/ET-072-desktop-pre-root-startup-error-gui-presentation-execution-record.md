# ET-072 - Desktop Pre-root Startup Error GUI Presentation (Execution Record)

| Field | Value |
|---|---|
| Status | **Complete — session-level review pending** |
| Date | 2026-08-10 |
| Work order | `tasks/ET-072-desktop-pre-root-startup-error-gui-presentation-work-order.md` |
| Review | `tasks/IR-116-...-review.md` — session-level only; this ET does not build or claim organization-independent review |
| Discharges | RB-12 (IR-060 O-10; ET-059) **further advanced, not discharged** — see §9 |
| Does **not** discharge | RB-1..RB-11; no rebuild, checksum, RR, or Catalog/Matrix action performed |

## 1. Repository baseline (verified before modification)

| Check | Observed | Result |
|---|---|---|
| Root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` | Match |
| Branch | `main` | Match |
| HEAD | `3b1b908f48ddd90701ff943fe8c7f303c07e2c97` | Match |
| Subject | `docs(ir-115): organization-independently review gov-026 rb-2 desktop shell/gui/entry-point/composition-root reconciliation disposition` | Match |
| `git status --short` | `?? wheelhouse/` only | Match |
| Local tags | `v0.1.0`, `v0.2.0` — no `v0.3.0` | Match |
| `origin/main` / `v0.2.0^{}` | both `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` | Match |
| Ahead / behind | 73 / 0 | Match |

No deviation from the Work Order's §1 baseline; no stop condition triggered before modification.

## 2. Authorization source

This ET's authorization is the same-session instruction that also authored, in order: repository reconstruction, RB-12 gap reconstruction, the Work Order (`tasks/ET-072-...-work-order.md`, authored `Authorized for execution` — not a two-phase Proposed/execute split, per the governing instruction's own framing of this session as directly authorized engineering remediation, not a separately-gated ET). This authorizing instruction is **not** a Repository-resident artifact — the same structural limitation recorded at every prior ET/GOV cycle (most recently IR-115 §2, IR-064 O-1 lineage).

## 3. Scope executed

Exactly Work Order §4–§10: `bootstrap_root_factory` added to `composition.main()`; pre-root failure branch now attempts a best-effort visible presentation via a temporary Tk root, then destroys it; existing-root failure branch (ET-059) and the success path (ET-058) are byte-for-byte structurally unchanged in their own conditional branches. `desktop_app/shell/main_window.py` was **not** modified — `create_root` and `show_error_dialog` are reused unchanged.

## 4. Files changed

| File | Action | Note |
|---|---|---|
| `desktop_app/shell/composition.py` | Modified | `main()` gained `bootstrap_root_factory: Callable[[], Any] = create_root`; the `except STARTUP_FAILURES` handler's `else` branch (root is `None`) now attempts bootstrap-root creation, `withdraw()` (best-effort), `visible_error_reporter`, and guaranteed `destroy()` in a `finally`, all inside a narrow `except Exception: pass` scoped to that presentation attempt only |
| `tests/test_desktop_app_shell_startup_errors.py` | Modified | `_FakeRoot` gained a `withdraw()`/`withdraw_calls` counter; 9 pre-existing pre-root-failure tests extended with an explicit fake `bootstrap_root_factory` (§9 of the Work Order); 8 new ET-072 focused tests added; module docstring extended |
| `tests/test_desktop_app_shell_validation_workflow.py` | Modified — **scope amendment, disclosed at Work Order §20** | `test_visible_error_reporter_is_not_called_before_a_root_exists` renamed to `test_visible_error_reporter_is_called_via_a_bootstrap_root_before_a_root_exists` and its body updated to assert the new (correct) behaviour; it was the one pre-existing test in the whole Repository whose assertion directly encoded the RB-12 gap this ET removes |
| `tasks/ET-072-...-work-order.md` | Unchanged content except §20 amendment, now committed | Authored this session |
| `tasks/ET-072-...-execution-record.md` | Created | This file |
| `tasks/IR-116-...-review.md` | Created | Session-level review |

**No** `desktop_app/shell/main_window.py`, `desktop_app/shell/run_controller.py`, `desktop_app/application/*`, `desktop_app/resource_locator.py`, `pyproject.toml`, Catalog, Matrix, ADR, RCR, or any other pre-existing ET/IR/GOV document was modified.

## 5. Bootstrap root design (as implemented)

```python
else:
    bootstrap_root: Any = None
    try:
        bootstrap_root = bootstrap_root_factory()
        try:
            bootstrap_root.withdraw()
        except Exception:
            pass
        visible_error_reporter(bootstrap_root, message)
    except Exception:
        pass
    finally:
        if bootstrap_root is not None:
            try:
                bootstrap_root.destroy()
            except Exception:
                pass
```

`bootstrap_root_factory` defaults to the same production `create_root` already used for `root_factory` — a plain `tk.Tk()` — but is a **separate** injectable parameter, not a reuse of `root_factory` itself, so a test can independently fail either seam without ambiguity about which call it targets (Work Order §5). No new module, no new abstraction, no second GUI framework.

## 6. Service-failure result (A)

`services_factory()` raising (e.g. `ResourceError`) is a pre-root failure: `root_factory()` is never reached, `root` stays `None`. `test_pre_root_service_failure_attempts_bootstrap_presentation` verifies: exactly one bootstrap root created, `visible_error_reporter` called once with that root and the exception's own message, `withdraw_calls == 1`, `destroy_calls == 1`, `mainloop_calls == 0`, exit code `EXIT_STARTUP_FAILED`, `stderr` reporter invoked with the same message.

## 7. Root-factory-failure result (B)

`root_factory()` raising is also a pre-root failure by the same `root is None` test. `test_root_factory_failure_attempts_bootstrap_presentation` verifies the bootstrap path fires here too. `test_root_factory_failure_with_failing_bootstrap_falls_back_to_stderr_only` verifies that when the bootstrap factory **itself** also raises, `visible_error_reporter` is never called, no exception propagates out of `main()`, `stderr` still fires exactly once, and the exit code is still `EXIT_STARTUP_FAILED` — a safe fallback, not a crash.

## 8. Visible-reporter-failure result (C)

`test_a_failing_visible_error_reporter_during_bootstrap_does_not_prevent_the_stderr_signal` verifies: the bootstrap root is still created and still destroyed even though the reporter itself raises; the exception is swallowed at the presentation boundary only; `stderr` still fires exactly once; exit code unchanged. `test_a_failing_bootstrap_root_destroy_does_not_prevent_the_stderr_signal` additionally verifies that a **cleanup** failure (`destroy()` itself raising) neither suppresses the visible-presentation attempt that already succeeded nor the unconditional `stderr` write, and does not convert the failure into `EXIT_OK`.

## 9. Cleanup result

Destroy is attempted in every case where a bootstrap root was actually obtained (§6–§8), and is skipped (not attempted, not an error) when `bootstrap_root_factory()` itself failed (§7's second test) — mirroring the pre-existing `root_factory`-failure pattern at the top level exactly. `withdraw()` is attempted, best-effort, immediately after creation so the temporary root does not sit as a visible blank window behind the dialog; its own failure (e.g. a fake without a `withdraw` method) does not block the presentation attempt.

## 10. Import inertness

No new import-time behaviour: `bootstrap_root_factory` is called only inside `main()`'s pre-root failure branch, never at import time, and the default is a function reference (`create_root`), never a call. The full pre-existing ET-058 import-inertness suite, unmodified and unaffected by this ET, continues to pass (see §12).

## 11. Fail-closed / stderr result

Every pre-root `STARTUP_FAILURES` member still returns `EXIT_STARTUP_FAILED`; `error_reporter` (`stderr`) fires unconditionally in every failure path exercised (§6–§8); the event loop is never entered on any failure path; no bootstrap-presentation outcome — success, failure, or cleanup failure — can change the exit code.

## 12. Success-path preservation

`test_successful_startup_does_not_invoke_bootstrap_root_factory` verifies `bootstrap_root_factory` is never called when startup succeeds, and `EXIT_OK` / one `mainloop()` call are unchanged. `test_window_construction_failure_does_not_invoke_bootstrap_root_factory` verifies the existing-root failure branch (ET-059) never calls `bootstrap_root_factory` either — that branch's own root/visible-reporter/destroy sequence is untouched.

## 13. Test-safety necessity (Work Order §9)

Nine pre-existing pre-root-failure tests in `tests/test_desktop_app_shell_startup_errors.py` were extended with an explicit fake `bootstrap_root_factory`. Before this ET, none of them exercised any GUI call in the pre-root branch (it did not exist); after this ET, the **default** combination (`bootstrap_root_factory=create_root`, `visible_error_reporter=show_error_dialog`) would construct a real `Tk()` root and show a real blocking `messagebox.showerror` dialog on this development machine's real Windows desktop — hanging test execution rather than merely failing. This was confirmed directly: an unpatched run of the full suite (§16) surfaced exactly one failure, in a test outside this ET's originally authorized files (`tests/test_desktop_app_shell_validation_workflow.py`), and inspecting its failure output showed a real `tkinter.Tk` object had been constructed. No test hung or produced an interactive dialog at any point in this session, because every pre-root-failure test — pre-existing or new — now supplies an explicit fake for this seam.

## 14. Scope amendment (Work Order §20)

`tests/test_desktop_app_shell_validation_workflow.py` was added to the authorized-file set during execution, restricted to one test: `test_visible_error_reporter_is_not_called_before_a_root_exists`, an ET-059-era test whose name and assertion directly encoded the RB-12 gap this ET closes. It is renamed to `test_visible_error_reporter_is_called_via_a_bootstrap_root_before_a_root_exists` and its body now asserts the new, correct behaviour, using the same fake-bootstrap pattern established in the primary test file. This is the **only** other file touched beyond the Work Order's original §7 list, and the only pre-existing test anywhere in the 557-test baseline whose outcome changed — for the reason this ET exists, not for an unrelated cause. The three neighbouring existing-root-branch tests in the same file section were re-verified, not modified.

## 15. Static boundary results

`git grep -n "PySide\|PyQt\|wxPython\|Kivy\|Electron\|WebView\|customtkinter" -- desktop_app pyproject.toml` → only the pre-existing `main_window.py` docstring lines; no new hit. `git diff --name-only -- spec adr "tasks/RCR-007*" pyproject.toml wheelhouse desktop_app/application desktop_app/resource_locator.py desktop_app/shell/run_controller.py` → empty. `git ls-files "*.spec" "build/*" "dist/*"` → empty (unchanged).

## 16. Focused test results (re-executed in this session)

| Suite | Result |
|---|---|
| `tests/test_desktop_app_shell_startup_errors.py` | **22 passed** (was 14; +8 new ET-072 tests) |

## 17. Full regression

First run (before the §14 scope amendment): **1 failed, 564 passed, 7 skipped, 2 warnings** — the single failure was `test_visible_error_reporter_is_not_called_before_a_root_exists`, addressed by §14. Second run, after the amendment: `.venv\Scripts\python.exe -m pytest -q -rs` → **565 passed, 7 skipped, 2 warnings** (557 baseline + 8 new ET-072 tests, by addition only; the one renamed test occupies the same slot the old one held, not an additional test). Skip count (7) and warning count (2) identical to the pre-ET-072 baseline — both pre-existing (opt-in PyInstaller/Windows-smoke skips, one symlink skip, two `jsonschema.RefResolver` deprecation warnings). `python -m pip check` → `No broken requirements found.`. `git diff --check` → exit 0 (only benign CRLF-normalization warnings, no conflict marker or whitespace error).

## 18. Release artifact staleness determination

The previously built ET-069 v0.3.0 frozen release-candidate artifact and its ET-070 checksum evidence **predate this production-code change** and must not be treated as representing the post-ET-072 source state for any future release/publication use. They remain valid historical snapshots of the source as it existed at their own build time; they become **stale** for future v0.3.0 release-candidate publication until a later, separately authorized release-artifact rebuild cycle reproduces them against current `HEAD`. Neither record is modified, deleted, or characterized as invalid by this Execution Record.

## 19. ET-069 / ET-070 boundary

Not touched, not rebuilt, not re-hashed. No `.spec`, `build/`, `dist/`, or checksum file was created, read, or modified by this ET (§15).

## 20. Other evidence freshness boundary

Requires later freshness determination, not performed here: the release artifact/checksum chain (rebuild required per §18); Windows packaged validation on a rebuilt artifact; SBOM/security evidence currency, only insofar as a future release process requires it. **Not** automatically reopened by this ET: RB-2 (GOV-026-disposed), RB-3 (GOV-025-disposed), RB-6, RB-7 (GOV-024-disposed), RB-8. Catalog and Matrix are unmodified and therefore, by the same structural pattern IR-064/GOV-012 already named once, now understate ET-072's advancement of RB-12 — an underclaim (safe direction), not fixed here, and not authorized here.

## 21. RB-12 state

**RB-12: further advanced, not discharged.** The window-construction-failure path has had a visible dialog since ET-059; the pre-root-failure path now has a best-effort visible dialog too, as of this ET. Source-level remediation alone does not satisfy the previously identified packaging-stage / windowed-binary verification concern (RR-002 §5; IR-064 §15 item 2): no PyInstaller build, no `--noconsole` binary, and no real display were exercised in this session to confirm the dialog actually renders in a packaged, console-less build. That verification remains a later, separately authorized packaging-stage concern.

## 22. Other RB state preservation

RB-1, RB-3 through RB-11 are unaffected and unmentioned in substance by this ET beyond citation; none is discharged, narrowed, or reinterpreted here. No Catalog or Matrix edit was made.

## 23. Final status

```
Complete — session-level review pending
```

Not Closed, and this ET does not build or claim an organization-independent review — per the governing instruction for this session, `IR-116` (below) is explicitly session-level only, and no further review is authorized or performed in this session.

**No push, no tag, no GitHub Release, no rebuild, no checksum regeneration, no RR/Catalog/Matrix edit. `wheelhouse/` untouched.**

## Traceability

ET-072 (this record); ET-072 Work Order (`Authorized for execution`, session-scoped, with a disclosed §20 scope amendment); IR-116 (session-level review, this session); RB-12 (IR-060 O-10 → ET-059 → IR-063 O-2 → IR-064 §7/§9/§15 item 2 → RR-002 §5, 2026-08-07, Standing → this ET, further advanced); ADR-0012 (Accepted, unmodified) D3/D9; RCR-007 (Approved, unmodified); ET-058 (`fd03b4e8`, startup boundary origin, unmodified in substance); ET-059 (`64e95472`, existing-root visible dialog, unmodified in substance); GOV-026/IR-115 (`3b1b908f`, most recent prior work, unrelated RB-2 disposition, baseline continuity only).
