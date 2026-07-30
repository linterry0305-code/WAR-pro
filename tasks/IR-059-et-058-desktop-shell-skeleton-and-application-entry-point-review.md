# IR-059 - ET-058 Desktop Shell Skeleton and Application Entry Point Review

| Field | Value |
|---|---|
| Status | **Approved with Observation** |
| Date | 2026-07-30 |
| Scope | Review of ET-058: the four new `desktop_app/` production files, the two new test modules, the ET-058 Work Order, and the ET-058 Execution Record |
| Review independence | **Session-level review only.** Produced in the same working session, by the same agent, that authored the ET-058 Work Order and executed the implementation. Every claim below was re-verified against files, `git` output, `ast` analysis, and re-executed tests rather than accepted from the Execution Record — but this is **not** organizational independence, and this document does not claim it. See "Independence limitation" |

## Independence limitation — read before relying on this review

| Claim | Actual status |
|---|---|
| Produced in a different working session from the ET-058 execution | **No.** Same session |
| Reviewer did not author the ET-058 Work Order | **No.** The same agent authored it |
| Reviewer did not perform the implementation | **No.** The same agent wrote all four production files and both test modules |
| Evidence re-derived rather than inherited | **Yes.** The suite was re-executed, every static guard re-run through `ast`, every `git` observation re-taken; the Work Order and Execution Record are treated as objects under review, not as sources |
| Supplies organizational independence | **No.** An author does not become organizationally independent of their own work by writing a review of it |

**ET-058's Work Order §7 W8, §20, and §21 require a reviewer separate from the executing role. This review does not satisfy that control**, and the Execution Record discloses the same at its §18 **D-6**. Definition of Done item 9 therefore remains **open**.

**A separate-party review — the next available identifier is `IR-060`, for which no document exists; the identifier appears in the tree only as the forward requirement in ET-058 Work Order §21 and in the two records of this execution — is required for organization-independent closure of ET-058.** The precedents are the two just completed: IR-055 (session-level) → IR-056 (organization-independent) for ET-057, and IR-057 (session-level) → IR-058 (organization-independent) for GOV-010. This is recorded as Observation **O-1** and deliberately **not** as a discharged control. Until IR-060 exists, ET-058's status is `Complete — independent review pending`, never `Closed`.

## 1. Baseline

