# ET-058 - Desktop Shell Skeleton and Application Entry Point (Work Order)

| Field | Value |
|---|---|
| Status | **Proposed — not authorized for execution.** This document confers no execution authority on itself. No code, test, or record has been created by it, and none may be created until a separate, explicit authorization instruction is issued |
| Date | 2026-07-30 |
| Identifier | **ET-058** |
| Governing decision | `adr/ADR-0012-windows-desktop-mvp-architecture.md` (**Accepted**, unmodified) — **D1, D2, D3, D6, D7, D9, D10, D11**; Phase K sequence item **3, "Desktop Shell"** |
| Requirement authority | `tasks/RCR-007-windows-desktop-mvp-authorization.md` (**Approved**, unmodified) REQ-12201..12222 |
| Governing process | `spec/governance/requirement-change-process.md` (GOV-003); EDS-001 (`EDS-ET-001`, `EDS-TRACE-001`, `EDS-IR-001`, `EDS-RUNTIME-001`, `EDS-LC-001`) |
| Prior work | ET-054 (application service, commit `d6035e19563235824708ae9fbd8be533981273eb`; **evidence boundary only — no Work Order, Execution Record, or Independent Review exists**, per `tasks/ET-054-evidence-boundary.md`); ET-055 (export service, `936a61db8e1efa43be42b0e78631070abcaea75a`, IR-049); ET-056 (resource locator, `e524ece55fdec6102fda14524bfa0553d60d54cb`, IR-050 session-level, IR-051 independent); ET-057 (locator/service integration, `eece362289ecb9ffb32b63656d8a9d5abd160664`, IR-055 session-level, IR-056 organization-independent) — **ET-057 Closed**; GOV-009 (Closed, IR-054); GOV-010 (**Closed**, IR-057 session-level, IR-058 organization-independent, commit `756b6d16d3ad9dbc09bc96ae9b172e5f0ca66261`) |
| Baseline at authoring | Repository root `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`; branch `main`; HEAD `756b6d16d3ad9dbc09bc96ae9b172e5f0ca66261`; Parent `e4160834bcef33e2014f03fe6090112866184367`; Subject `docs(ir-058): close gov-010 independent review`; `git status --short` = `?? wheelhouse/` plus this untracked Work Order; `v0.2.0^{}` = `origin/main` = `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`; ahead 11 / behind 0; no tag at HEAD |
| Identifier check | `ET-058` **unclaimed**. Every occurrence of the identifier in the tree at HEAD is a prohibition (ET-057 Work Order §4/§20, GOV-010 Work Order §19, GOV-010 Execution Record §11, IR-055 §13, IR-056 §28, IR-057 §18, IR-058 §29); no `ET-058` file exists. `ET-059` returns **no hit anywhere**. Next available Independent Review identifier: **IR-059** (highest existing is IR-058; `IR-059` returns no hit anywhere) |

## EDS-ET-001 field conformance

| # | `EDS-ET-001` required field | Section |
|---|---|---|
| 1 | Background | §1 |
| 2 | Objective | §2 |
| 3 | Architecture Boundary | §3, §9 |
| 4 | Required Work | §5, §10, §11, §13, §14 |
| 5 | Deliverables | §7 |
| 6 | Definition of Done | §18 |
| 7 | Runtime Boundary | §26 |
| 8 | Backward Compatibility | §27 |
| 9 | Architecture Impact | §28 |
| 10 | Validation plan | §17.1 |
| 11 | Regression plan | §17.2 |

Additional sections required by the commissioning instruction: Identifier and status (metadata table, §1), Requirements mapping (§4), Non-goals (§6), Forbidden files (§8), GUI framework boundary (§9), Application entry-point contract (§10), Dependency composition contract (§11), Import-time side-effect prohibition (§12), Startup behaviour (§13), Error boundary (§14), Headless test strategy (§15), Acceptance criteria (§16), Execution Record requirement (§19), Review requirement (§20), Independent review requirement (§21), Commit boundary (§22), Push/Tag/Release prohibition (§23), ET-059 prohibition (§24), Requirement-state reporting constraints (§25).

---

## 1. Background

ADR-0012's Consequences section names a nine-item implementation sequence: **Application Service Extraction → Resource Locator → Desktop Shell → Validation and Error Presentation → Report Preview and Export → PyInstaller Packaging → Windows Smoke Test → Security and SBOM → Release Candidate and Publication.** Reconstructed directly from the Repository at HEAD rather than from any prior report:

| # | ADR-0012 phase | State at HEAD | Evidence |
|---|---|---|---|
| 1 | Application Service Extraction | **Complete** | `desktop_app/application/analysis_service.py`; ET-054 evidence boundary; 11 tests |
| 2 | Resource Locator | **Complete at source level** | `desktop_app/resource_locator.py` (ET-056) + `AnalysisService` integration (ET-057); 42 + 16 tests; IR-051, IR-055, IR-056; **frozen binary end-to-end still Pending** |
| 3 | **Desktop Shell** | **Not started** | no GUI toolkit reference, no window, no event loop, no entry point exists anywhere in `desktop_app/` or `pyproject.toml` |
| 4 | Validation and Error Presentation | Not started | no presentation code exists |
| 5 | Report Preview and Export | **Write-side service only** | `desktop_app/application/export_service.py` (ET-055) exists; no preview or export **interaction** exists |
| 6 | PyInstaller Packaging | Not started | no `.spec`, `build/`, `dist/`, binary; no packaging tool installed; `pyproject.toml` has no `[build-system]` |
| 7 | Windows Smoke Test | Not started | no record exists |
| 8 | Security and SBOM | Not started | no record exists |
| 9 | Release Candidate and Publication | Not started | no v0.3.0 Release Gate section exists |

