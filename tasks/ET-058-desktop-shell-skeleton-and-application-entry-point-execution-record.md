# ET-058 - Desktop Shell Skeleton and Application Entry Point (Execution Record)

| Field | Value |
|---|---|
| Status | **Complete — independent review pending** |
| Date | 2026-07-30 |
| Work order | `tasks/ET-058-desktop-shell-skeleton-and-application-entry-point-work-order.md` |
| Review | `tasks/IR-059-et-058-desktop-shell-skeleton-and-application-entry-point-review.md` — **session-level**, not organizationally independent (§18 D-6) |
| Discharges | ADR-0012 Phase K sequence item **3 (Desktop Shell)** at **skeleton** level only |
| Does **not** discharge | ADR-0012 phases 4–9; IR-058 release blockers **RB-1..RB-11** (RB-2 is advanced at source level only, not discharged); DOC-004 clause (d) frozen binary end-to-end |

## 1. Repository baseline (verified before any modification)

| Check | Observed | Expected |
|---|---|---|
| Repository root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` | matched |
| Branch | `main` | matched |
| HEAD | `756b6d16d3ad9dbc09bc96ae9b172e5f0ca66261` | matched |
| Parent | `e4160834bcef33e2014f03fe6090112866184367` | matched |
| Subject | `docs(ir-058): close gov-010 independent review` | matched |
| `git status --short` | `?? tasks/ET-058-…-work-order.md`, `?? wheelhouse/` | matched |
| `v0.2.0^{}` / `origin/main` | both `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` | matched |
| ahead / behind | ahead 11, behind 0 | matched |
| Tag at HEAD | none | matched |

No deviation; no stop-and-report condition triggered.

## 2. Authorization

**The Work Order was authored with Status `Proposed — not authorized for execution` and was, by its own terms, not self-authorizing.** Its Status field states: "This document confers no execution authority on itself. No code, test, or record has been created by it, and none may be created until a separate, explicit authorization instruction is issued."

**Execution authority for this record is the ET-058 execution instruction issued on 2026-07-30**, which audited the Work Order against fifteen required controls and, on their all being present, declared itself the formal external execution authorization. That instruction is the authorization source. **The Work Order did not acquire authority retroactively, and nothing in this record may be read as claiming it was authorized at authoring.**

As with GOV-010, that authorizing instruction is **not a Repository-resident artifact**: an auditor working from the Repository alone can confirm that the Work Order disclaims self-authorization and that this record names an external authorization, but cannot confirm the instruction's issuance or contents. This is the structural limitation IR-058 recorded as its Observation **O-2**, restated here rather than left implicit.

### Work Order control audit (fifteen controls)

Each was verified by reading the Work Order in full from disk (414 lines), not from any summary.

| # | Required control | Result |
|---|---|---|
| 1 | Identifier is `ET-058` | Pass — H1, metadata Identifier row; no other `ET-058` document exists |
| 2 | Title is *Desktop Shell Skeleton and Application Entry Point* | Pass — H1 |
| 3 | Status is `Proposed — not authorized for execution` | Pass |
| 4 | Scope limited to minimal Tkinter shell, entry point, composition root, service injection, startup behaviour, startup error boundary, import inertness, source-level/headless tests | Pass — §2, §3.2, §5, §7 |
| 5 | Prohibits complete validation workflow, complete error-presentation workflow, report preview, export interaction UI, PyInstaller, `.spec`, packaged binary, checksum, Windows smoke test, security review, SBOM, release gate, Catalog/Matrix modification, ET-059, push/tag/Release | Pass — §6, §8, §23, §24, §25, §29 |
| 6 | REQ-12213 must remain Partially implemented | Pass — §4.2, §4.4, §18.6, §25 |
| 7 | Frozen simulation must not be claimed as binary end-to-end | Pass — §17.1 final row, §25 |
| 8 | Import must create no window | Pass — §12 S1 |
| 9 | Import must not enter `mainloop()` | Pass — §12 S2 |
| 10 | Import must resolve no filesystem resource | Pass — §12 S4/S5 |
| 11 | Startup must run no analysis | Pass — §13 B2 |
| 12 | Startup must export no report | Pass — §13 B3 |
| 13 | GUI toolkit must be Tkinter with no new dependency | Pass — §9, §6, §27 |
| 14 | Requires an IR-059 review | Pass — §7, §20 |
| 15 | Requires a further independent review if IR-059 is same-session | Pass — §21 ("a further organization-independent review (IR-060) is required for closure") |

No control was missing. Execution proceeded.

## 3. Work Order status transition

| Question | Answer |
|---|---|
| Status at authoring | `Proposed — not authorized for execution` |
| Status in the committed blob | **Unchanged** — `Proposed — not authorized for execution` |
| Was the Status row edited after authoring? | **No** |
| Where is the executed state recorded? | Here, in this Execution Record, and in IR-059 |
| Is the transition auditable? | Partially. Because no row was edited, the committed blob is the authored document and carries no unverifiable "only this row changed" claim. What a later reviewer still cannot verify from the Repository is the *external* authorization itself (§2), nor that the untracked blob was byte-identical before staging — the same limitation IR-058 recorded as **O-1**. GOV-010's convention is followed deliberately (Work Order §19 item 3 prefers it) |

## 4. Architecture evidence (re-derived, not inherited)

| Fact | Evidence |
|---|---|
| Tkinter is the mandated toolkit; PySide/PyQt/wxPython/Kivy/Electron/web/WebView are rejected by name | `adr/ADR-0012-…md` **D3**; RCR-007 REQ-12201 |
| Desktop Shell is ADR-0012's Phase K item 3, and phases 1–2 are the only complete ones | ADR-0012 Consequences; `desktop_app/` holds exactly three production modules plus two package `__init__` files at baseline |
| No new third-party dependency is required | Tkinter is stdlib — `.venv` reports `TkVersion 8.6` on Python 3.14.2; `pyproject.toml` unchanged at the eight-package ADR-0008/RCR-001 closure, with no `[build-system]` and no `[project.scripts]` |
| `AnalysisService` and `ExportService` are constructor-injectable with no required arguments | `desktop_app/application/analysis_service.py:93-101`; `desktop_app/application/export_service.py:85-92` |
| `ResourceLocator` is reached only through `AnalysisService`'s default | `analysis_service.py:100-101` — `if config_dir is None: config_dir = ResourceLocator().config_dir()` (ET-057) |
| `ResourceLocator` needs no modification | It already resolves source, editable, and frozen `--onedir` layouts fail-closed; the Shell needs nothing from it but the `ResourceError` type |
| `ResourceError` is importable without touching package exports | `desktop_app/resource_locator.py:79` — so IR-056 **O-4**'s re-export question stays deferred and `desktop_app/application/__init__.py` is untouched |
| No normative requirement, Catalog, or Matrix change is needed to build a shell | RCR-007 REQ-12201/12219/12220/12222 already authorize exactly this; DOC-004 v1.12.0 and GOV-001 are read-only inputs here |
| Shell precedes validation, preview, and packaging | ADR-0012 Consequences ordering: phase 3 before phases 4, 5, 6 |

## 5. Files changed

| File | Action | Size |
|---|---|---|
| `desktop_app/shell/__init__.py` | **Created** | 26 lines |
| `desktop_app/shell/composition.py` | **Created** | 121 lines |
| `desktop_app/shell/main_window.py` | **Created** | 125 lines |
| `desktop_app/__main__.py` | **Created** | 15 lines |
| `tests/test_desktop_app_shell.py` | **Created** | 37 test functions → **102 cases** |
| `tests/test_desktop_app_shell_startup_errors.py` | **Created** | 14 test functions → **14 cases** |
| `tasks/ET-058-…-work-order.md` | **Created** (previously untracked) — **Status row unedited** | 414 lines |
| `tasks/ET-058-…-execution-record.md` | **Created** — this file | — |
| `tasks/IR-059-…-review.md` | **Created** — session-level review | — |

Nine paths, exactly the Work Order §7 set. **No existing file was modified or deleted** — `git diff --stat` over tracked files is empty. `wheelhouse/` was not entered, read, hashed, staged, or committed.

## 6. Shell design

`desktop_app/shell/main_window.py` — the only module in the Repository that imports a GUI toolkit.

| Property | Implementation |
|---|---|
| Toolkit | `import tkinter as tk`, `from tkinter import TclError, ttk` — nothing else, no third-party package |
| Injection | `MainWindow(root, services, *, content_builder=build_placeholder_content)`; the window constructs no service and imports neither `AnalysisService` nor `ExportService` (its only reference to them is a `TYPE_CHECKING`-guarded annotation import, which executes at no runtime) |
| Title | `root.title(WINDOW_TITLE)` with `WINDOW_TITLE = "WAR Pro"` |
| Placeholder | one `ttk.Label` built by `build_placeholder_content`, whose text states in terms that Raw Records selection, validation presentation, report preview, and export **are not implemented here** |
| Event loop | entered only by `MainWindow.start()` → `self._root.mainloop()` |
| Constructor side effects | none beyond title and content: no analysis, no export, no thread, no timer, no external launch, no file dialog |
| Extension seam preserved | `MainWindow.services` exposes the injected bundle for phases 4/5 without pre-building any of their behaviour |
| Resource resolution | none. Code-level AST scan reports **no** reference to `ResourceLocator`, `parents`, `cwd`, `getcwd`, `_MEIPASS`, `frozen`, or `executable` |

## 7. Entry-point contract

`desktop_app/__main__.py` — `python -m desktop_app`.

| Requirement (Work Order §10) | Implementation |
|---|---|
| E1 module-run entry point, no `pyproject.toml` change | `desktop_app/__main__.py`; `pyproject.toml` untouched, no `[project.scripts]`, no `[gui-scripts]` |
| E2 thin guard only | The whole module is a docstring, one `from desktop_app.shell import main`, and `if __name__ == "__main__": raise SystemExit(main())`. An AST test asserts exactly that shape |
| E3 `main(argv=None) -> int` defined in the Shell package | `desktop_app/shell/composition.main`, re-exported by `desktop_app.shell`; it never calls `sys.exit` or `os._exit` |
| E4 `0` only on a clean run; non-zero on startup failure | `EXIT_OK = 0`, `EXIT_STARTUP_FAILED = 1` |
| E5 injectable root/window factory | four keyword-only seams: `services_factory`, `root_factory`, `window_factory`, `error_reporter`, each defaulting to the production callable (§18 D-5) |
| E6 no CLI surface | `argv` is accepted and discarded (`del argv`); `sys.argv` is never read; no flag, no `--help` |
| E7 import must not run `main()` | proven by test: with `desktop_app.shell.main` monkeypatched to raise, importing `desktop_app.__main__` succeeds |
| E8 no `print` in normal operation | the only stream write is `report_startup_error`'s single `sys.stderr.write` on the failure path |

**Verification boundary, stated plainly:** the entry point's wiring was verified by (a) `importlib.util.find_spec("desktop_app.__main__")` resolving to the file, (b) the AST shape test, and (c) behavioural tests of `main()` through its seams. **A real `python -m desktop_app` process was deliberately not launched**, because it would create a real window and block in `mainloop()`, which the executing instruction's headless rule forbids. No claim is made here that a GUI window was observed on screen.

## 8. Composition-root contract

`desktop_app/shell/composition.py`.

| Requirement (Work Order §11) | Implementation / evidence |
|---|---|
| C1 exactly one composition root returning a frozen dataclass | `build_services() -> ApplicationServices`; `@dataclass(frozen=True)` holding `analysis` and `export` |
| C2 called at startup time only | called inside `main()`; module-level AST scan reports **zero** module-level calls in `composition.py` |
| C3 `AnalysisService()` gets no `config_dir`; the Shell builds no locator and computes no `parents[N]` | test asserts the recorded construction args are `()` and kwargs `{}`; AST scan finds no `ResourceLocator`/`parents`/`cwd`/`getcwd`/`_MEIPASS`/`frozen`/`executable` in code |
| C4 window receives services by injection | `window_factory(root, services)`; `main_window.py` references neither service class in code |
| C5 each service constructed exactly once per `main()` | two tests count constructions: `len(analyses) == 1`, `len(exports) == 1` |
| C6 composition performs no I/O | `build_services` creates no directory and reads no file; a startup test in an empty `tmp_path` cwd leaves it empty |
| C7 no singleton/global/registry/cache | no module-level mutable state; no `lru_cache` |
| C8 no speculative abstraction | one dataclass and one function; no Protocol, factory hierarchy, or DI framework |

## 9. Import-inertness evidence

All eight prohibitions in Work Order §12 hold, and the proof is **behavioural**, not merely a grep.

| Prohibition | Evidence |
|---|---|
| S1 no `Tk()` root at import | `tkinter.Tk` monkeypatched to raise `AssertionError`; all shell modules and `desktop_app.__main__` re-imported from scratch — no failure |
| S2 no event loop at import | `tkinter.Misc.mainloop` monkeypatched to raise; same fresh re-import — no failure |
| S3 no service constructed at import | `desktop_app.application.AnalysisService` and `.ExportService` each replaced by a class that raises on construction, then `desktop_app.shell.composition` imported fresh — no failure (two separate tests) |
| S4/S5 no resource resolution, no frozen-state read at import | frozen simulated (`sys.frozen = True`, `sys.executable` pointed at a directory with no `config/`, `sys._MEIPASS` deleted) and all four modules re-imported — no `ResourceError`, which import-time resolution would have raised |
| S6 no write at import | no file or directory is created; startup tests in a fresh `tmp_path` cwd leave it empty |
| S7 no thread/timer/subprocess/socket | AST import scan over all of `desktop_app/`: no `subprocess`, `webbrowser`, `asyncio`, `socket`, `urllib`, `http`, `requests`, `ftplib`, `smtplib` |
| S8 `main()` not executed at import | `desktop_app.shell.main` monkeypatched to raise, `desktop_app.__main__` imported — no failure |
| Module-level code shape | AST: module-level calls are **none** in `shell/__init__.py`, `composition.py`, `main_window.py`; `__main__.py`'s only module-level calls (`SystemExit`, `main`) sit inside the `if __name__ == "__main__"` guard |

`sys.modules` is mutated only through `monkeypatch.delitem`, so every fresh-import test restores the module table on teardown — the hygiene gap IR-056 recorded as **O-5**, not repeated in new code.

## 10. Startup behaviour

| Requirement (Work Order §13) | Evidence |
|---|---|
| B1 compose → root → window → loop | `main()` in that order; services first so a missing packaged `config/` fails before any GUI object exists |
| B2 no analysis at startup | service doubles raise `AssertionError` from `analyze`/`analyze_file`; startup returns `EXIT_OK`, so neither was called |
| B3 no output at startup | the double's `export` raises; startup in an empty `tmp_path` cwd leaves the directory empty |
| B4 no dialog/modal on success | no `messagebox`, file dialog, `after`, or idle callback exists in the code |
| B5 window before loop; loop entered once | `windows[0].start_calls == 1` and `roots[0].mainloop_calls == 1` |
| B6 no external URL/process | AST identifier scan: no `startfile`, `Popen`, `system`, `spawnl`, `execv`, `webbrowser` anywhere in `desktop_app/` |
| B7 deterministic | no randomness, no clock branch, no environment-variable branch |
| B8 loop exit returns `0` | `main()` returns `EXIT_OK` after `window.start()` returns |
| Extra: argv ignored | `main(["--anything", "--at-all"], …)` behaves identically and still returns `EXIT_OK` |

## 11. Fail-closed behaviour

| Requirement (Work Order §14) | Evidence |
|---|---|
| X1 one boundary only | the sole `try`/`except` in the new production code is in `main()`, around composition, root creation, and window construction |
| X2 `ResourceError` → readable message + non-zero exit | `ResourceError` from the real `AnalysisService` path and from a failing double both yield `EXIT_STARTUP_FAILED` and one reported message |
| X3 fail-closed, nothing shown as ready | on any startup failure: no window is constructed, `mainloop` is never called, and no fallback config is substituted. With a frozen simulation and no packaged resources, the real services fail and the reported message **does not contain the repository root path** — the source-tree guess is provably not taken |
| X4 message is the exception's own text | `error_reporter` receives exactly `str(exc)`: `["bad weights"]`, `["Required config file(s) missing"]` |
| X5 no re-wrapping, no new exception class | `ResourceError` propagates into the boundary untouched; ET-058 defines **no** exception type |
| X6 stderr reporting, injectable | `report_startup_error` writes one line to `stderr` (verified with `capsys`: `stdout` empty, exactly one `stderr` line); the reporter is a `main()` parameter. The optional message-box half was **not** implemented — see §18 **D-2** |
| X7 `AnalysisError`/`ExportError` not handled | no run occurs, so no handler exists; a failure raised from inside the event loop propagates rather than reading as a clean exit (asserted) |
| X8 no catch-all | `STARTUP_FAILURES = (ResourceError, ValueError, OSError) + GUI_STARTUP_ERRORS`; a `RuntimeError` from a service constructor **propagates** out of `main()` (asserted), proving the boundary is not a catch-all |
| Root cleanup | when the root exists and window construction then fails, `root.destroy()` is called exactly once and `mainloop` never; when `root_factory` itself fails, no destroy is attempted; on a successful run the root is **not** destroyed by `main()` (Tk tears down when the user closes the window) — each asserted |

## 12. Headless test strategy

| Rule (Work Order §15) | How it was met |
|---|---|
| T1 pass with no display | every test drives `main()` through fake root/window/services/reporter; **no real `Tk` root is created by any test** |
| T2 no real `mainloop()` | fake roots count `mainloop()` calls; nothing enters a real loop |
| T3 at most one guarded real-`Tk` test | **none was written** — see §18 **D-4**; the pre-existing skip count is therefore unchanged |
| T4 import inertness proven behaviourally | §9 |
| T5 static guards | AST-based: no `war_pro`, no non-Tkinter toolkit, no network/process module, no V1-engine import in Shell code, no resource derivation, no module-level `Tk()`/`mainloop()`, no packaging artifact, no GUI/packaging entry in `pyproject.toml` |
| T6 no stray files, no `config/` mutation, no network | writes confined to `tmp_path`; the `config/` tree is only read (existence assertions) |
| T7 `sys.modules` restored | `monkeypatch.delitem` throughout |
| T8 behaviour over internals | assertions are on returned codes, recorded calls, identity of injected objects, and AST shape — not on private widget attributes |

The static guards read the sources through `ast` rather than as raw text, so a prohibition is asserted against **code**, and a docstring that names a prohibited construct while asserting its absence can neither satisfy nor break a guard. `git grep` was run as well (§14); its prose-level hits are explained there.

## 13. Test coverage

| Module | Test functions | Cases | Result |
|---|---|---|---|
| `tests/test_desktop_app_shell.py` | 37 | 102 (parametrized guards) | **102 passed** |
| `tests/test_desktop_app_shell_startup_errors.py` | 14 | 14 | **14 passed** |
| **ET-058 total** | **51** | **116** | **116 passed, 0 skipped** |

Coverage against the executing instruction's required behaviours: import inertness 1–6 (§9, seven tests including the entry point) · composition 7–12 (§8, seven tests) · startup behaviour 13–19 (§10, seven tests) · fail-closed 20–27 (§11, fourteen tests) · static guards 28–32 (§14, sixteen parametrized guard tests spanning every `desktop_app/` source).

## 14. Static-boundary results

Code-level AST scan of the four new production files: **no** reference to `ResourceLocator`, `parents`, `cwd`, `getcwd`, `_MEIPASS`, `frozen`, or `executable`; module-level calls **none** except `SystemExit(main())` inside `__main__.py`'s `__name__` guard; `Tk()` appears only inside `create_root()` (`main_window.py:63`), `mainloop()` only inside `MainWindow.start()` (`main_window.py:124`), `destroy()` only inside `main()`'s error boundary (`composition.py:116`).

`git grep` results and their reading:

| Search | Hits | Assessment |
|---|---|---|
| `parents\[` in `desktop_app` | `resource_locator.py:5` (docstring), `:69` (`_SOURCE_BASE_PATH`) | **Unchanged sanctioned single point** (ADR-0012 D7). No new hit |
| `Path.cwd` / `os.getcwd` | `resource_locator.py:25` — a docstring stating the cwd is never consulted | No code hit anywhere |
| `_MEIPASS` / `sys.frozen` | `resource_locator.py:15,20,93,100` (the sanctioned frozen detection) and `main_window.py:20` — prose asserting the Shell reads neither | No new code hit |
| `PyInstaller` / `.spec` / `build/` / `dist/` | docstring mentions in `analysis_service.py` and `resource_locator.py` only | **No packaging artifact exists**: no `*.spec`, no `build/`, no `dist/` |
| `PySide` / `PyQt` / `wxPython` / `Kivy` / `Electron` / `WebView` | `main_window.py:4-5` only — the sentence recording that ADR-0012 D3 rejects them | No import, no dependency |
| `Tk(` / `mainloop` | `main_window.py:15-16` (prose), `:63`, `:124` | Confined to the explicit startup runtime path |
| `ResourceLocator` in `desktop_app/shell`, `desktop_app/__main__.py` | `composition.py:14`, `main_window.py:95` — both prose stating no locator is constructed | No code reference; only `ResourceError` is imported, and only to be caught |

The pre-existing sanctioned `ResourceLocator` behaviour is **not** treated as an ET-058 violation.

## 15. Regression results

Every command re-executed in this session with `.venv\Scripts\python.exe`; no count is copied from any record.

| Check | Expected | **Observed** | Result |
|---|---|---|---|
| ET-058 focused | new tests pass | **116 passed** (102 + 14) | Pass |
| `tests/test_desktop_app_analysis_service.py` | 11 passed | **11 passed** | Pass — unchanged |
| `tests/test_desktop_app_analysis_service_resource_resolution.py` | 16 passed | **16 passed** | Pass — unchanged |
| `tests/test_desktop_app_export_service.py` | 17 passed | **17 passed** | Pass — unchanged |
| `tests/test_desktop_app_resource_locator.py` | 42 passed, 1 skipped | **42 passed, 1 skipped** | Pass — unchanged |
| Full regression | 335 + 116 = **451 passed, 1 skipped** | **451 passed, 1 skipped, 2 warnings in 1.80s** | Pass — **addition only** |
| Skip | the same single pre-existing skip | **1** — `tests/test_desktop_app_resource_locator.py:212`, *symlink creation not permitted in this environment*; **counted as skipped, never as passed** | Pass — no new skip |
| Warnings | the same 2 pre-existing | **2**, both `jsonschema.RefResolver` deprecations from `tests/test_knowledge_repository_runtime.py:7` | Pass — no new warning |
| `python -m pip check` | clean | **`No broken requirements found.`** | Pass |
| `git diff --check` | exit 0 | **exit 0** | Pass |
| `git diff --stat` (tracked) | empty | **empty** | Pass — no existing file modified |

**Test delta: +116, all new.** No existing test's outcome changed; no test was modified to make anything pass; no product defect was masked. Dependency closure remains the eight ADR-0008/RCR-001 packages.

## 16. Requirement impact

Claimed at exactly the level the executing instruction permits, and no further.

| Item | State |
|---|---|
| Desktop Shell skeleton | **Implemented** |
| Application entry point | **Implemented** |
| Dependency composition root | **Implemented** |
| Startup import inertness | **Verified** |
| Startup fail-closed seam | **Verified** |
| Headless startup behaviour | **Verified** |
| Tkinter framework use | **Verified** |

Requirement-by-requirement, per Work Order §4:

| Category | Requirements |
|---|---|
| **Directly implemented** | REQ-12201 (Tkinter is the only toolkit), REQ-12202 (V1 stack only, via `desktop_app.application`), REQ-12203 (no `war_pro.data.acquisition`), REQ-12204 (no network), REQ-12219 (no business logic in presentation), REQ-12220 (no second orchestration path), REQ-12222 (no external URL/process launch) |
| **Partially advanced** | REQ-12206 (the single orchestration seam is wired and injected; no run is triggered), REQ-12207 (startup-level halt only), REQ-12213 (**no** second resolver introduced; overall state unchanged) |
| **Verified by tests** | REQ-12201, 12202, 12203, 12204, 12219, 12220, 12222; REQ-12218's prohibition; import inertness; fail-closed startup |
| **Preserved prohibition** | REQ-12218 — no Knowledge Repository, TWSE, or network-dependent feature introduced |

`REQ-12213` remains:

```
Partially implemented
```

Frozen binary end-to-end is **not** discharged: no `.spec`, no build, no binary exists, and the only frozen behaviour exercised anywhere is a controlled `sys.frozen`/`sys._MEIPASS` **simulation**, which is **not** a binary end-to-end demonstration.

**Registry staleness, named rather than fixed:** DOC-004 v1.12.0 and the Traceability Matrix were deliberately **not** modified (Work Order §6, §8, §25) and therefore do not yet record the existence of `desktop_app/shell/`, `desktop_app/__main__.py`, or the two new test modules. Reconciling them requires its own separately authorized GOV item — exactly the ET-057 → GOV-010 pattern, repeated deliberately so an executing role never edits the registry that judges it. **This ET must not be recorded as having reconciled anything.**

## 17. Explicitly unsatisfied requirements

| ID | State after ET-058 |
|---|---|
| REQ-12205 | **Not satisfied** — no input selection or Raw Records parsing exists; no alternative-input path was introduced either, so the prohibition half is preserved |
| REQ-12208 | **Not satisfied** — only the startup fatal-error seam exists; the user-facing failure presentation surface is a later stage |
| REQ-12209, REQ-12210, REQ-12211 | **Not satisfied** — the write-side service exists (ET-055) but there is no export interaction, no overwrite confirmation, and no output-directory selection |
| REQ-12212 | **Not satisfied** — no packaging of any kind; forbidden here |
| REQ-12213 | **Partially implemented** — frozen binary end-to-end **Pending** |
| REQ-12214, REQ-12215, REQ-12216, REQ-12217 | **Not implemented** — no checksum, no Windows 11 smoke test, no offline security review, no unsigned-binary/SmartScreen disclosure. None was advanced |
| REQ-12221 | **Not implemented** — no threading was introduced; the skeleton triggers no pipeline run, so a thread model would be unexercised code. Deferred to the stage that first runs a pipeline from the GUI |

No complete user workflow, validation presentation, error presentation, report preview, export UI, packaged executable, frozen binary end-to-end result, smoke test, security review, SBOM, or release readiness is claimed. REQ-12201..REQ-12222 is **not** complete overall.

## 18. Deviations

**Six, each disclosed at the point it occurs and cross-referenced here.** This record does not declare "None" while describing departures elsewhere — the drafting lesson IR-056 recorded as **O-8**.

| # | Deviation | Disclosure |
|---|---|---|
| **D-1** | **`main()` lives in `composition.py`.** Work Order §5 W2 describes that file as the composition root, and §10 E3 requires `main()` to be "defined in the Shell package" without naming a module. Placing the startup sequence and its error boundary beside the composition root avoided creating a fourth production module — the authorized file list is unchanged and no new file was added. Recorded rather than absorbed | §5, §8 |
| **D-2** | **The startup error surface is `stderr` only; no message box was implemented.** Work Order §14 X6 called for stderr "plus, when a Tk root is available, one `messagebox.showerror`", with the box explicitly optional. At the point of reporting the root has been destroyed or never existed, so a dialog would require creating a *new* Tk root purely to display an error — a window during a failed startup, which X3 forbids presenting, and unexercised code besides. The optional half was therefore not taken | §11 X6 |
| **D-3** | **`MainWindow` takes one seam beyond the Work Order's literal `(root, services)`:** a keyword-only `content_builder`, defaulting to the production `build_placeholder_content`. Without it, the window's own contract (title set, services retained, content built once) could only be tested by creating a real `Tk` root, which the executing instruction's headless rule forbids. Consequence, stated plainly: the two real `ttk` statements inside `build_placeholder_content` are the **one production path no test exercises**; they will first run when the application is actually launched, or when a later stage covers the widget tree | §6, §12 |
| **D-4** | **No guarded real-`Tk` test was written.** Work Order §15 T3 permitted at most one, with an environment skip guard; the executing instruction's headless rule prohibits opening a real window in tests. The prohibition was followed. Effect: the pre-existing skip count stays at 1 rather than possibly becoming 2, and the coverage boundary in D-3 is the price | §12 T3 |
| **D-5** | **`main()` exposes four factory seams, not one.** §10 E5 named a root/window factory; `services_factory` and `error_reporter` were added because the instruction's required tests include a replaceable composition root and an assertion on the exact reported message. All four default to the production callables, so production behaviour is identical either way | §7, §11 |
| **D-6** | **IR-059 is produced in the same session, by the same agent, as this execution — and as the Work Order's own authoring.** Work Order §7 W8, §20, and §21 require a reviewer separate from the executing role. That control is **not satisfied**, so ET-058's status is `Complete — independent review pending`, never `Closed`. IR-059 states this limitation in its own text and claims no organizational independence. A separate-party review (**IR-060**) is required for closure, exactly as IR-055 → IR-056 went for ET-057 and IR-057 → IR-058 for GOV-010 | §20; IR-059 |

Additionally recorded, though not a deviation from any control: the entry point's real `python -m desktop_app` launch was not performed (§7), and the external authorization instruction is not Repository-resident (§2).

None of the six widened scope, weakened a control, touched a forbidden file, or promoted any requirement state.

## 19. Release blockers

ET-058 discharges **none** of IR-058's eleven, and no record produced here may imply otherwise.

| ID | State after ET-058 |
|---|---|
| **RB-1** — frozen binary end-to-end unproven | **Standing.** No `.spec`, build, or binary exists |
| **RB-2** — no Desktop Shell, GUI, or entry point | **Advanced at source level only, not discharged.** A shell skeleton and entry point now exist; no user workflow, no validation presentation, no preview, no export interaction, and no launched binary do |
| **RB-3** — no PyInstaller `.spec`, build, `dist/`, or binary | **Standing** |
| **RB-4** — no published SHA-256 checksum | **Standing** |
| **RB-5** — no Windows 11 smoke test | **Standing** |
| **RB-6** — no offline security review | **Standing** |
| **RB-7** — no SBOM | **Standing** |
| **RB-8** — no unsigned-binary/SmartScreen disclosure | **Standing** |
| **RB-9** — no v0.3.0 Release Gate | **Standing** |
| **RB-10** — REQ-12214..REQ-12217 not implemented | **Standing** |
| **RB-11** — no push, tag, or Release authorization | **Standing.** `main` is ahead 12 / behind 0 after this commit; `origin/main` remains at `v0.2.0` (`e8e906e`) |

**Desktop v0.3.0 remains not release-ready.**

## 20. Final status

```
Complete — independent review pending
```

ET-058 is **not Closed**. All authorized work is executed inside the §7 file boundary, every acceptance criterion this role can discharge is discharged, and the full suite is 451 passed / 1 skipped / 2 warnings with no existing test's outcome changed. Work Order Definition of Done item 9 — an independent review by a reviewer separate from the executing role — remains **open** (§18 D-6). Closure requires **IR-060**, an organization-independent review by a separate party.

**No push, no tag, no GitHub Release. No amend, squash, or rebase of any existing commit. `wheelhouse/` untouched. ET-059 not authorized, not scoped, not derived, and not started.**

## Traceability

ET-058 (this record); ET-058 Work Order (**Proposed — not authorized for execution**, unedited); IR-059 (**session-level** review); IR-060 (required for organization-independent closure — **not authorized here**); ADR-0012 (**Accepted**, unmodified) **D1/D2/D3/D6/D7/D8/D9/D10/D11** and Phase K item 3; RCR-007 (**Approved**, unmodified) REQ-12201/12202/12203/12204/12219/12220/12222 directly, REQ-12206/12207/12213 partially, REQ-12205/12208/12209/12210/12211/12212/12214/12215/12216/12217/12221 explicitly unsatisfied, REQ-12218 preserved; DOC-004 **v1.12.0** (**unmodified** — now stale with respect to `desktop_app/shell/`; reconciliation reserved for a later authorized GOV item); `spec/governance/traceability-matrix.md` (GOV-001, **unmodified**, same reservation); GOV-008 (Complete, IR-048); GOV-009 (Closed, IR-054); GOV-010 (**Closed**, IR-057 session-level, IR-058 organization-independent, `756b6d16d3ad9dbc09bc96ae9b172e5f0ca66261`); ET-054 (evidence boundary — its "implementation without an ET document" pattern deliberately not repeated); ET-055 (`936a61d`, IR-049) `ExportService`, **unmodified**; ET-056 (`e524ece`, IR-050, IR-051) `ResourceLocator`, **unmodified**; ET-057 (**Closed**, `eece362`, IR-055, IR-056) `AnalysisService` locator integration, **unmodified**; IR-056 **O-4** (`ResourceError` re-export — not needed, package exports untouched) and **O-5** (`sys.modules` restoration — applied in new tests); IR-058 **O-1**/**O-2** (Work Order status and authorization provenance, addressed in §2 and §3) and **RB-1..RB-11** (all standing); ET-059 (**not authorized, not scoped, not derived, not prepared**); EDS-ET-001, EDS-LC-001, EDS-TRACE-001, EDS-RUNTIME-001, EDS-IR-001.