| Check | Observed | Result |
|---|---|---|
| Repository root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` | **Match** |
| Branch | `main` | **Match** |
| HEAD at execution start | `756b6d16d3ad9dbc09bc96ae9b172e5f0ca66261` | **Match** |
| Parent | `e4160834bcef33e2014f03fe6090112866184367` | **Match** |
| Subject | `docs(ir-058): close gov-010 independent review` | **Match** |
| Working tree at start | `?? tasks/ET-058-…-work-order.md`, `?? wheelhouse/` | **Match** |
| `v0.2.0^{}` / `origin/main` | both `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` | **Match** |
| Divergence | ahead 11, behind 0 | **Match** |
| Tag at HEAD | none | **Match** |

## 2. Authorization

| Check | Result |
|---|---|
| `ET-058` identifier unclaimed before this work | **Pass** — every prior occurrence in the tree is a prohibition; no `ET-058` document existed |
| Work Order authored `Proposed — not authorized for execution` | **Pass** — and it remains so in the staged blob; the Status row was not edited |
| Authorization source recorded and external | **Pass** — Execution Record §2 names the 2026-07-30 ET-058 execution instruction and states in terms that the Work Order did not acquire authority retroactively |
| Authorization independently verifiable from the Repository | **No** — and the Execution Record says so, restating IR-058's Observation O-2 rather than glossing it. Recorded here as **O-2** |
| Fifteen required controls present in the Work Order | **Pass** — verified section by section against the 414-line document itself, not against the Execution Record's control table |
| Execution stayed inside Work Order §7 | **Pass** — see §3 |

## 3. Commit scope

`git status --short` before staging showed exactly nine new paths and no modification:

| Path | Action | Authorized by |
|---|---|---|
| `desktop_app/shell/__init__.py` | `A` | Work Order §7 W1 |
| `desktop_app/shell/composition.py` | `A` | §7 W2 |
| `desktop_app/shell/main_window.py` | `A` | §7 W3 |
| `desktop_app/__main__.py` | `A` | §7 W4 |
| `tests/test_desktop_app_shell.py` | `A` | §7 W5 |
| `tests/test_desktop_app_shell_startup_errors.py` | `A` | §7 W6 |
| `tasks/ET-058-…-work-order.md` | `A` | §7 |
| `tasks/ET-058-…-execution-record.md` | `A` | §7 W7 |
| `tasks/IR-059-…-review.md` | `A` | §7 W8 |

| Exclusion | Verification | Result |
|---|---|---|
| `analysis_service.py`, `export_service.py`, `resource_locator.py` unmodified | absent from `git diff --stat`; byte-identical | **Pass** |
| `desktop_app/__init__.py`, `desktop_app/application/__init__.py` unmodified | absent — IR-056 O-4's re-export question stays deferred | **Pass** |
| Existing `tests/**` unmodified | absent | **Pass** |
| Requirements Catalog, Traceability Matrix unmodified | absent | **Pass** |
| ADRs, RCRs unmodified | absent | **Pass** |
| ET-054/055/056/057, GOV-008/009/010, IR-048..IR-058 unmodified | absent | **Pass** |
| `pyproject.toml` unmodified | absent | **Pass** |
| No `.spec`, `build/`, `dist/`, binary, checksum, SBOM, disclosure | none exists in the tree | **Pass** |
| No `ET-059` artifact | no such file exists | **Pass** |
| `wheelhouse/` | absent from the commit; still `?? wheelhouse/` | **Pass** |

`git diff --stat` over tracked files is **empty**: this change is purely additive.

## 4. Tkinter-only compliance and dependency changes

| Check | Result |
|---|---|
| Only Tkinter is imported as a GUI toolkit | **Pass** — an AST test asserts, over **every** `desktop_app/**/*.py`, that a file imports `tkinter` **if and only if** it is `main_window.py` |
| No prohibited toolkit anywhere | **Pass** — no `PySide2/6`, `PyQt5/6`, `wx`, `kivy`, `customtkinter`, `webview` import in `desktop_app/`; the only textual occurrences are the `main_window.py` docstring sentence recording that ADR-0012 D3 rejects them |
| No new dependency | **Pass** — `pyproject.toml` untouched; the ADR-0008 / RCR-001 closure is still exactly eight pinned packages; `pip check` reports `No broken requirements found.` |
| No packaging entry introduced | **Pass** — no `[build-system]`, `[project.scripts]`, `[gui-scripts]`, or `pyinstaller` string in `pyproject.toml`, asserted by test |
| Tkinter availability | **Confirmed** — `TkVersion 8.6` under Python 3.14.2 in `.venv` |

## 5. Import inertness — shell and entry point

Re-verified behaviourally, not by reading the source.

| Property | Independent verification | Result |
|---|---|---|
| No `Tk` root at import | `tkinter.Tk` replaced by a raiser; `desktop_app.shell`, `.composition`, `.main_window` re-imported from scratch — clean | **Pass** |
| No `Tk` root when importing the entry point | same, for `desktop_app.__main__` | **Pass** |
| No event loop at import | `tkinter.Misc.mainloop` replaced by a raiser; all four modules re-imported — clean | **Pass** |
| No `AnalysisService` at import | class replaced by a raiser on the application package, `composition` re-imported — clean | **Pass** |
| No `ExportService` at import | same | **Pass** |
| No resource resolution at import | frozen simulated with `sys._MEIPASS` deleted and `sys.executable` pointed at a resource-free directory; all four modules re-imported — no `ResourceError`, which import-time resolution would have raised | **Pass** |
| `main()` not executed at import | `desktop_app.shell.main` replaced by a raiser; `desktop_app.__main__` imported — clean | **Pass** |
| Module-level code shape | Independent AST scan: module-level calls are **none** in `shell/__init__.py`, `composition.py`, `main_window.py`; `__main__.py`'s only two (`SystemExit`, `main`) are inside its `if __name__ == "__main__"` guard, whose shape is itself asserted | **Pass** |
| `sys.modules` hygiene | every fresh-import test uses `monkeypatch.delitem`, so the module table is restored on teardown (IR-056 O-5's pattern not repeated) | **Pass** |

## 6. Dependency composition and injection

| Check | Independent verification | Result |
|---|---|---|
| One composition root | `build_services()` is the only constructor site; `main()` calls it once | **Pass** |
| Exactly one `AnalysisService` per startup | construction-counting double: `len == 1` | **Pass** |
| Exactly one `ExportService` per startup | construction-counting double: `len == 1` | **Pass** |
| Both injected into the same window | `windows[0].services.analysis is analyses[0]` and `…export is exports[0]` — identity, not equality | **Pass** |
| Window does not rebuild services | counts remain `(1, 1)` after startup, and `main_window.py`'s code references neither class (its only mention is a `TYPE_CHECKING` annotation import, which never executes) | **Pass** |
| Injection seam replaceable in tests | a custom `services_factory` is honoured while both real classes are replaced by raisers — the window receives the supplied bundle identically | **Pass** |
| No second config resolver | `AnalysisService` is constructed with recorded args `()` and kwargs `{}`, so the locator-supplied default (ET-057) is the exercised path; AST scan finds no `ResourceLocator`, `parents`, `cwd`, `getcwd`, `_MEIPASS`, `frozen`, or `executable` in any of the four new files | **Pass** |
| Bundle is frozen | `ApplicationServices` is a frozen dataclass; assignment raises | **Pass** |
| No speculative abstraction | one dataclass, one factory function, one window class, one entry point; no Protocol, registry, singleton, or DI framework | **Pass** |

## 7. Startup behaviour and the event-loop boundary

| Check | Result |
|---|---|
| Successful startup creates one root and one window, and the window gets that root | **Pass** |
| Event loop entered exactly once | **Pass** — `window.start_calls == 1`, `root.mainloop_calls == 1` |
| No auto-analysis | **Pass** — the doubles raise from `analyze`/`analyze_file`; a clean `EXIT_OK` is positive proof neither ran |
| No auto-export | **Pass** — the double raises from `export`; additionally a startup run with cwd set to an empty `tmp_path` leaves that directory empty |
| Returns `0` after the loop returns | **Pass** |
| Root **not** destroyed on success | **Pass** — cleanup is the failure path's responsibility; asserted explicitly rather than left ambiguous |
| No CLI surface | **Pass** — `main(["--anything", "--at-all"])` behaves identically; `sys.argv` is never read |
| Loop failure not converted into success | **Pass** — an exception raised from `window.start()` propagates out of `main()`; the boundary covers startup only |

## 8. Startup failure handling, cleanup, and fail-closed behaviour

| Check | Independent verification | Result |
|---|---|---|
| Failing composition root → failure exit, no GUI | `EXIT_STARTUP_FAILED`, no root, no window, one reported message | **Pass** |
| `AnalysisService` construction failure → no window, no loop | asserted in two separate tests | **Pass** |
| `ExportService` construction failure → no window | asserted; the already-built analysis double is not used for anything | **Pass** |
| Window construction failure → root destroyed exactly once, loop never entered | `destroy_calls == 1`, `mainloop_calls == 0`, exit code non-zero | **Pass** |
| Root factory failure → failure exit, no window, no destroy attempted | **Pass** |
| No fallback, no CWD or source-tree guess | with the **real** services under a frozen simulation with no packaged resources: failure exit, no window, and the reported message provably does not contain the repository root path; the working directory stays empty | **Pass** |
| Message is the exception's own text | `["bad weights"]`, `["Required config file(s) missing"]` — verbatim `str(exc)` | **Pass** |
| Reporter writes exactly one readable `stderr` line and nothing to `stdout` | verified with `capsys` | **Pass** |
| No new exception hierarchy | ET-058 defines no exception type; `ResourceError` is neither re-wrapped nor swallowed | **Pass** |
| Not a catch-all | `STARTUP_FAILURES` is an enumerated tuple; a `RuntimeError` from a constructor **propagates** out of `main()`, asserted | **Pass** |
| Failure runs no analysis and writes nothing | the doubles' work methods raise; a failed startup leaves an empty cwd | **Pass** |

## 9. Headless test adequacy

| Check | Result |
|---|---|
| No test creates a real `Tk` root | **Pass** — verified by reading both modules: every path goes through fake root/window/service/reporter doubles |
| No test enters a real event loop | **Pass** — fake roots count `mainloop()` calls |
| No dependency on a display, `DISPLAY`, sleeps, screenshots, or pixel assertions | **Pass** |
| Static guards analyse code, not prose | **Pass, and this is the right call** — the guards use `ast`, so a docstring naming a prohibited construct while asserting its absence can neither satisfy nor break them. A raw-text grep would have produced false failures on exactly the sentences that document the prohibitions |
| Coverage boundary | **Disclosed, not hidden** — `build_placeholder_content`'s two real `ttk` statements are exercised by no test, because the executing instruction forbids opening a real window in tests. Recorded as **O-3**; the Execution Record discloses the same at D-3/D-4 |

## 10. Test results — re-executed in this review

| Suite | Recorded | **Re-executed** | Result |
|---|---|---|---|
| `tests/test_desktop_app_shell.py` | 102 passed | **102 passed** | **Match** |
| `tests/test_desktop_app_shell_startup_errors.py` | 14 passed | **14 passed** | **Match** |
| ET-058 focused total | 116 passed | **116 passed** | **Match** |
| `tests/test_desktop_app_analysis_service.py` | 11 passed | **11 passed** | **Match — unchanged** |
| `tests/test_desktop_app_analysis_service_resource_resolution.py` | 16 passed | **16 passed** | **Match — unchanged** |
| `tests/test_desktop_app_export_service.py` | 17 passed | **17 passed** | **Match — unchanged** |
| `tests/test_desktop_app_resource_locator.py` | 42 passed, 1 skipped | **42 passed, 1 skipped** | **Match — unchanged** |
| Full regression | 451 passed, 1 skipped, 2 warnings | **451 passed, 1 skipped, 2 warnings** | **Match** |
| `pip check` | clean | **`No broken requirements found.`** | **Match** |
| `git diff --check` | exit 0 | **exit 0** | **Match** |

Arithmetic: 335 (pre-ET-058 baseline, re-established by IR-058) + 116 = **451**. The suite grew by addition only; **no existing test's outcome changed**, the single skip is the pre-existing symlink case (`tests/test_desktop_app_resource_locator.py:212`, *symlink creation not permitted in this environment*) counted as skipped and **never** as passed, and the two warnings are the same pre-existing `jsonschema.RefResolver` deprecations from `tests/test_knowledge_repository_runtime.py:7`. No new skip and no new warning were introduced. No test was modified to make anything pass; no existing test file was touched at all.

## 11. Existing-behaviour protection

| Protected contract | Verification | Result |
|---|---|---|
| `AnalysisService` constructor contract | file byte-identical; its 11 tests pass unchanged | **Pass** |
| `AnalysisService` four-stage pipeline and `AnalysisError` chaining | untouched | **Pass** |
| `AnalysisService` explicit `config_dir` priority | untouched; its 16 integration tests pass unchanged | **Pass** |
| `ResourceLocator` fail-closed behaviour and single frozen-detection point | untouched; 42 passed, 1 skipped unchanged | **Pass** |
| `ExportService` overwrite protection and staged writes | untouched; 17 passed unchanged | **Pass** |
| Existing package imports (`desktop_app`, `desktop_app.application`) | unmodified; a new sibling package was added, nothing re-exported or renamed | **Pass** |
| Four `scripts/*.py` CLI paths and the V1 engines | untouched | **Pass** |

## 12. Requirement reporting discipline

| Check | Result |
|---|---|
| Claims limited to the permitted set | **Pass** — Execution Record §16 claims exactly: shell skeleton Implemented, entry point Implemented, composition root Implemented, import inertness Verified, fail-closed seam Verified, headless startup Verified, Tkinter use Verified |
| REQ-12213 still `Partially implemented` | **Pass** — stated, with frozen binary end-to-end explicitly Pending and the simulation explicitly disclaimed as not a binary demonstration |
| REQ-12214..12217 not advanced | **Pass** — recorded Not implemented; no checksum, smoke test, security review, SBOM, or disclosure exists in the tree, and none is claimed |
| REQ-12221 not claimed | **Pass** — no threading introduced; recorded Not implemented with the reason (unexercised code) |
| No complete workflow / preview / export UI / packaging / release claim | **Pass** — each explicitly recorded unsatisfied |
| Registry staleness named, not fixed | **Pass** — Execution Record §16 states DOC-004 v1.12.0 and the Matrix now understate the tree and reserves reconciliation for a later authorized GOV item, repeating the ET-057 → GOV-010 pattern deliberately. **No Catalog or Matrix edit was made** |
| Placeholder text over-claims nothing | **Pass** — a test asserts the window's own text says the later stages are *not implemented* and contains no "packaged", "release", "installer", or "verified" claim |

## 13. Findings

**Blocking findings:** None. **Defects:** None. **Conditions:** None.

**Non-blocking observations:**

| ID | Observation |
|---|---|
| **O-1** | **Independence limitation.** This review is session-level: the same agent authored the Work Order, wrote the implementation, and wrote this review. Work Order §7 W8 / §20 / §21 require a separate reviewer, so that control is **not discharged** and Definition of Done item 9 remains open. **IR-060** — a separate-party, organization-independent review — is required before ET-058 may be recorded as Closed. Both this document and the Execution Record say so rather than implying otherwise |
| **O-2** | **Authorization provenance is not Repository-verifiable.** The external ET-058 execution instruction is not a tracked artifact, so an auditor can confirm only that the Work Order disclaims self-authorization and that the Execution Record asserts an external authorization. Structural to this Repository's model (IR-058 O-2), correctly restated rather than glossed; not an ET-058 defect |
| **O-3** | **One production path is unexercised by the suite:** the two `ttk` statements inside `build_placeholder_content`. This follows directly from the instruction that tests must not open a real window, and from the `content_builder` seam that made the window's contract testable without one. It will first execute when the application is actually launched. A future stage that touches the widget tree should cover it — ideally with a guarded real-`Tk` test if the environment rule is ever relaxed |
| **O-4** | **`python -m desktop_app` was never launched.** Entry-point wiring is evidenced by `importlib.util.find_spec` resolution, an AST shape assertion, and behavioural tests of `main()` through its seams — not by observing a window. The Execution Record states this plainly (§7). The first real launch remains unperformed work, and no record may present it as done |
| **O-5** | **`main()` carries four factory seams.** Each is required by a test the instruction mandated (composition-root replacement, root failure, window failure, exact message capture), and all default to production callables, so behaviour is unaffected. It is nonetheless four injection points in a fifteen-line function, and a later stage should resist adding a fifth without a test that needs it |
| **O-6** | **`main()` lives in `composition.py`.** The Work Order described that module as the composition root and required `main()` merely to be "in the Shell package". Co-locating them avoided a fourth production file; the alternative — a `startup.py` — would have been outside the authorized file list. Disclosed as D-1 rather than absorbed; no action needed, but a future stage may prefer to split them as the startup path grows |
| **O-7** | **The registries are now stale, by design.** DOC-004 v1.12.0 and the Traceability Matrix do not mention `desktop_app/shell/`, `desktop_app/__main__.py`, or the two new test modules. This is the third occurrence of the same structural pattern (ET-054/055/056 → GOV-009, ET-057 → GOV-010, ET-058 → next GOV). The pattern is correct — an executing role must not edit the registry that judges it — but the reconciliation item should be raised promptly rather than allowed to drift, and it must not be folded into ET-059 |
| **O-8** | **`GUI_STARTUP_ERRORS` is indexed positionally in tests** (`composition.GUI_STARTUP_ERRORS[0]`) to raise a `TclError` without importing `tkinter` into the startup-error test module. It reads slightly obliquely and would need updating if the tuple ever gains a member. Cosmetic; no behavioural risk |

## 14. Decision

```
Approved with Observation
```

ET-058 built the smallest thing that could satisfy ADR-0012's third phase and stopped there. The window is a title and one label; the entry point is an import and a guard; the composition root is one function returning a frozen pair. Import creates no window, resolves no resource, and constructs no service — each proven by an import that would have failed had the prohibition been broken, not by a grep. Startup runs no analysis and writes no artifact, proven by doubles that raise if asked. Startup failure destroys any root it created, reports the exception's own words, returns a non-zero code, never enters the event loop, and never substitutes a fallback path — including under a frozen simulation with the real services, where the message provably contains no repository-root guess. Nothing outside the nine authorized paths was touched: no existing production module, no existing test, no ADR, RCR, Catalog, Matrix, `pyproject.toml`, or committed ET/IR/GOV document. 116 new tests pass, the pre-existing 335 are unchanged, and the delta is addition only.

Eight observations are recorded. None is blocking. The one that matters for closure is O-1.

| Assessment | Verdict |
|---|---|
| Authorization compliance | **Pass** |
| Scope confinement | **Pass** |
| Tkinter-only compliance | **Pass** |
| No new dependency | **Pass** |
| Import inertness (shell and entry point) | **Pass** |
| Dependency composition and injection | **Pass** |
| No auto-analysis / no auto-export | **Pass** |
| Event-loop boundary | **Pass** |
| Startup failure cleanup and fail-closed behaviour | **Pass** |
| No second config resolver; no CWD/`parents` fallback | **Pass** |
| Headless test adequacy | **Pass** — with O-3's disclosed coverage boundary |
| Focused and full regression | **Pass** |
| No packaging artifact | **Pass** |
| No Catalog / Matrix change | **Pass** |
| Requirement-reporting discipline | **Pass** |
| Backward compatibility | **Pass** |
| Organization-independent review | **Not satisfied** — see O-1 |

## 15. Status statements

| Item | Status |
|---|---|
| ET-058 | **Complete — independent review pending.** Not Closed |
| REQ-12213 | **Partially implemented** — frozen binary end-to-end Pending |
| REQ-12205, 12208, 12209, 12210, 12211, 12212, 12221 | **Not satisfied** |
| REQ-12214..REQ-12217 | **Not implemented** |
| ET-057 | **Closed** (by IR-056; unchanged by this work) |
| GOV-010 | **Closed** (by IR-058; unchanged by this work) |
| ET-059 | **Not authorized, not scoped, not derived, not started** |
| Desktop v0.3.0 release | **Not ready** — RB-1..RB-11 standing; RB-2 advanced at source level only |
| Push | **Not ready** — not performed |
| Tag | **Not ready** — not performed |
| GitHub Release | **Not ready** — not performed |

## 16. Required follow-up

| ID | Item | Owner |
|---|---|---|
| **F-1** | **IR-060** — organization-independent review of ET-058, required to discharge Work Order §21 and close ET-058 (O-1) | A separate reviewer |
| **F-2** | **Catalog / Matrix reconciliation after ET-058** (O-7) — record the Shell skeleton, the entry point, and the two new test modules; do **not** fold this into any ET | A separate authorized GOV Work Order — **not authorized here** |
| **F-3** | **Validation and Error Presentation** (ADR-0012 phase 4), which is where REQ-12205/12208 and the REQ-12221 thread model belong | A future ET — **not authorized here** |
| **F-4** | **Report Preview and Export interaction** (phase 5), REQ-12209/12210/12211's UI side | A future ET — **not authorized here** |
| **F-5** | **First real launch and widget-path coverage** (O-3, O-4) — exercise `build_placeholder_content` and observe a real window | Whichever future authorized stage first needs a running GUI |
| **F-6** | **Governance-hygiene item** carried forward unclosed: IR-054 O-1/O-2, IR-058 O-4 (Matrix metadata `Version 1.0.0` versus revision row `2.8.0`, now five governance items stale) | A separate authorized GOV Work Order |

## Traceability

IR-059 (this review, **session-level, not organizationally independent**); IR-060 (required for organization-independent closure — **not authorized here**); ET-058 Work Order (**Proposed — not authorized for execution**, unedited) and Execution Record (**Complete — independent review pending**); ADR-0012 (**Accepted**, unmodified) **D3/D7/D9/D10/D11** and Phase K item 3; RCR-007 (**Approved**, unmodified) REQ-12201/12202/12203/12204/12219/12220/12222 directly, REQ-12206/12207/12213 partially, REQ-12205/12208/12209/12210/12211/12212/12214..12217/12221 unsatisfied, REQ-12218 preserved; DOC-004 **v1.12.0** and `spec/governance/traceability-matrix.md` (GOV-001) — both **unmodified and now stale** (O-7); GOV-008 (Complete, IR-048); GOV-009 (Closed, IR-054); GOV-010 (**Closed**, IR-057, IR-058, `756b6d16…`); ET-054 (evidence boundary); ET-055 (IR-049), ET-056 (IR-050, IR-051), ET-057 (**Closed**, IR-055, IR-056) — all three production modules **unmodified**; IR-056 **O-4** (package exports untouched) and **O-5** (`sys.modules` restored in new tests); IR-058 **O-1/O-2** and **RB-1..RB-11**; ET-059 (**not authorized, not scoped, not derived, not prepared**); EDS-ET-001, EDS-LC-001, EDS-TRACE-001, EDS-RUNTIME-001, EDS-IR-001.