**Phase 3 is the first incomplete phase, and it is the gate for phases 4, 5, and 6.** Phase 4 has nothing to present into, phase 5 has no window to preview in, and phase 6 has no entry point to freeze — each is premature until a Shell and an entry point exist. This Work Order therefore addresses phase 3, and phase 3 only, at its **skeleton** level.

Three facts constrain the design before any code is written:

1. `AnalysisService`, `ExportService`, and `ResourceLocator` are already complete, GUI-agnostic, and fail-closed. The Shell's job is to **compose and present** them, never to re-implement, re-sequence, or wrap their logic (REQ-12219, REQ-12220).
2. ET-057 removed the last `Path(__file__).resolve().parents[N]` resource computation from `desktop_app/` outside the Locator's sanctioned single point. **The Shell must not reintroduce one**, and must not perform resource resolution of its own.
3. ET-054's pattern — implementation committed with no ET document — is prohibited from recurring (`tasks/ET-054-evidence-boundary.md` §10). This Work Order exists before any execution for exactly that reason.

## 2. Objective

Create the **minimum** Desktop Shell and application entry point that (a) can be launched deliberately by a user, (b) constructs `AnalysisService` and `ExportService` exactly once at an explicit composition root, (c) does nothing on import, (d) runs no analysis and writes no output at startup, and (e) fails closed and reports readably when startup-time resource resolution fails.

**This Work Order completes no user-facing workflow.** It does not implement input validation presentation, report preview, export interaction, packaging, or the pipeline thread model. It creates the seam those phases will each fill, and nothing beyond it.

## 3. Scope

### 3.1 Architecture Boundary

Presentation-layer skeleton plus one entry point, inside `desktop_app/` only. Tkinter (Python standard library) is the sole GUI toolkit (ADR-0012 D3, REQ-12201). No Contract, Schema, Runtime engine, API surface, CLI script, dependency, packaging artifact, or requirement text is created, changed, or authorized. The V1 stack (`evidence/`, `decision/`, `committee/`, `reports/`) is consumed **only** through `desktop_app.application`, never imported directly by Shell code.

**Out of bounds:** `war_pro/**` (ADR-0012 D1/D6, REQ-12202/12203/12218); `evidence/**`, `decision/**`, `committee/**`, `reports/**`; `scripts/**`; `config/**`; `schemas/**`; `templates/**`; `examples/**`; `pyproject.toml`; `wheelhouse/**`; every ADR and RCR; every `spec/**` document including the Requirements Catalog and the Traceability Matrix; and **every already-committed ET, IR, and GOV document without exception**.

### 3.2 In scope

1. A `desktop_app/shell/` package containing a minimal main window and a composition root.
2. `desktop_app/__main__.py` — the application entry point (`python -m desktop_app`).
3. Two new test modules covering composition, import inertness, startup behaviour, and the startup error boundary.
4. This Work Order, an Execution Record created at execution time, and IR-059 created by a separate reviewer.

## 4. Requirements mapping

Derived from RCR-007's normative text, not from the Catalog's range row. **A range row is not a licence to claim a range: each requirement below is classified individually.**

### 4.1 Directly implemented by this ET

| ID | Normative substance | How this ET discharges it |
|---|---|---|
| REQ-12201 | Tkinter is the GUI toolkit; no other toolkit added | The Shell's only GUI import is `tkinter` / `tkinter.ttk`; a static guard test rejects `PySide`, `PyQt`, `wx`, `kivy`, `customtkinter`, `pywebview`, and any web framework anywhere in `desktop_app/`. `pyproject.toml`'s eight-package closure is untouched |
| REQ-12202 | V1 stack reused exclusively; no `war_pro` import | Shell imports `desktop_app.application` only; static guard test asserts no `war_pro` import anywhere in `desktop_app/` |
| REQ-12203 | Never import or execute `war_pro.data.acquisition` | Same guard, named explicitly |
| REQ-12204 | No outbound network call in any owned code path | Static guard: no `urllib`, `http`, `socket`, `requests`, `ftplib`, `smtplib`, `asyncio` network API in `desktop_app/` |
| REQ-12219 | Presentation must not duplicate V1 business logic | The Shell computes no score, posture, stance, or artifact content; a test asserts the Shell module defines no pipeline-stage logic and calls only the application layer |
| REQ-12220 | Exactly one orchestration call site | The Shell holds a reference to one `AnalysisService` instance and never sequences stages itself; static guard asserts no direct `EvidencePipeline`, `DecisionEngine`, `WuzhiReviewCommittee`, or `MorningReportBuilder` import in `desktop_app/shell/**` or `desktop_app/__main__.py` |
| REQ-12222 | No external URL/process launch except by explicit user action | The skeleton contains no `webbrowser`, `os.startfile`, `subprocess`, or `ShellExecute` call at all; static guard test enforces absence |

### 4.2 Partially advanced (seam created, requirement not satisfied)

