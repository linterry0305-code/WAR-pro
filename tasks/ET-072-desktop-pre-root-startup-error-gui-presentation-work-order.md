# ET-072 - Desktop Pre-root Startup Error GUI Presentation (Work Order)

## 1. Identifier and status

| Field | Value |
|---|---|
| Status | **Authorized for execution.** This ET is engineering remediation for RB-12's remaining gap, executed within the same session that authored it, per explicit session-level instruction. It is not a discharge, rebuild, or release action |
| Date | 2026-08-10 |
| Identifier | **ET-072** — `git ls-files "tasks/ET-072*"` empty at authoring time; highest pre-existing ET is ET-071 |
| Next review identifier | **IR-116** (session-level) — `git ls-files "tasks/IR-116*"` empty at authoring time; highest pre-existing IR is IR-115 |
| Baseline at authoring | Root `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`; branch `main`; HEAD `3b1b908f48ddd90701ff943fe8c7f303c07e2c97`; Subject `docs(ir-115): organization-independently review gov-026 rb-2 desktop shell/gui/entry-point/composition-root reconciliation disposition`; `git status --short` = `?? wheelhouse/` only; local tags `v0.1.0`, `v0.2.0` (no `v0.3.0`); `origin/main` = `v0.2.0^{}` = `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`; ahead 73 / behind 0; no tag at HEAD |

## 2. Exact RB-12 gap (reconstructed from source, not assumed)

`desktop_app/shell/composition.py`'s `main()` currently gates `visible_error_reporter` behind `if root is not None:` — a visible dialog is attempted only for a **window-construction failure** (root already exists). A **pre-root failure** (`services_factory()` or `root_factory()` itself raising) leaves `root is None`, so the `else` branch never existed: only `error_reporter` (`stderr`) fires. Confirmed unchanged since ET-059 (IR-060 O-10; IR-063 O-2; IR-064 §7; RR-002 §5 row RB-12, 2026-08-07: *"Standing, partially advanced only ... a pre-root failure remains `stderr`-only"*). In a console-less (`--noconsole`) packaged build this is invisible to the end user. This ET closes that specific gap at source level only.

## 3. Objective

Add a best-effort, GUI-visible presentation for a **pre-root** fatal startup failure, layered on top of the existing, unconditional `stderr` signal — without weakening fail-closed semantics, without touching the existing-root failure path (already visible since ET-059), and without any packaging/release action.

## 4. Architecture decision

Extend `composition.main()`'s existing pattern rather than introduce a new module:

- **Existing-root failure** (`root is not None`): unchanged — `visible_error_reporter(root, message)` on the existing root, then `root.destroy()`, then unconditional `error_reporter(message)`.
- **Pre-root failure** (`root is None`): attempt a temporary/bootstrap Tk root via a new injectable `bootstrap_root_factory`, call the existing `visible_error_reporter` with that temporary root, destroy the temporary root, then the same unconditional `error_reporter(message)`. Any failure in obtaining, presenting through, or destroying the bootstrap root is swallowed at that boundary only.

No new failure taxonomy: any pre-root `STARTUP_FAILURES` member (`ResourceError`, `ValueError`, `OSError`, `TclError`) is handled identically — one bootstrap-presentation attempt, unconditional `stderr` fallback. Service-failure and root/Tk-failure causes are not special-cased.

## 5. Bootstrap root factory design