| ID | Advance | What remains |
|---|---|---|
| REQ-12206 | The single orchestration seam the full-pipeline guarantee will run through is wired and injected | No run is triggered; the unconditional four-stage execution is exercised in phase 4 |
| REQ-12207 | The error boundary that will halt a run at its failing stage exists, exercised for **startup** failures only | Per-stage halt presentation is phase 4 |
| REQ-12213 | The Shell adds **no** second resource-resolution path; the locator's single point stays single | Frozen binary end-to-end (phase 6/7) — REQ-12213 **remains Partially implemented** and this ET does not change that |

### 4.3 Verified by tests in this ET

REQ-12201, REQ-12202, REQ-12203, REQ-12204, REQ-12219, REQ-12220, REQ-12222 (static and behavioural guards); the import-inertness and fail-closed-startup properties in §12 and §14; REQ-12218's prohibition (no Knowledge Repository, TWSE, or network-dependent feature introduced).

### 4.4 Explicitly not satisfied by this ET

| ID | Reason |
|---|---|
| REQ-12205 | No input selection or parsing is implemented. The skeleton also introduces **no** alternative-input path, so the prohibition half is preserved while the positive half is unmet |
| REQ-12208 | Only startup failures are presented; general failure presentation is phase 4 |
| REQ-12209, REQ-12210, REQ-12211 | The write-side service exists (ET-055) but no export interaction, overwrite confirmation, or output-directory selection is implemented — phase 5 |
| REQ-12212 | Packaging is phase 6; **explicitly forbidden here** (§6, §8) |
| REQ-12213 (overall) | Frozen binary end-to-end unproven; **Pending** |
| REQ-12214, REQ-12215, REQ-12216, REQ-12217 | Checksum, Windows 11 smoke test, offline security review, unsigned-binary disclosure — phases 7, 8, 9; **Not implemented** and not advanced |
| REQ-12221 | **No threading is introduced.** The skeleton triggers no pipeline run, so a thread model would be unexercised code. Deferred to the phase that first runs a pipeline from the GUI |

### 4.5 Out of scope

REQ-12212 and REQ-12214..REQ-12217 are release/packaging requirements owned by later phases. REQ-12218 is a standing prohibition, preserved and test-guarded, not "implemented". No requirement outside REQ-12201..12222 is touched.

## 5. Required work

| # | Item | Requirement |
|---|---|---|
| W1 | `desktop_app/shell/__init__.py` | Package docstring and explicit re-exports only. **No side effect, no service construction, no `tkinter` root creation** |
| W2 | `desktop_app/shell/composition.py` | The composition root: one function that constructs `AnalysisService` and `ExportService` and returns them in a frozen dataclass. Called from `main()` only, never at import |
| W3 | `desktop_app/shell/main_window.py` | The minimal main window: receives already-constructed services by injection, sets a title, renders static placeholder content, and exposes an explicit `run()`/`start()` that enters the event loop. **No control that triggers analysis, export, or a file dialog** |
| W4 | `desktop_app/__main__.py` | The entry point (§10) |
| W5 | `tests/test_desktop_app_shell.py` | Composition, injection, import inertness, no-analysis-at-startup, no-output-at-startup, static boundary guards |
| W6 | `tests/test_desktop_app_shell_startup_errors.py` | Fail-closed startup: `ResourceError` handling, non-zero exit code, no event loop entered, no partial service used |
| W7 | Execution Record | §19 |
| W8 | IR-059 | §20, §21 — by a separate reviewer |

Widget inventory is deliberately minimal and capped: a root window, a title, one static label or read-only text area of placeholder content, and nothing else. **Adding any interactive control beyond window-close is out of scope.**

## 6. Non-goals

Explicitly **not** delivered, authorized, prepared, or implied:

- PyInstaller, any `.spec` file, `build/`, `dist/`, a packaged executable, a checksum, a Windows smoke test, a security review, an SBOM, an unsigned-binary/SmartScreen disclosure document, a Release Note, or any release-gate discharge.
- A complete report preview, a complete export interaction, an output-directory chooser, an overwrite-confirmation dialog, or an "open output folder/report" control.
- Input file selection, Raw Records validation, or validation-error presentation.
- Any threading, `asyncio`, worker pool, progress bar, or cancellation mechanism.
- Any change to `AnalysisService`, `ExportService`, `ResourceLocator`, `desktop_app/__init__.py`, or `desktop_app/application/__init__.py`. **No composition seam requires one:** every symbol the Shell needs — `AnalysisService`, `ExportService`, `AnalysisError`, `ExportError` — is already exported by `desktop_app.application`, and `ResourceError` is importable from `desktop_app.resource_locator`. IR-056 **O-4**'s re-export question is therefore **decided as not needed** for this ET and remains deferred; package exports **must not** be modified.
- Any new dependency, `pyproject.toml` edit, `[project.scripts]`, `[gui-scripts]`, or `[build-system]` entry. The entry point is `python -m desktop_app`, which needs none of them, and ADR-0008/RCR-001's exact eight-package closure stays exactly eight.
- Any Requirements Catalog or Traceability Matrix edit. **A later, separately authorized GOV item reconciles the registries after this ET** — the ET-057 → GOV-010 pattern, deliberately repeated rather than pre-empted, because an executing role must not edit the registry that judges it.
- Any new ADR or RCR. **If execution finds that the Shell cannot be built without a decision ADR-0012 has not made, execution SHALL stop and raise an RCR or ADR instead of proceeding** (§28).
- Any edit to a committed ET, IR, or GOV document. Retrospective rewriting of committed history is prohibited.
- Any `war_pro/` capability, network call, Knowledge Repository integration, or TWSE acquisition.
- Any push, tag, GitHub Release, or `wheelhouse/` entry, read, hash, stage, or commit.
- **ET-059 and every later ET are not authorized, not scoped, and not prepared by this document** (§24).

## 7. Authorized files

| File | Action |
|---|---|
| `desktop_app/shell/__init__.py` | **Create** |
| `desktop_app/shell/composition.py` | **Create** |
| `desktop_app/shell/main_window.py` | **Create** |
| `desktop_app/__main__.py` | **Create** |
| `tests/test_desktop_app_shell.py` | **Create** |
| `tests/test_desktop_app_shell_startup_errors.py` | **Create** |
| `tasks/ET-058-desktop-shell-skeleton-and-application-entry-point-work-order.md` | This file |
| `tasks/ET-058-desktop-shell-skeleton-and-application-entry-point-execution-record.md` | **Create** at execution time |
| `tasks/IR-059-et-058-desktop-shell-skeleton-and-application-entry-point-review.md` | **Create** — Independent Review, by a separate reviewer |

No other file may be created or modified. Module names above are binding; if execution concludes a different decomposition is better, that is a **deviation to be disclosed**, not a silent substitution, and the total may not exceed four production files.

## 8. Forbidden files (non-exhaustive, all enforced)

`desktop_app/__init__.py`; `desktop_app/application/**` (including `__init__.py`, `analysis_service.py`, `export_service.py`); `desktop_app/resource_locator.py`; every existing `tests/**` file; `evidence/**`; `decision/**`; `committee/**`; `reports/**`; `war_pro/**`; `scripts/**`; `config/**`; `schemas/**`; `templates/**`; `examples/**`; `pyproject.toml`; `requirements-et026.txt`; `wheelhouse/**`; `adr/**`; every `spec/**` file — including `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md`, `spec/02-engineering-standards.md`, and every `EDS` document; and **every pre-existing `tasks/**` document**, specifically `tasks/ET-054-evidence-boundary.md`, `tasks/ET-055-*`, `tasks/ET-056-*`, `tasks/ET-057-*`, `tasks/GOV-008-*`, `tasks/GOV-009-*`, `tasks/GOV-010-*`, `tasks/IR-048-*` through `tasks/IR-058-*`, and `tasks/RCR-007-*`. No `.spec`, `build/`, `dist/`, or binary artifact may be created anywhere.

## 9. GUI framework boundary

| Constraint | Rule |
|---|---|
| Toolkit | **Tkinter only** (`tkinter`, `tkinter.ttk`, `tkinter.messagebox` if needed for the startup error surface). ADR-0012 D3, REQ-12201 |
| Prohibited toolkits | PySide2/6, PyQt5/6, wxPython, Kivy, customtkinter, pywebview, Electron, any web framework, any local HTTP server, any WebView. Enforced by a static guard test over `desktop_app/` |
| Dependency closure | Unchanged at exactly eight packages. Tkinter is stdlib; **no `pyproject.toml` edit is authorized** |
| Widget scope | Root window + title + static placeholder content only (§5) |
| Themeing / DPI / icons / assets | Out of scope; no image, icon, font, or resource file is added |
| GUI import location | `tkinter` may be imported at module top level in `main_window.py` only. Importing the module must still create no root and enter no loop (§12) |
| Business logic in presentation | Prohibited (REQ-12219). The Shell may format a message; it may not compute one |

**ADR-0012 already decides this.** D3 names Tkinter and rejects PySide6/PyQt/wxPython/Kivy/Electron/web/WebView by name; D10 fixes the thread-model rule; D9 fixes the fail-closed error posture; D7 fixes resource resolution; D8 fixes output handling; D11 fixes external-launch rules. **No new ADR is required** for this ET. The remaining choices — module decomposition, the composition-root signature, the entry-point return contract, and the placeholder content — are **constrained implementation choices**, bounded by §10–§14 of this Work Order, none of which is architecturally hard to reverse.

## 10. Application entry-point contract

| # | Requirement |
|---|---|
| E1 | The entry point is `desktop_app/__main__.py`, invoked as `python -m desktop_app`. No console script, no `gui_scripts`, no `pyproject.toml` change |
| E2 | `__main__.py` contains **only** an import of the Shell's `main` callable and a `if __name__ == "__main__": raise SystemExit(main())` guard. No logic, no service construction, no argument parsing, no window |
| E3 | `main(argv: Sequence[str] \| None = None) -> int` is defined in the Shell package (not in `__main__.py`), returns an **integer exit code**, and never calls `sys.exit()` or `os._exit()` itself |
| E4 | `main()` returns `0` only when the window was successfully created and the event loop exited normally. Any startup failure returns a **non-zero** code (§14) |
| E5 | `main()` accepts an optional injection point for the window/root factory, so tests can drive every path without a display (§15). The injected default is the real Tk-based window |
| E6 | `main()` must not read `sys.argv` for behaviour beyond accepting `argv`; **no CLI flags, no config-path override, no `--help` surface** are introduced by this ET |
| E7 | Importing `desktop_app.__main__` must not execute `main()` — the `__name__` guard is mandatory and directly tested |
| E8 | `main()` never calls `print()` for normal operation; the only permitted stream write is the startup-failure message on `stderr` (§14) |

## 11. Dependency composition contract