`bootstrap_root_factory: Callable[[], Any] = create_root`, injected as a new keyword-only parameter of `composition.main`, defaulting to the same production `create_root` (`tk.Tk()`) already used for `root_factory`. A **separate** parameter, not a reuse of `root_factory` itself: the two seams answer different questions in different branches (the real window's root vs. a disposable dialog host) and a shared seam would make a test injecting a failing double ambiguous about which call it targets. Backward-compatible: existing callers of `main(...)` and `desktop_app.__main__` require no new argument. No root is created at import time; no global Tk state is introduced; no second GUI framework.

## 6. Tkinter-only constraint

No new GUI framework, no `ctypes` Win32 `MessageBox`, no third-party dependency. The bootstrap root is a plain `tkinter.Tk()` instance (via the existing `create_root`); the dialog is the existing `show_error_dialog` (`tkinter.messagebox.showerror`).

## 7. Authorized files

| File | Action |
|---|---|
| `desktop_app/shell/composition.py` | Modify — add `bootstrap_root_factory` parameter and the pre-root presentation branch in `main()` |
| `tests/test_desktop_app_shell_startup_errors.py` | Modify — new focused tests; extend existing pre-root-failure tests with an explicit fake `bootstrap_root_factory` so they stay headless-safe under the new default (see §9) |
| `tasks/ET-072-...-work-order.md` | This file |
| `tasks/ET-072-...-execution-record.md` | Create at execution time |
| `tasks/IR-116-...-review.md` | Create at execution time — session-level review |

`desktop_app/shell/main_window.py` is **not** modified: `create_root` and `show_error_dialog` are reused as-is; both already have exactly the signature this design needs.

## 8. Forbidden files

`spec/04-requirements-catalog.md`; `spec/governance/traceability-matrix.md`; every `adr/**`; every `RCR-*`; every pre-existing `tasks/**` document; `pyproject.toml`; `wheelhouse/**`; `desktop_app/application/analysis_service.py`; `desktop_app/application/export_service.py`; `desktop_app/resource_locator.py`; `desktop_app/shell/run_controller.py`; any `.spec`, `build/`, `dist/`, `desktop_app.spec` path; any checksum/SBOM/RR document.

## 9. Required test-safety note (why some pre-existing tests must change)

Before this ET, a pre-root failure called neither `visible_error_reporter` nor any bootstrap seam at all — so pre-existing pre-root-failure tests that do not override these parameters were, and are, safe. After this ET, the **default** `bootstrap_root_factory` (`create_root`) and default `visible_error_reporter` (`show_error_dialog`) both become real Tkinter calls that would fire in that branch. On this development machine (a real Windows desktop with a display), that combination would construct a real `Tk()` root and show a real blocking modal dialog — hanging test execution rather than merely failing. Every pre-existing test in `tests/test_desktop_app_shell_startup_errors.py` whose failure is a pre-root failure (`services_factory` raising, or `root_factory` raising) **must** be extended with an explicit fake `bootstrap_root_factory` so the dialog call fails against a fake object and is swallowed, exactly mirroring the established pattern already used for the existing-root branch (a `_FakeRoot` passed as `parent=` to `show_error_dialog` already fails safely and is swallowed today). This is a mechanical, one-parameter addition per test, not a change to what any test asserts.

## 10. Cleanup semantics

The bootstrap root, once created, is destroyed in a `finally` block guarded by `if bootstrap_root is not None`, itself wrapped in its own `try/except Exception: pass` — a destroy failure cannot propagate, cannot suppress the `stderr` write, and cannot change the exit code. `bootstrap_root.withdraw()` is attempted (best-effort, independently swallowed) immediately after creation so the temporary root does not sit visibly behind the dialog as a blank window; failure to withdraw does not block presentation.

## 11. Import inertness

No change to any module's import-time behaviour: `bootstrap_root_factory` is called only inside `main()`'s pre-root failure branch, never at import time, never as a default-argument side effect (the default is a function reference, not a call).

## 12. Fail-closed semantics

Every pre-root `STARTUP_FAILURES` member still returns `EXIT_STARTUP_FAILED`; `error_reporter` (`stderr`) remains unconditional; the event loop is never entered; GUI presentation remains strictly best-effort and cannot convert a failure into `EXIT_OK`.

## 13. API compatibility

`bootstrap_root_factory` has a safe default; `desktop_app.__main__` and every existing caller of `composition.main()` continue to work with no new mandatory argument; no CLI behaviour change.

## 14. No-rebuild boundary

No PyInstaller run, no `.spec` change, no binary/ZIP rebuild, no checksum regeneration, no RR-002 edit, no ET-069/ET-070 evidence edit.

## 15. Release-evidence staleness disclosure requirement

The Execution Record SHALL state explicitly: the existing frozen v0.3.0 release-candidate artifact (ET-069) and its checksum evidence (ET-070) predate this source change and must not be treated as representing post-ET-072 source for any future release/publication use. They remain valid historical snapshots; they become stale for future v0.3.0 publication until a later, separately authorized rebuild cycle.

## 16. RB state boundary

RB-12 is **further advanced, not discharged** — source-level remediation does not satisfy the packaging-stage / windowed-binary verification concern already on record (RR-002 §5, IR-064 §15 item 2). RB-1 through RB-11 are untouched and unmentioned by this ET beyond citation. No Catalog/Matrix edit is authorized here.

## 17. Stop conditions

| # | Stop condition |
|---|---|
| S-1 | Baseline at execution time does not match §1 |
| S-2 | A bootstrap Tk root cannot be safely created/disposed under the existing architecture |
| S-3 | Remediation requires a native Windows API or a second GUI toolkit |
| S-4 | Remediation requires reordering the service/root startup sequence |
| S-5 | Import inertness cannot be preserved |
| S-6 | `main()`'s existing public signature cannot remain backward-compatible |
| S-7 | Any existing test's outcome changes for a reason other than the §9 fake-seam addition |
| S-8 | `ET-072` or `IR-116` is found already claimed |
| S-9 | Any instruction to push, tag, release, rebuild, or touch `wheelhouse/` is encountered |

## 18. Validation plan

Focused: `tests/test_desktop_app_shell_startup_errors.py`. Then full regression: `pytest -q -rs`. Then `pip check`, `git diff --check`. No literal `python -m desktop_app` process launch in this ET — doing so with a genuine pre-root failure and the production default would show a real blocking dialog on this desktop, which is exactly the risk §9 identifies; headless coverage through the injected seams is the validation method.

## 19. Commit rule

One local commit, exactly the authorized paths, each staged individually (no `git add -A`/`git add .`). No amend. No push, no tag, no GitHub Release.

## 20. Scope amendment (recorded during execution, per §17's own instruction not to improvise silently)

Execution-time evidence showed `tests/test_desktop_app_shell_validation_workflow.py` (not anticipated in §7, since the governing session's assumptions were reconstructed generically) contains `test_visible_error_reporter_is_not_called_before_a_root_exists` — an ET-059-era test that directly asserts the **old** RB-12 gap this ET removes: that `visible_error_reporter` is never called for a pre-root failure. Full-regression evidence (§18) confirmed this is the *only* pre-existing test anywhere in the suite whose outcome changes as a result of this ET's behavioural change, and it changes for exactly the reason this ET exists — not for an unrelated cause. This is not S-7 (an unexplained outcome change); it is the deliberate one.

**Scope is expanded, minimally and disclosed here rather than silently:** `tests/test_desktop_app_shell_validation_workflow.py` is added to §7's authorized-file set, restricted to updating this one test (name and body) to assert the new behaviour instead of the old one, using the same fake-bootstrap-root pattern already established in `tests/test_desktop_app_shell_startup_errors.py`. No other test in that file is touched; the three neighbouring existing-root-branch tests in the same section are re-verified, not modified, since that branch is unaffected by this ET (§4).

## Traceability

RB-12 (IR-060 O-10; advanced not discharged by ET-059, IR-063 O-2, IR-064 §7/§9/§15 item 2; reconfirmed Standing by RR-002 §5, 2026-08-07); ADR-0012 (Accepted, unmodified) D3/D9; RCR-007 (Approved, unmodified); ET-058 (`fd03b4e8`, startup boundary origin); ET-059 (`64e95472`, existing-root visible dialog); composition.py's current `visible_error_reporter`/`STARTUP_FAILURES` contract (unmodified in substance, extended only for the pre-root branch); GOV-026/IR-115 (`3b1b908f`, most recent prior work, unrelated RB-2 disposition, cited only for baseline continuity).