| # | Requirement |
|---|---|
| C1 | Exactly **one** composition root exists: a single function in `desktop_app/shell/composition.py` that constructs `AnalysisService()` and `ExportService()` and returns them inside a frozen dataclass |
| C2 | It is called from `main()` only, **at call time**, never at module import, never at class-body evaluation, never as a default argument value |
| C3 | `AnalysisService` is constructed with **no explicit `config_dir`**, so ET-057's locator-supplied default is the path exercised. The Shell must **not** construct a `ResourceLocator`, must **not** pass a resource path, and must **not** compute `Path(__file__)...parents[N]` anywhere |
| C4 | The main window **receives** the composed services by constructor injection. It must not construct, import, or look up either service itself, and must not reach into `desktop_app.application.analysis_service` internals |
| C5 | Each service is constructed **exactly once** per `main()` invocation. A test asserts the construction count |
| C6 | The composition root performs no I/O of its own: no file read, no directory creation, no output write. Any resource access is whatever `AnalysisService.__init__` already does via the Locator |
| C7 | No module-level singleton, global cache, registry, or service locator is introduced. No `functools.lru_cache` on the composition root |
| C8 | No new abstraction layer, interface/protocol, factory hierarchy, or dependency-injection framework is introduced for a hypothetical future need |

## 12. Import-time side-effect prohibition

Importing **any** of `desktop_app`, `desktop_app.shell`, `desktop_app.shell.composition`, `desktop_app.shell.main_window`, or `desktop_app.__main__` must, on its own:

| # | Prohibited at import time |
|---|---|
| S1 | Creating a `Tk()` root, a `Toplevel`, or any widget |
| S2 | Entering `mainloop()` or any event loop |
| S3 | Constructing `AnalysisService`, `ExportService`, or `ResourceLocator` |
| S4 | Resolving, reading, stat-ing, or validating any filesystem resource |
| S5 | Reading `sys.frozen`, `sys._MEIPASS`, `sys.argv`, `os.environ`, or the current working directory |
| S6 | Writing any file, creating any directory, or emitting any output |
| S7 | Starting a thread, timer, or subprocess; opening a socket; making a network call |
| S8 | Executing `main()` |

This is the property ET-057 established for `AnalysisService` and it is **extended, not weakened, here**. It must be proven behaviourally — by importing the modules in an environment where a violation would fail (e.g. a frozen simulation whose resource root does not exist, and a monkeypatched `Tk` that raises on construction) — not merely asserted by grep. Module level may hold constants, type aliases, dataclass definitions, and function/class definitions, and nothing else.

## 13. Startup behaviour

| # | Requirement |
|---|---|
| B1 | Startup order is: `main()` → compose services → construct window with injected services → enter event loop |
| B2 | **No analysis is executed at startup.** `AnalysisService.analyze` and `.analyze_file` must not be called during startup — asserted with a spy |
| B3 | **No output is written at startup.** `ExportService.export` must not be called, and no file or directory is created anywhere — asserted with a spy and by comparing a temporary working directory before and after |
| B4 | **No file dialog, message box, or modal is opened on a successful startup**, and nothing is opened automatically on a timer or at idle (ADR-0012 D11, REQ-12222) |
| B5 | The window is created **before** the event loop is entered, and the event loop is entered exactly once |
| B6 | No external URL, browser, or process is launched (REQ-12222) |
| B7 | Startup must be deterministic: no randomness, no clock-dependent branch, no environment-variable-dependent branch |
| B8 | Closing the window exits the loop and returns `0` from `main()` |

## 14. Error boundary

| # | Requirement |
|---|---|
| X1 | The **only** exception handling permitted in this ET is a startup boundary in `main()` around composition and window construction. Nothing else may contain `try`/`except` |
| X2 | `ResourceError` from `AnalysisService.__init__` (missing/incomplete `config/`) must be **caught at that boundary, presented readably, and converted to a non-zero exit code**. ADR-0012 D9, REQ-12207/12208 |
| X3 | **Fail-closed:** no fallback config directory, no source-tree guess, no working-directory guess, no partially-constructed service, no empty-state window presented as ready. If composition fails, **no main window may be shown as operational and the event loop must not be entered** |
| X4 | The presented message must be derived from the caught exception's own message; it must not be replaced by a generic string, and it must not be silently swallowed (REQ-12208) |
| X5 | `ResourceError` must not be re-wrapped into a new exception type. **No new exception class is introduced by this ET** |
| X6 | Presentation of the startup failure is `stderr` plus, when a Tk root is available, one `messagebox.showerror`. The messagebox must be optional and injectable so the failure path is testable headlessly |
| X7 | `AnalysisError` and `ExportError` are **not** handled here — no run occurs, so a handler would be untestable dead code. They are phase 4's boundary |
| X8 | No bare `except:`, no `except Exception:` catch-all, and no logging framework is introduced |

## 15. Headless test strategy

| # | Requirement |
|---|---|
| T1 | **The suite must pass with no display and no window station.** Every required assertion is reachable through an injected fake root/window factory that records calls (`title`, `geometry`, `mainloop`, `destroy`) and creates nothing real |
| T2 | No test may enter a real `mainloop()`. Tests assert the fake recorded the call |
| T3 | At most **one** test may construct a real `Tk()` root, and it must be guarded so an environment that cannot create one **skips** rather than fails; the skip must be recorded as skipped, **never** counted as a pass |
| T4 | Import inertness (§12) is proven by re-importing the Shell modules with `Tk` monkeypatched to raise and with a frozen simulation whose resource root does not exist. If import resolved a resource or built a widget, the test fails |
| T5 | A static guard test asserts the boundaries in §4.1 over the `desktop_app/` sources: no `war_pro`, no non-Tkinter toolkit, no network module, no `subprocess`/`os.startfile`/`webbrowser`, no direct V1-engine import in Shell code, no `parents[` resource computation outside `resource_locator.py` |
| T6 | Tests must not create files outside `tmp_path`, must not touch `config/`, and must not require network access |
| T7 | `sys.modules` mutations must be **restored** — use `monkeypatch.delitem`/`setitem`, never a bare `del sys.modules[...]` (this closes IR-056 **O-5**'s pattern for new code; the existing test file is **not** modified by this ET) |
| T8 | Tests assert behaviour, not implementation detail: no assertion on private attribute names beyond what the injection points require |

## 16. Acceptance criteria

| # | Criterion | Verification |
|---|---|---|
| A1 | `python -m desktop_app` is a working entry point whose `main()` returns an int | Behavioural test with injected fake window |
| A2 | Importing `desktop_app.__main__` does not run `main()` | Import test |
| A3 | No import-time side effect (S1–S8) | §15 T4 behavioural tests |
| A4 | Exactly one composition root; each service constructed exactly once per `main()` | Construction-count test |
| A5 | Window receives services by injection and constructs neither | Static + behavioural test |
| A6 | Shell constructs no `ResourceLocator` and computes no `parents[N]` | `git grep -n "parents\[" -- desktop_app` unchanged at `resource_locator.py:5` and `:69`; `git grep -n "ResourceLocator" -- desktop_app/shell desktop_app/__main__.py` → no match |
| A7 | No analysis run and no output write at startup | Spy tests (B2, B3) |
| A8 | Startup `ResourceError` → readable message + non-zero exit, no window shown as ready, no event loop entered | Behavioural test with a failing locator/config root |
| A9 | Tkinter is the only GUI toolkit; no prohibited toolkit appears in `desktop_app/` | Static guard test + `git grep` |
| A10 | No `war_pro` import, no network API, no `subprocess`/`os.startfile`/`webbrowser` in `desktop_app/` | Static guard test + `git grep` |
| A11 | No direct V1-engine import in `desktop_app/shell/**` or `desktop_app/__main__.py` (REQ-12220) | Static guard test |
| A12 | `pyproject.toml` unchanged; dependency closure still exactly eight packages | `git diff --name-status`; `python -m pip check` |
| A13 | Existing production modules and existing test files byte-identical | `git diff --name-status` shows no path from §8 |
| A14 | Full suite: **335 + N passed, 1 skipped** (plus at most one new environment-conditional skip per T3), 2 pre-existing `jsonschema` warnings, where N is the number of new tests and **no existing test's outcome changed** | `pytest -q -rs` before and after |
| A15 | Changes confined to §7's nine paths; whitespace clean | `git diff --name-status`; `git diff --check` exit 0 |
| A16 | No `.spec`, `build/`, `dist/`, binary, checksum, smoke-test, security-review, SBOM, or disclosure artifact exists | `git ls-files`; `git status --short` |
| A17 | No Catalog, Matrix, ADR, RCR, or committed ET/IR/GOV document edited; no backdated artifact created | `git diff --name-status` |

## 17. Validation plan

### 17.1 Validation

| Check | Method |
|---|---|
| A1–A8 behaviour | `.venv\Scripts\python.exe -m pytest tests/test_desktop_app_shell.py tests/test_desktop_app_shell_startup_errors.py -q -rs` |
| A9–A11 boundaries | Static guard tests **plus** independent `git grep` over `desktop_app/`, both recorded |
| A12 dependency integrity | `.venv\Scripts\python.exe -m pip check` → `No broken requirements found.` |
| A13/A15/A17 scope | `git diff --name-status`; `git diff --stat`; `git diff --check` |
| A14 regression | §17.2 |
| A16 packaging absence | `git ls-files "*.spec" "build/*" "dist/*"` → empty |
| Frozen-simulation honesty | Any `sys.frozen`/`sys._MEIPASS` use in tests is **simulation**, and every record must say so. It is **not** a binary end-to-end demonstration |

Every count written into any record **must** come from a re-executed run in the executing session, never copied from this Work Order or any prior document.

### 17.2 Regression plan

| Item | Value |
|---|---|
| Pre-ET-058 baseline | **335 passed, 1 skipped**, 2 pre-existing `jsonschema.RefResolver` deprecation warnings (`tests/test_knowledge_repository_runtime.py:7`), independently re-executed and reproduced by IR-058 |
| Expected post-ET-058 | **335 + N passed** by addition only, `1` skipped (plus at most one new environment-conditional skip per T3), the **same 2** warnings, no new warning |
| Any change to an existing test's outcome | A **stop-and-investigate** condition, not a number to re-baseline |
| Skipped accounting | Skips are reported as skipped, never folded into the passed count |
| `python -m pip check` | `No broken requirements found.` |
| Focused suites | `test_desktop_app_analysis_service.py` 11, `..._resource_resolution.py` 16, `..._export_service.py` 17, `..._resource_locator.py` 42 passed + 1 skipped — all must remain unchanged |

## 18. Definition of Done

1. §5's W1–W6 implemented exactly, within §7's authorized paths, with no additional edit, reflow, or "while I was here" change.
2. A1–A17 all hold.
3. §17.2's regression expectation met, with counts re-executed in the executing session.
4. `python -m pip check` clean; `git diff --check` exit 0.
5. `git diff --name-status` confined to §7's paths; no path from §8 appears.
6. The Execution Record states plainly that REQ-12213 remains **Partially implemented**, that frozen binary end-to-end is **not** discharged, that REQ-12205/12208/12209/12210/12211/12212/12214..12217/12221 remain **not satisfied**, and that Desktop v0.3.0 remains **not release-ready**.
7. The Execution Record discloses every deviation from §5–§15 **at the point it occurs**, in a Deviations section that cross-references each disclosure rather than declaring "None" while describing one elsewhere (IR-056 **O-8**'s drafting lesson).
8. The Execution Record discloses its authorization source and does **not** claim this Work Order self-authorized (§19).
9. **IR-059 is produced by a reviewer separate from the executing role** (§21) and states its own independence status truthfully.
10. One commit. No push, no tag, no GitHub Release.
11. The Catalog and Matrix are left untouched, with the resulting registry staleness **named** in the Execution Record as work for a later authorized GOV item (§25).

## 19. Execution Record requirement

`tasks/ET-058-desktop-shell-skeleton-and-application-entry-point-execution-record.md` SHALL be created at execution time and SHALL contain:

1. The verified Repository baseline **before** any modification (root, branch, HEAD, parent, subject, `git status --short`, `v0.2.0^{}`, `origin/main`, ahead/behind).
2. The **authorization source**, stated explicitly, together with the fact that this Work Order was authored `Proposed — not authorized for execution` and did not acquire authority retroactively.
3. A statement of whether the Work Order's Status row was edited, and the executed state recorded somewhere a reviewer can verify. GOV-010's convention (leave the authored blob unedited; record execution here) is **preferred**; either choice must be disclosed, not left to inference.
4. The complete list of changed files with actions, matching the commit object.
5. W1–W6 item-by-item disposition.
6. Requirement-state table using §4's five categories — **no range-level claim**.
7. Re-executed validation results: focused counts, full regression, warnings, `pip check`, `git diff --check`, working-tree state.
8. A Deviations section per Definition of Done item 7.
9. Explicit statements that no packaging, binary, checksum, smoke test, security review, SBOM, disclosure, preview, or export interaction was created, and that ET-059 is not authorized.
10. Final Status `Complete — independent review pending`. **It may not record ET-058 as Closed**; closure requires IR-059.

## 20. Review requirement

`tasks/IR-059-et-058-desktop-shell-skeleton-and-application-entry-point-review.md` SHALL verify A1–A17 directly against the Repository and commit objects, treating this Work Order and the Execution Record as **objects under review rather than sources of truth**; SHALL re-execute the full suite rather than accept any reported count; SHALL confirm that no committed ET/IR/GOV document was edited and no backdated artifact created; SHALL confirm no over-claim of any requirement; and SHALL record ET-059 as **Not authorized** and Push/Tag/Release as **Not ready**.

## 21. Independent review requirement

IR-059 SHALL be produced by a reviewer **separate from the executing role**, and SHALL state its own independence status plainly — session-level or organization-independent — claiming no more than is true, following the IR-055 → IR-056 and IR-057 → IR-058 precedent. **If IR-059 is session-level, ET-058 remains `Complete — independent review pending` and a further organization-independent review (IR-060) is required for closure.** An author does not become independent of their own work by reviewing it.

## 22. Commit boundary

One commit containing exactly the §7 paths. Suggested subject: `feat(desktop): add shell skeleton and application entry point`.

Each path is staged **individually**; `git add -A` and `git add .` are prohibited. **No push. No tag. No GitHub Release. No `wheelhouse/` entry, read, hash, stage, or commit. No amend, squash, or rebase of any existing commit.**

## 23. Push / Tag / Release prohibition

**No push. No tag. No GitHub Release.** `main` is ahead 11 / behind 0 of `origin/main`, which remains at `v0.2.0` (`e8e906ec94ffb15f0606f0400c67a2b3685e8c35`). No push authorization exists anywhere in the Repository, and this Work Order grants none. IR-058's release blockers **RB-1..RB-11 all stand**: frozen binary end-to-end unproven, no packaging, no checksum, no Windows 11 smoke test, no security review, no SBOM, no unsigned-binary disclosure, no release gate, REQ-12214..12217 not implemented, and no push authorization. Completing this ET discharges **none** of them — it makes RB-2 (no Desktop Shell/GUI/entry point) *partially* addressable at source level only, and no record produced by this work may imply more.

## 24. ET-059 prohibition

**ET-059 is not authorized, not scoped, not derived, not prepared, and not started.** The identifier returns no hit anywhere in the tree. This Work Order creates no ET-059 Work Order and no preparation of one, and nothing in it may be read as authorizing, scoping, or implying any subsequent ET — including phase 4 (Validation and Error Presentation), phase 5 (Report Preview and Export), phase 6 (PyInstaller Packaging), or the GOV item that will reconcile the registries afterwards.

## 25. Requirement-state reporting constraints

No record produced under this Work Order may:

- record REQ-12213, REQ-12201..12222, or v0.3.0 as satisfied, verified, closed, complete, fully implemented, binary-verified, or release-ready;
- describe a `sys.frozen`/`sys._MEIPASS` simulation as a frozen **binary** end-to-end demonstration;
- promote REQ-12205, REQ-12208, REQ-12209, REQ-12210, REQ-12211, REQ-12212, REQ-12214, REQ-12215, REQ-12216, REQ-12217, or REQ-12221 beyond §4.4;
- claim a range-level state for REQ-12201..12222 from a single row or bullet;
- retrospectively close any requirement, ET, IR, or GOV item;
- modify the Requirements Catalog or the Traceability Matrix, or claim they were reconciled by this ET. **They will be stale after this commit** — exactly the ET-057 → GOV-010 situation — and that staleness SHALL be named in the Execution Record as work reserved for a later, separately authorized GOV item, not fixed here;
- claim any authorization for packaging, push, tag, or Release.

## 26. Runtime Boundary (`EDS-RUNTIME-001`)

| Capability | Status |
|---|---|
| AI / LLM | Not added |
| Decision / Recommendation / Scoring | **Not added** — the Shell computes nothing (REQ-12219) |
| Repository / Search | Not added |
| Scheduler / Background Job | **Not added** — no thread, timer, or async loop (§6) |
| Database / Cache | Not added |
| Network Call / Crawler / External API | **Not added** (REQ-12204, REQ-12218) |
| GUI / Presentation | **Added — minimal, Tkinter only**, per ADR-0012 D3 and REQ-12201. This is the one capability this ET introduces |
| Packaging / Build tooling | **Not added** (REQ-12212 deferred) |
| External process / URL launch | **Not added** (REQ-12222) |

## 27. Backward Compatibility

No Contract, Schema, API, file format, CLI, or existing public Python surface changes. `AnalysisService`, `ExportService`, `ResourceLocator`, `AnalysisResult`, `AnalysisError`, `ExportError`, `ResourceError`, and every existing package export are untouched, so no existing consumer — including the four `scripts/*.py` CLI entry points and every existing test — can observe a behavioural difference. The dependency closure is untouched at exactly eight packages. The only addition is a new, previously non-existent surface: `desktop_app.shell` and `python -m desktop_app`.

## 28. Architecture Impact

**None beyond executing an already-Accepted decision.** ADR-0012 remains Accepted and unmodified; RCR-007 remains Approved and unmodified. D3 already fixed the toolkit, D9 the fail-closed posture, D10 the thread rule (deferred, not contradicted, by §4.4), D7 resource resolution, D8 output handling, and D11 external launches. **No new ADR or RCR is required.**

If execution reveals that the Shell cannot be built without a decision ADR-0012 has not made — a different toolkit, a new dependency, a `pyproject.toml` change, a modification to an existing production module, or a departure from D7/D9/D10/D11 — **execution SHALL stop** and raise an RCR or ADR instead of proceeding.

## 29. Explicit prohibitions

No modification to any existing production module, test file, ADR, RCR, EDS document, `pyproject.toml`, dependency, Requirements Catalog, Traceability Matrix, or committed ET/IR/GOV document. No new ADR or RCR. No backdated or retrospective artifact. No PyInstaller, `.spec`, `build/`, `dist/`, binary, checksum, smoke test, security review, SBOM, or disclosure document. No complete report preview and no complete export interaction. No threading. No network call. No `war_pro` import. No external process or URL launch. No new dependency or entry in `[project.scripts]`/`[gui-scripts]`/`[build-system]`. No `wheelhouse/` entry, read, hash, stage, or commit. No push, no tag, no GitHub Release. No ET-059 Work Order and no preparation of one. No record claiming REQ-12213, REQ-12201..12222, or v0.3.0 is complete, satisfied, verified, closed, or release-ready.

## Traceability

ET-058 (this Work Order, **Proposed — not authorized for execution**); ADR-0012 (**Accepted**, unmodified) **D1/D2/D3/D6/D7/D8/D9/D10/D11** and its Phase K sequence item 3; RCR-007 (**Approved**, unmodified) REQ-12201, REQ-12202, REQ-12203, REQ-12204, REQ-12219, REQ-12220, REQ-12222 directly, REQ-12206/12207/12213 partially, REQ-12205/12208/12209/12210/12211/12212/12214/12215/12216/12217/12221 explicitly not satisfied, REQ-12218 preserved as a prohibition; DOC-004 **v1.12.0** (Catalog, **unmodified by this ET** — reconciliation reserved for a later GOV item); `spec/governance/traceability-matrix.md` (GOV-001, **unmodified by this ET**); GOV-008 (Complete, IR-048); GOV-009 (Closed, IR-052/IR-053/IR-054); GOV-010 (**Closed**, IR-057 session-level, IR-058 organization-independent, commit `756b6d16d3ad9dbc09bc96ae9b172e5f0ca66261`); ET-054 (**evidence boundary** — no Work Order, Execution Record, or Independent Review exists; §10 of that record forbids repeating its pattern); ET-055 (`936a61d`, IR-049); ET-056 (`e524ece`, IR-050, IR-051); ET-057 (**Closed**, `eece362`, IR-055 session-level, IR-056 organization-independent); IR-056 **O-4** (`ResourceError` re-export — decided as not needed here, deferred) and **O-5** (`sys.modules` restoration — applied to new tests only); IR-058 **RB-1..RB-11** (all standing) and **O-1/O-2** (Work Order status and authorization-provenance conventions, addressed by §19 item 3); ET-058 Execution Record (planned); IR-059 (planned independent review); ET-059 (**not authorized, not scoped, not derived, not prepared**); EDS-ET-001, EDS-LC-001, EDS-TRACE-001, EDS-RUNTIME-001, EDS-IR-001.
