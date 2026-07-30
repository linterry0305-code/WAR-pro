# IR-060 - ET-058 Independent Product and Governance Closure Review

| Field | Value |
|---|---|
| Status | **Approved with Observation** |
| Date | 2026-07-30 |
| Subject | **ET-058 — Desktop Shell Skeleton and Application Entry Point**, commit `fd03b4e8de5e2c6b46b94613a4c87abf78ef735a` |
| Review type | **Organization-independent closure review.** Different working session, different agent instance; no participation in authoring, authorizing, executing, testing, recording, reviewing, or committing ET-058 |
| Evidence basis | The Repository at `fd03b4e8…`, `git` commit objects, the ET-058 Work Order, the production sources, the test sources, and validation **re-executed in this session** |
| Objects under review, not sources of truth | ET-058 Work Order, ET-058 Execution Record, IR-059 |
| Reviewer roles discharged | Independent Software Architecture Reviewer; Senior Python Reviewer; Desktop Application Test Auditor; Governance and Evidence Auditor; Configuration Management Reviewer |

---

## 1. Repository baseline

Re-taken in this session before any other work. Nothing was modified to make any row match.

| Check | Observed | Expected | Result |
|---|---|---|---|
| `git rev-parse --show-toplevel` | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` | same | **Match** |
| `git branch --show-current` | `main` | `main` | **Match** |
| `git rev-parse HEAD` | `fd03b4e8de5e2c6b46b94613a4c87abf78ef735a` | same | **Match** |
| Parent (`%P`) | `756b6d16d3ad9dbc09bc96ae9b172e5f0ca66261` | same | **Match** |
| Subject (`%s`) | `feat(desktop): add shell skeleton and application entry point` | same | **Match** |
| `git status --short` | `?? wheelhouse/` (single entry) | same | **Match** |
| `git rev-parse v0.2.0^{}` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` | same | **Match** |
| `git rev-parse origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` | same | **Match** |
| `git rev-list --left-right --count origin/main...main` | `0	12` → **ahead 12, behind 0** | ahead 12 / behind 0 | **Match** |
| `git tag --points-at HEAD` | empty | no tag | **Match** |

`origin/main` is still the `v0.2.0` commit; the twelve local commits, ET-058's included, are unpushed. **No stop condition was triggered and no baseline value was corrected by this reviewer.**

---

## 2. Reviewer independence

| # | Question | Answer |
|---|---|---|
| 1 | Did this reviewer create the ET-058 Work Order? | **No** |
| 2 | Did this reviewer authorize or execute ET-058? | **No** |
| 3 | Did this reviewer write or modify ET-058 production code? | **No** |
| 4 | Did this reviewer write or modify ET-058 tests? | **No** |
| 5 | Did this reviewer create the ET-058 Execution Record? | **No** |
| 6 | Did this reviewer create IR-059? | **No** |
| 7 | Did this reviewer create the ET-058 commit? | **No** |
| 8 | Is this reviewer in a different working session? | **Yes** |
| 9 | Is the evidence rebuilt directly from the Repository and commit objects? | **Yes** — every conclusion below traces to a `git` object, a file read in this session, a re-executed suite, or an independent verification harness written for this review |

Items 1–7 are all **No**; items 8 and 9 are both **Yes**.

```
Organization-independent review satisfied
```

This discharges ET-058 Work Order §21 and Definition of Done item 9 — the control IR-059 correctly declared **not satisfied** at its own O-1.

**Stated limitation, not glossed:** independence of *session and role* is what this review supplies. The external ET-058 execution-authorization instruction remains non-Repository-resident, so its issuance and contents are still unverifiable from the tree (IR-058 **O-2**, IR-059 **O-2**). That limitation is structural to this Repository's model and is **not** an ET-058 defect; it is carried forward at **O-2** below rather than treated as discharged.

---

## 3. ET-058 commit scope

`git diff-tree --no-commit-id --name-status -r fd03b4e8…` returns exactly nine entries, **every one an addition (`A`)**:

| # | Path (commit-object order) | Action | Authorized by |
|---|---|---|---|
| 1 | `desktop_app/__main__.py` | `A` | Work Order §7 W4 |
| 2 | `desktop_app/shell/__init__.py` | `A` | §7 W1 |
| 3 | `desktop_app/shell/composition.py` | `A` | §7 W2 |
| 4 | `desktop_app/shell/main_window.py` | `A` | §7 W3 |
| 5 | `tasks/ET-058-…-execution-record.md` | `A` | §7 W7 |
| 6 | `tasks/ET-058-…-work-order.md` | `A` | §7 |
| 7 | `tasks/IR-059-…-review.md` | `A` | §7 W8 |
| 8 | `tests/test_desktop_app_shell.py` | `A` | §7 W5 |
| 9 | `tests/test_desktop_app_shell_startup_errors.py` | `A` | §7 W6 |

`git show --stat`: **9 files changed, 2402 insertions(+), 0 deletions(-)**. `git diff 756b6d16…fd03b4e8…` contains no `M` and no `D` entry — the change is **purely additive**, so no pre-existing blob can have been altered.

Non-modification verified by **blob-hash comparison across the two commits**, not by inference from the file list:

| Protected object | `756b6d16` vs `fd03b4e8` |
|---|---|
| `desktop_app/application/analysis_service.py` | **IDENTICAL** |
| `desktop_app/application/export_service.py` | **IDENTICAL** |
| `desktop_app/resource_locator.py` | **IDENTICAL** |
| `desktop_app/__init__.py` | **IDENTICAL** |
| `desktop_app/application/__init__.py` | **IDENTICAL** |
| `pyproject.toml` | **IDENTICAL** |
| `spec/04-requirements-catalog.md` (Catalog) | **IDENTICAL** |
| `spec/governance/traceability-matrix.md` (Matrix) | **IDENTICAL** |
| `adr/ADR-0012-windows-desktop-mvp-architecture.md` | **IDENTICAL** |
| `tasks/RCR-007-windows-desktop-mvp-authorization.md` | **IDENTICAL** |
| **All 31 pre-existing `tests/**` files** | **ALL IDENTICAL** (enumerated from `git ls-tree -r 756b6d16 tests` and compared one by one) |

| Further exclusion | Verification | Result |
|---|---|---|
| No ADR or RCR added or edited | absent from the nine-path set | **Pass** |
| No `.spec`, `build/`, `dist/`, binary, checksum, SBOM, disclosure | `git ls-files "*.spec" "build/*" "dist/*"` → **empty** | **Pass** |
| No ET-059 artifact | `git grep -l "ET-059"` returns only the three ET-058/IR-059 documents, each as a **prohibition**; no `ET-059` file exists | **Pass** |
| `wheelhouse/` | not in the commit; still `?? wheelhouse/`. **Not entered, read, hashed, staged, or committed by this review either** | **Pass** |
| Packaging entry points | `pyproject.toml` byte-identical; no `[build-system]`, `[project.scripts]`, `[gui-scripts]` | **Pass** |

**Commit scope: Pass.**

---

## 4. Work Order compliance

The Work Order was read in full from disk (**414 lines**, independently counted) at commit state.

| # | Required property | Finding |
|---|---|---|
| 1 | Status at authoring is `Proposed — not authorized for execution` | **Pass** — metadata row 5, in the committed blob, with the explicit clause that the document "confers no execution authority on itself". The working tree is clean, so the committed blob is the blob I read |
| 2 | External authorization source disclosed in the Execution Record | **Pass** — Execution Record §2 names the 2026-07-30 external execution instruction, states the Work Order did **not** acquire authority retroactively, and states the instruction is **not** Repository-resident |
| 3 | Scope limited to minimal Tkinter shell, entry point, composition root, service injection, import inertness, startup behaviour, startup error boundary, headless tests | **Pass** — §2, §3.2, §5 W1–W6, §7 |
| 4 | Excludes complete validation workflow, complete error presentation, preview, export interaction, packaging, binary, smoke test, checksum, security review, SBOM, release gate | **Pass** — §6, §8, §23, §25, §29 exclude each by name |
| 5 | Tkinter-only | **Pass** — §9 |
| 6 | No third-party GUI dependency | **Pass** — §9, §6, §27 |
| 7 | No normative-requirement modification | **Pass** — §3.1, §28, §29; RCR-007 and ADR-0012 blobs identical |
| 8 | No Catalog/Matrix modification | **Pass** — §6, §8, §25; both blobs identical |
| 9 | REQ-12213 stays Partially implemented | **Pass** — §4.2, §4.4, §18.6, §25 |
| 10 | Frozen binary end-to-end stays Pending | **Pass** — §4.4, §17.1 final row, §25 |
| 11 | ET-059 stays Not authorized | **Pass** — §24, §29 |
| 12 | Requires IR-059 and a further independent review | **Pass** — §20, §21 (§21 names **IR-060** as the closure requirement, which this document supplies) |

**Does the actual commit fall entirely inside the authorized scope?** Yes. The nine committed paths are exactly Work Order §7's nine; the four production files are exactly W1–W4 and do not exceed §7's four-file cap; nothing from §8's forbidden list appears; the widget inventory is the §5 cap (root window, title, one static label, no interactive control); no dependency, packaging artifact, thread, network call, `war_pro` import, or external launch was introduced.

**Work Order compliance: Pass.** One minor narrowing of §15 T5's literal scope is recorded at **O-5** and is not, in my judgment, a compliance failure — reasoning given there.

---

## 5. Tkinter boundary

| Check | Independent verification | Result |
|---|---|---|
| Only authorized module imports the toolkit | `main_window.py` alone imports `tkinter as tk` and `from tkinter import TclError, ttk`. Confirmed by reading all nine `desktop_app/**/*.py` files and by `git grep -n "Tk(" -- desktop_app` (hits: `main_window.py:15` prose, `:63` `return tk.Tk()`) | **Pass** |
| No PySide / PyQt / wxPython / Kivy / Electron / WebView / customtkinter | `git grep -n "PySide\|PyQt\|wxPython\|Kivy\|Electron\|WebView\|customtkinter" -- desktop_app pyproject.toml` → **only** `main_window.py:4-5`, the docstring sentence recording that ADR-0012 D3 rejects them. **No import, no dependency** | **Pass** |
| No new dependency | `pyproject.toml` blob identical; `pip check` → `No broken requirements found.` | **Pass** |
| Tk root created only on the runtime startup path | `tk.Tk()` appears once, inside `create_root()`, which is reached only as `main()`'s default `root_factory` | **Pass** |
| Import creates no window or widget | Proven behaviourally — see §9 | **Pass** |
| Import never calls `mainloop()` | `git grep -n "mainloop" -- desktop_app` → `main_window.py:16` prose and `:124` inside `MainWindow.start()`. Proven behaviourally — see §9 | **Pass** |

I distinguished prose from code throughout: the prohibited toolkit names exist in the tree **only** inside a docstring that documents the prohibition. Grep exit codes were never used as a verdict.

**Tkinter boundary: Pass.**

---

## 6. MainWindow audit

`desktop_app/shell/main_window.py:91-124`.

| Requirement | Finding |
|---|---|
| Receives an existing root | **Pass** — `__init__(self, root, services, *, content_builder=…)`; it creates no root |
| Receives an already-composed services container | **Pass** — `ApplicationServices` instance injected |
| Constructs no `AnalysisService` | **Pass** — the identifier does not appear in the module's *code*; its only mention is the `TYPE_CHECKING`-guarded annotation import of `ApplicationServices`, which never executes at runtime |
| Constructs no `ExportService` | **Pass** — same |
| Constructor runs no analysis | **Pass** — the constructor's whole body is three statements: store root, store services, `root.title(...)`, then `content_builder(root)` |
| Constructor runs no export | **Pass** |
| Constructor starts no thread, timer, or subprocess | **Pass** — no `threading`, `after`, `Timer`, `subprocess`, or `asyncio` reference anywhere in `desktop_app/` |
| Event loop only in `start()` | **Pass** — `start()` is the sole `mainloop()` call site |
| Placeholder text claims nothing unbuilt | **Pass** — 245 characters (independently measured), stating Raw Records selection, validation presentation, report preview, and artifact export "are not implemented here"; no "packaged", "release", "installer", or "verified" claim |
| `content_builder` seam necessary, minimal, no second UI architecture | **Pass, with the reasoning re-derived rather than accepted.** It is one keyword-only parameter with a production default. It exists so the window's own contract (title set, services retained, content built exactly once) is verifiable without a real root. It introduces no Protocol, registry, widget hierarchy, or renderer abstraction — it is a single callable, and the production default is the real builder. Disclosed as Execution Record **D-3** |

**MainWindow: Pass.**

---

## 7. Composition-root audit

`desktop_app/shell/composition.py:69-81`.

| Requirement | Independent verification | Result |
|---|---|---|
| `build_services()` is the single production composition site | `git grep -n "AnalysisService(\|ExportService(" -- desktop_app` → the only constructor call in executable code is `composition.py:81`; the other hits are docstrings | **Pass** |
| One `AnalysisService` and one `ExportService` per startup | My own harness replaced both classes with construction-counting doubles and ran `main()`: counts **1** and **1** | **Pass** |
| `AnalysisService` uses its existing default locator path | The double recorded `args == ()` and `kwargs == {}` — **no** `config_dir` is passed, so ET-057's per-instance `ResourceLocator().config_dir()` is the path exercised | **Pass** |
| No second `ResourceLocator` | The identifier appears in `desktop_app/shell/**` and `desktop_app/__main__.py` only in docstrings (`composition.py:14`, `main_window.py:95`). Only `ResourceError` is imported, solely to be caught | **Pass** |
| No `parents[N]`, CWD, or executable-directory fallback | `git grep -n "parents\[" -- desktop_app` → `resource_locator.py:5` (docstring) and `:69` (`_SOURCE_BASE_PATH`) — **the sanctioned single point, unchanged, no new hit**. `Path.cwd`/`os.getcwd` → one docstring line in `resource_locator.py:25`, **no code hit anywhere**. `_MEIPASS`/`sys.frozen` → the sanctioned locator detection plus one `main_window.py:20` docstring line | **Pass** |
| No global singleton, cache, or import-time instance | No module-level mutable state, no `lru_cache`; AST scan finds **zero** unguarded module-level calls in all three shell modules | **Pass** |
| `ApplicationServices` holds no hidden behaviour | A frozen two-field dataclass with no method, no `__post_init__`, no validator, no default factory | **Pass** |

I confirmed the pre-existing frozen detection inside `resource_locator.py` is ET-056/ET-057 sanctioned behaviour and is **not** counted as an ET-058 violation. I also note that `git grep -n "sys\.executable"` returns **no** hit even though `resource_locator.py:105` reads `getattr(sys, "executable", None)` — a demonstration that grep alone is insufficient, which is why every static result here was read by eye.

**Composition root: Pass. Service injection: Pass.**

---

## 8. Entry-point audit

`desktop_app/__main__.py` — 15 lines, independently counted.

| Requirement | Finding |
|---|---|
| Thin entry point | **Pass** — the entire module is a docstring, `from desktop_app.shell import main`, and `if __name__ == "__main__": raise SystemExit(main())`. Nothing else |
| Import does not execute `main()` | **Pass** — proven behaviourally in §9 |
| `main()` starts only when called explicitly | **Pass** |
| Stable success exit code | **Pass** — `EXIT_OK = 0`, returned after the event loop returns. Confirmed **at process level**: see §22 Run B, exit code **0** |
| Stable non-success code on startup failure | **Pass** — `EXIT_STARTUP_FAILED = 1`, distinct from success. Confirmed **at process level**: see §22 Run A, exit code **1** |
| No direct `sys.exit()` outside the thin `raise SystemExit(main())` | **Pass** — `sys.exit` and `os._exit` appear nowhere in the new code; `main()` returns an `int` |
| No unauthorized CLI flags | **Pass** — `argv` is accepted and immediately discarded (`del argv`); `sys.argv` is never read; passing `["--anything", "--at-all"]` changes nothing (independently re-verified) |
| No console script, gui script, or installer entry point | **Pass** — `pyproject.toml` byte-identical, with no `[project.scripts]`, `[gui-scripts]`, or `[build-system]` |
| `main()` in `composition.py` — still compliant? | **Yes.** §10 E3 requires `main()` to be "defined in the Shell package" and names no module; §5 W2 describes `composition.py` as the composition root. Co-locating a 38-line startup sequence with the 13-line composition root keeps the production file count at the authorized four; the alternative (`startup.py`) would have been **outside** §7's authorized list. Disclosed as **D-1** rather than absorbed silently. **Not an unreasonable mixing of responsibilities at this size**, though the module now carries two jobs and should be split if the startup path grows — carried at **O-6** |

**Entry point: Pass.**

---

## 9. Import-inertness audit

I did **not** rely on the repository's own tests or on IR-059's narrative. I wrote an independent harness that arms every prohibited behaviour to fail *before* the first shell import, then imports the four modules:

- `tkinter.Tk`, `tkinter.Toplevel`, and `tkinter.Misc.mainloop` replaced with raisers
- `ResourceLocator.__init__`, `AnalysisService.__init__`, `ExportService.__init__` replaced with raisers **on the classes themselves**, so a rebound module-level name cannot evade them
- frozen runtime simulated: `sys.frozen = True`, `sys.executable` pointed at a non-existent resource-free directory, `sys._MEIPASS` deleted — so *any* resource resolution raises `ResourceError`
- `builtins.open` in any write mode, `os.mkdir`, and `os.makedirs` replaced with raisers
- `stdout`/`stderr` captured

| Property | Result |
|---|---|
| Import creates no Tk root, no `Toplevel`, no widget | **Pass** |
| Import enters no event loop | **Pass** |
| Import constructs no `AnalysisService` / `ExportService` | **Pass** |
| Import constructs no `ResourceLocator`, resolves no configuration | **Pass** — no `ResourceError` was raised, which import-time resolution would have produced under the simulation |
| Import writes no file, creates no directory | **Pass** |
| Import emits nothing on `stdout` or `stderr` | **Pass** |
| Import does not execute `main()` | **Pass** — with both `composition.main` and `shell.main` replaced by raisers, a fresh import of `desktop_app.__main__` succeeded |
| Module-level statement shape | **Pass** — independent AST scan: **zero** unguarded module-level calls in `shell/__init__.py`, `composition.py`, `main_window.py`, `__main__.py` (`__main__.py`'s two sit inside the `__name__` guard) |
| Exception-handler inventory | **Pass** — exactly **one** `try` block across all four new files, at `composition.py:110`; **no bare `except:` and no `except Exception:`** |

All four modules — `desktop_app.shell`, `desktop_app.shell.composition`, `desktop_app.shell.main_window`, `desktop_app.__main__` — imported cleanly with every trap armed. **11/11 independent checks passed.**

`sys.modules` hygiene in the repository's own tests was verified by reading the code, not by trusting IR-059: `tests/test_desktop_app_shell.py:143-153`'s `_reimport` helper uses `monkeypatch.delitem`, so the module table is restored on teardown; the startup-error module does not touch `sys.modules` at all. The full suite passes both in isolation and in one combined run, which is consistent with no cross-test leakage.

**Import inertness: Pass.**

---

## 10. Startup sequence

Independently driven through `main()`'s seams, with `tkinter.Tk` replaced by a raiser for the whole run so a real root could not be created even by accident.

| Step | Observed |
|---|---|
| 1. Compose services | `build_services()` called once, before any GUI object exists |
| 2. Create root | exactly one root, via `root_factory` |
| 3. Construct `MainWindow` | exactly one window, holding **that** root |
| 4. Enter the event loop once | `mainloop()` call count = **1** |
| 5. Return success after the loop exits | return value = `EXIT_OK` = **0** |

Ordering is correct and load-bearing: services are composed **before** the root, so an unresolvable packaged `config/` fails before anything is shown. Startup is deterministic — no randomness, no clock branch, no environment-variable branch. `main(["--x"], …)` behaves identically.

**Startup behaviour: Pass.**

## 11. AnalysisService injection

Exactly **one** instance constructed per `main()` call; recorded constructor args `()` and kwargs `{}`; the **same object identity** reaches the window as `services.analysis`. **Pass.**

## 12. ExportService injection

Exactly **one** instance constructed per `main()` call; the **same object identity** reaches the window as `services.export`. **Pass.**

## 13. No-auto-analysis

Fail-fast, not absence-of-assertion: my service doubles raise `AssertionError` from `analyze` and `analyze_file`. A clean `EXIT_OK` is therefore positive proof that neither was called during startup — on the success path and on every failure path. **Pass.**

## 14. No-auto-export

Same construction: the double raises from `export`. Additionally, startup was run with the working directory set to a fresh empty temporary directory, which was **still empty** afterwards — no artifact, no stray file, no directory created. **Pass.**

---

## 15. Fail-closed audit

Every path below was exercised by my own harness, independently of the repository's tests.

| Failure injected | Exit code | Window built | Event loop | Fallback taken | Analysis/export run | Result |
|---|---|---|---|---|---|---|
| `AnalysisService` → `ResourceError` | `1` | none | never | none | none | **Pass** |
| `ExportService` → `OSError` | `1` | none | never | none | none | **Pass** |
| composition root → `ValueError` | `1` | none | never | none | none | **Pass** |
| `root_factory` → `TclError` | `1` | none | never | none | none | **Pass** |
| `window_factory` → `TclError` | `1` | none | never | none | none | **Pass** |
| unexpected `RuntimeError` | **propagates out of `main()`** | none | never | none | none | **Pass** |
| event-loop failure (`start()` raises `TclError`) | **propagates out of `main()`** | built | entered | none | none | **Pass** |

| Property | Finding |
|---|---|
| Known startup failures fail closed | **Pass** — `EXIT_STARTUP_FAILED = 1`, distinct from `EXIT_OK` |
| Event loop neither created nor entered on failure | **Pass** — asserted on every failure path |
| No automatic fallback | **Pass** — and proven with the **real** `AnalysisService`, **real** `ExportService`, and **real** `ResourceLocator` under a frozen simulation with no packaged resources: failure exit, no window, one reported message, and the message **provably does not contain the repository root path**. No source-tree guess, no CWD guess, no executable-directory substitution |
| Failed startup runs no analysis and writes nothing | **Pass** — doubles raise if asked; the temporary working directory was empty afterwards |
| Unauthorized catch-all does not swallow anything as success | **Pass** — `STARTUP_FAILURES` is the enumerated tuple `(ResourceError, ValueError, OSError, TclError)`, independently confirmed by set comparison at runtime; a `RuntimeError` from a constructor propagates |
| Event-loop runtime exception not mislabelled a startup failure | **Pass** — `window.start()` is **outside** the `try` block (`composition.py:120`), so a loop failure propagates rather than being converted into `EXIT_STARTUP_FAILED` or into success. This matches Work Order §14 X1, which confines the boundary to composition and window construction |

**Fail-closed behaviour: Pass.**

## 16. Root-cleanup audit

| Scenario | Expected | Observed | Result |
|---|---|---|---|
| Window construction fails after a root exists | root destroyed exactly once, loop never entered | `destroy` count **1**, `mainloop` count **0**, exit `1` | **Pass** |
| `root_factory` itself fails | **no** `destroy` attempted (there is nothing to destroy) | no destroy call; guarded by `if root is not None` at `composition.py:115` | **Pass** |
| Successful startup | `main()` does **not** destroy the root | `destroy` count **0** | **Pass** |

The `root` variable is initialised to `None` before the `try`, so the cleanup branch cannot raise `UnboundLocalError` or destroy a partially created object. **Root cleanup: Pass.**

## 17. Unexpected-exception behaviour

A `RuntimeError` raised from a service constructor **propagates out of `main()`** rather than being converted into an exit code — independently confirmed. This is the correct posture: it keeps the boundary from hiding the class of defect a fail-closed startup exists to surface, and it is exactly what Work Order §14 X8 requires. **Pass.**

## 18. `GUI_STARTUP_ERRORS` assessment

Definition: `main_window.py:44` — `GUI_STARTUP_ERRORS: tuple[type[BaseException], ...] = (TclError,)`.

| Question | Finding |
|---|---|
| Behaviourally correct? | **Yes.** `STARTUP_FAILURES` concatenates the tuple, so `TclError` is caught. Independently confirmed: `set(STARTUP_FAILURES) == {ResourceError, ValueError, OSError, TclError}` |
| Type-correct? | **Yes.** Every member is a class and a `BaseException` subclass — verified at runtime, not by reading the annotation. `except <tuple>` is valid Python for a tuple of exception classes |
| Stable across supported Python / Tkinter? | **Yes.** `tkinter.TclError` is a long-standing public name (an alias of `_tkinter.TclError`), present in every CPython build that ships Tkinter, including the 3.14.2 / Tk 8.6 environment here. Keeping the toolkit's exception taxonomy in the one module that imports the toolkit is the right placement |
| Unnecessary indexing or fragile assumption? | **The production code has none.** The positional indexing lives only in the *tests*: `tests/test_desktop_app_shell_startup_errors.py:193, 215, 330` raise `composition.GUI_STARTUP_ERRORS[0]` to obtain a `TclError` without importing `tkinter` into that module. It works today and is type-correct, but it binds three tests to tuple *position* rather than to the exception's identity: were a second member ever prepended, those tests would silently exercise a different type while still passing |

**Verdict: readability and future-fragility only — it does not cause any error-capture to fail.** Recorded as Observation **O-4**, not a Defect. IR-059's O-8 reached the same conclusion; I reached it independently and confirmed the type and stability claims at runtime rather than by inspection.

---

## 19. Headless test adequacy

Both modules read in full (`tests/test_desktop_app_shell.py`, 722 lines, 37 test functions; `tests/test_desktop_app_shell_startup_errors.py`, 355 lines, 14 test functions — counts independently taken).

| Check | Finding |
|---|---|
| No real Tk root created | **Pass** — `git grep -n "Tk()" -- tests` returns **nothing**; every path uses a recording fake root |
| No real event loop entered | **Pass** — fakes count `mainloop()` calls |
| No `DISPLAY` dependency | **Pass** |
| No `sleep` | **Pass** |
| No screenshot | **Pass** |
| No pixel-level assertion | **Pass** |
| Factories/fakes valid against the production contract | **Pass** — the fake root implements `title`/`mainloop`/`destroy`, which is exactly the surface `MainWindow` and `main()` use; the fake window implements `start`; the service doubles accept any constructor signature. My own independently written doubles produced the same outcomes, which is the strongest available check that the repository's fakes are not shaped to flatter the implementation |
| Assertions go beyond restating the implementation | **Mostly Pass** — the load-bearing assertions are on exit codes, construction counts, object **identity** of injected services, recorded call counts, and propagated exception types. Three assertions are near-tautological (`not hasattr(module, "_CONFIG_DIR")` / `"_RESOURCE_ROOT"` on names the code never defines; `CONFIG_DIR_NAME == "config"`; `len(modules) == len(SHELL_MODULE_NAMES) + 1`). In each case the test's real force comes from the armed monkeypatch, not the final assert, so none is *vacuous* — but the asserts add no evidence. Recorded at **O-7** |
| Import-inertness tests are behavioural | **Pass** — they arm a raiser or a frozen simulation and then import; a violation would raise. This is the right construction, and I reproduced it independently |
| AST static guards cover alias imports, attribute aliases, indirect calls | **Partial** — `import X as y` and `from X import y` are caught (the guard reads `alias.name` and `node.module`), and attribute access is caught via `ast.Attribute.attr`, so `os.startfile` is covered. **Not** caught: `importlib.import_module("PySide6")`, `__import__`, `getattr(sys, "fro" + "zen")`, or a `ctypes`-mediated launch. This is an inherent limit of AST guarding, and the guards' use of `ast` over raw text is the right call — it is why a docstring naming a prohibited construct can neither satisfy nor break them. Recorded at **O-8** |
| No-auto-analysis / no-auto-export have direct fail-fast evidence | **Pass** — the doubles raise from `analyze`/`analyze_file`/`export`, so a clean exit is positive proof rather than an absence assertion |
| Root cleanup explicitly asserted | **Pass** — destroy counts asserted on the window-failure path, the root-factory-failure path, and the success path |
| Unexpected-exception propagation has evidence | **Pass** — `pytest.raises(RuntimeError)` and `pytest.raises(TclError)` for the loop path |
| `sys.modules` manipulation does not pollute later tests | **Pass** — `monkeypatch.delitem` throughout; the full suite's 451/1 outcome is identical to the focused runs |
| Are the 102 shell cases inflated by parametrisation? | **Yes, and the record says so.** 37 functions expand to 102 cases; **72 of the 102 (71%) come from parametrised static guards** — 4 files × 7 identifiers = 28, plus 9 `desktop_app` sources × 4 guards = 36, plus 4 + 4. Roughly **30 cases carry distinct behavioural evidence.** The parametrisation is legitimate (each file × identifier pair is a real, separate assertion), and the Execution Record honestly labels it "37 test functions → 102 cases (parametrized guards)". But "102 tests" should not be read as 102 independent behavioural proofs. Recorded at **O-9** |
| Tautological tests | None that are vacuous; three weak assertions, as above (**O-7**) |
| Important product path untested | **One** — `build_placeholder_content`'s real `ttk` statements. See §20 |

**Headless test adequacy: Pass**, with the disclosed coverage boundary and Observations O-7 – O-9.

---

## 20. Placeholder path assessment

`main_window.py:66-76` — `build_placeholder_content()`: `ttk.Label(root, text=PLACEHOLDER_TEXT, justify="left", padding=16)` then `label.pack(fill="both", expand=True)`.

| # | Question | Finding |
|---|---|---|
| 1 | Is it entirely unexercised by the suite? | **Yes.** Every test injects `content_builder`, so the two real `ttk` statements never run under `pytest`. The Execution Record discloses this at **D-3**/**D-4**; IR-059 at **O-3**. The disclosure is accurate |
| 2 | Purely visual, or does it affect startup correctness? | **Both, in a bounded way.** The content is a static placeholder with no logic, no state, and no user-reachable control — nothing about *correctness of composition, injection, or fail-closed behaviour* depends on it. But it is **not** off the startup path: it runs inside `MainWindow.__init__`, so a genuine failure there would abort startup. That failure is handled correctly: a `TclError` from widget construction is inside `main()`'s boundary, and I independently confirmed that path destroys the root, skips the event loop, and returns `1` |
| 3 | Testable headlessly without a real window? | **Yes — I demonstrated it twice.** (a) Substituting a fake `ttk` exposing only `Label` lets the real `build_placeholder_content` run and be asserted (widget constructed with `PLACEHOLDER_TEXT`, `pack` called) with no display. (b) A literal `python -m desktop_app` run with a fake root and fake `ttk.Label` executed the real builder end to end (§22 Run B). So the gap is a *choice*, not a technical necessity |
| 4 | Should it be an ET-058 closure Condition? | **No.** I closed the underlying risk myself rather than deferring it: with a **real** `Tk` root (immediately withdrawn, never entering `mainloop`, then destroyed) the real `ttk.Label` was constructed successfully — `cget("text")` equals `PLACEHOLDER_TEXT`, `padding=(16,)` and `justify='left'` were accepted by Tk 8.6, and the widget's geometry manager is `pack`. **There is no latent defect in the uncovered path.** Blocking closure over a verified-correct two-statement placeholder would be coverage theatre |
| 5 | Or a test-quality Observation for the next UI stage? | **Yes — this is the right classification.** Recorded at **O-3**, with the concrete, now-demonstrated remedy: a fake-`ttk` test, no environment-conditional skip needed |

**Placeholder path: Observation, not a Condition. The risk is not merely accepted — it is independently discharged by execution against the real toolkit.**

---

## 21. Static boundary audit

Every command was run and its output **read line by line**; no conclusion rests on an exit code.

| Command | Hits | Reading |
|---|---|---|
| `git grep -n "parents\[" -- desktop_app` | `resource_locator.py:5` (docstring), `:69` (`_SOURCE_BASE_PATH`) | **Sanctioned single point, unchanged. No new hit.** Exactly the two lines Work Order A6 predicted |
| `git grep -n "Path\.cwd\|os\.getcwd" -- desktop_app` | `resource_locator.py:25` | Docstring stating the CWD is never consulted. **No code hit anywhere** |
| `git grep -n "_MEIPASS\|sys\.frozen" -- desktop_app` | `resource_locator.py:15,20,93,100`; `main_window.py:20` | Locator lines are the ET-056 sanctioned frozen detection; `main_window.py:20` is prose asserting the Shell reads neither. **No new code hit** |
| `git grep -n "sys\.executable" -- desktop_app` | **none** | Grep is blind here: `resource_locator.py:105` does `getattr(sys, "executable", None)`. Found by reading, not grepping — the sanctioned locator behaviour, untouched |
| `git grep -n "PyInstaller\|\.spec\|build/\|dist/" -- desktop_app tests pyproject.toml` | docstrings in `analysis_service.py`, `resource_locator.py`; **assertion strings** in four test files | No packaging code, no artifact. The `tests/test_desktop_app_shell.py:694-705` hits are the guards *asserting absence* |
| `git grep -n "PySide\|PyQt\|wxPython\|Kivy\|Electron\|WebView\|customtkinter" -- desktop_app pyproject.toml` | `main_window.py:4-5` only | The docstring sentence recording ADR-0012 D3's rejections. **No import, no dependency** |
| `git grep -n "Tk(" -- desktop_app` | `main_window.py:15` (prose), `:63` (`return tk.Tk()`) | Confined to `create_root()`, on the explicit startup path |
| `git grep -n "mainloop" -- desktop_app` | `main_window.py:16` (prose), `:124` | Confined to `MainWindow.start()` |
| `git grep -n "AnalysisService(" -- desktop_app` | `resource_locator.py:167` (docstring), `composition.py:72` (docstring), `:81` (**code**) | One construction site |
| `git grep -n "ExportService(" -- desktop_app` | `composition.py:81` (**code**) | One construction site |
| `git ls-files "*.spec" "build/*" "dist/*"` | **empty** | No packaging artifact is tracked |

Sanctioned locator behaviour, docstring occurrences, and real executable code were separated in every case. **Static boundary audit: Pass.**

---

## 22. Independent validation results

Re-executed in this session with `.venv\Scripts\python.exe`. **No count was copied from the Execution Record or IR-059.**

| Command | Expected | **Observed** | Result |
|---|---|---|---|
| `pytest tests/test_desktop_app_shell.py -q -rs` | 102 passed | **102 passed** in 0.42s | **Match** |
| `pytest tests/test_desktop_app_shell_startup_errors.py -q -rs` | 14 passed | **14 passed** in 0.14s | **Match** |
| ET-058 total | 116 passed | **116 passed** | **Match** |
| `pytest tests/test_desktop_app_analysis_service.py -q -rs` | 11 passed | **11 passed** | **Match — unchanged** |
| `pytest tests/test_desktop_app_analysis_service_resource_resolution.py -q -rs` | 16 passed | **16 passed** | **Match — unchanged** |
| `pytest tests/test_desktop_app_export_service.py -q -rs` | 17 passed | **17 passed** | **Match — unchanged** |
| `pytest tests/test_desktop_app_resource_locator.py -q -rs` | 42 passed, 1 skipped | **42 passed, 1 skipped** | **Match — unchanged** |
| `pytest -q -rs` (full regression) | 451 passed, 1 skipped | **451 passed, 1 skipped, 2 warnings** in 2.57s | **Match** |
| Skip detail | one pre-existing skip | **1** — `tests/test_desktop_app_resource_locator.py:212`, *symlink creation not permitted in this environment*; reported as skipped, **never** folded into passed | **Match** |
| Warnings | the same 2 pre-existing | **2**, both `jsonschema.RefResolver` deprecations from `tests/test_knowledge_repository_runtime.py:7` | **Match — no new warning** |
| `python -m pip check` | clean | **`No broken requirements found.`** | **Match** |
| `git diff --check` | exit 0 | **exit 0** | **Match** |
| `git status --short` | `?? wheelhouse/` | **`?? wheelhouse/`** | **Match** |

Arithmetic independently reconciled: 335 (pre-ET-058) + 116 (new) = **451**. Addition only; no existing test's outcome changed. Every number the Execution Record and IR-059 report is **confirmed**.

### 22.1 Independent verification harness (not from the repository's tests)

I wrote my own harness so that no conclusion depends on tests authored by the executing role: **38 checks, 0 failed** — 11 import-inertness and code-shape checks (§9) and 27 startup, injection, fail-closed, cleanup, error-taxonomy, and placeholder checks (§10–§20).

### 22.2 Literal `python -m desktop_app` — performed, which ET-058 and IR-059 did not

The entry point was launched as a real process, twice, forced headless from **outside** the Repository (a `sitecustomize` module on `PYTHONPATH` in a scratch directory; **no Repository file was created, modified, or staged**):

| Run | Setup | Observed | Proves |
|---|---|---|---|
| **A** | real `build_services()` (real `AnalysisService`, real `ResourceLocator`, real `config/`), real `MainWindow`, `tkinter.Tk` forced to raise `TclError` | `stderr`: `WAR Pro could not start: …` (one line); **process exit code `1`** | The `__name__` guard fires, `raise SystemExit(main())` propagates the code, the real composition root **succeeds against the real packaged `config/`**, and a GUI failure fails closed at process level with a readable message |
| **B** | real services, real `MainWindow`, real `build_placeholder_content`; fake Tk root and fake `ttk.Label` | title set to `WAR Pro`; placeholder built (245 chars) and packed; loop entered and returned; **process exit code `0`** | The full success path end to end through the real entry point — including the production content builder — returns the stable success code |

No window was opened at any point. This is process-level evidence for E1/E4/X2/X6 that IR-059 correctly declared it did not have (its **O-4**); that observation is now **discharged by this review**.

**Independent validation: Pass. Test evidence accuracy: Pass.**

---

## 23. Execution Record audit

Read in full and checked claim by claim against the tree.

| Claim | Verdict |
|---|---|
| Baseline (§1) | **Correct** — the recorded pre-execution HEAD `756b6d16…` is the actual parent of `fd03b4e8…`; subject, tag state, `v0.2.0`/`origin/main`, and ahead-11-at-start are all consistent with the commit graph |
| Authorization source honest (§2) | **Correct** — names an external instruction, states plainly that the Work Order did not self-authorize and did not acquire authority retroactively, and concedes the instruction is not Repository-verifiable |
| `Proposed` status not retroactively rewritten (§3) | **Correct** — the committed Work Order blob still reads `Proposed — not authorized for execution`; the working tree is clean, so what I read is what was committed |
| Files changed (§5) | **Correct as to paths and actions** — matches the commit object exactly. **One factual error in the size column:** `main_window.py` is recorded as **125 lines**; it is **124**. The other four sizes (`__main__.py` 15, `shell/__init__.py` 26, `composition.py` 121, Work Order 414) are correct, as are both test-function counts (37, 14) |
| Architecture description matches the code (§6) | **Correct** — every row re-derived and confirmed, including the `TYPE_CHECKING`-only service reference |
| Entry-point contract (§7) | **Correct**, including its explicit statement that a real `python -m desktop_app` was **not** launched and that no on-screen window was observed. That boundary was honestly drawn |
| Composition-root description (§8) | **Correct** — C1–C8 each independently confirmed |
| Import-inertness evidence (§9) | **Correct and sufficient** — and independently reproduced by my own harness with stronger traps (class-level `__init__` patching, write guards, output capture) |
| Startup behaviour (§10) | **Correct** — B1–B8 confirmed |
| Error handling (§11) | **Correct** — X1–X8 confirmed, including the disclosure that X6's message-box half was not implemented |
| Root cleanup (§11 final row) | **Correct** — all three cases confirmed |
| Headless strategy (§12) | **Correct** |
| Test counts (§13, §15) | **Correct** — 102 / 14 / 116 / 11 / 16 / 17 / 42+1 / 451+1, all reproduced |
| Skip and warnings (§15) | **Correct** — one pre-existing skip, two pre-existing warnings, reported as such |
| Requirement impact conservative (§16) | **Correct** — claims only skeleton/entry point/composition root Implemented and inertness/fail-closed/headless/Tkinter Verified. **No over-claim found** |
| Unsatisfied requirements complete (§17) | **Correct** — REQ-12205/12208/12209/12210/12211/12212/12214–12217/12221 each recorded unsatisfied or not implemented; REQ-12213 Partially implemented |
| D-1…D-6 complete and reasonable (§18) | **Yes** — each is a real departure, each is disclosed at the point it occurs and cross-referenced, and none widens scope, weakens a control, or promotes a requirement state. The two additional non-deviation disclosures (no real launch; non-Repository-resident authorization) are appropriate |
| Registry staleness disclosed (§16) | **Correct** — named as work for a later separately authorized GOV item, and explicitly **not** fixed here |
| Final Status | **`Complete — independent review pending`** — as required |
| Does it claim Closed? | **No** |
| Does it claim binary or release readiness? | **No** — RB-1..RB-11 all recorded standing, RB-2 explicitly "advanced at source level only" |
| ET-059 authorized? | **No** — recorded not authorized, not scoped, not derived, not started |

## 24. Deviations audit

The six disclosed deviations are complete and correctly characterised:

| # | Subject | My assessment |
|---|---|---|
| D-1 | `main()` in `composition.py` | Genuine, disclosed, within §10 E3's wording, keeps the file count at four. **Accepted** (**O-6**) |
| D-2 | Startup error surface is `stderr` only; no message box | Genuine narrowing of §14 X6. The reasoning is sound and I verified its premise in the code: at report time the root has been destroyed or never existed (`composition.py:115-117`), so a dialog would require creating a **new** root during a failed startup — which X3 forbids presenting. **Accepted** (**O-10**) |
| D-3 | `content_builder` seam on `MainWindow` | Genuine, minimal, and the consequence (one uncovered production path) is stated rather than buried. **Accepted** (**O-3**) |
| D-4 | No guarded real-`Tk` test written | Genuine; §15 T3 permitted at most one and required no minimum. Skip count correctly stays at 1. **Accepted** |
| D-5 | Four factory seams instead of one | Genuine; all default to production callables, so production behaviour is identical — independently confirmed. **Accepted** (**O-5**) |
| D-6 | IR-059 is same-session / same-agent | Genuine and the most important disclosure in the record. Correctly kept ET-058 out of `Closed`. **Discharged by this review** |

**Undisclosed deviations found: one, minor.** Work Order §15 T5 describes the static guard as asserting "no `parents[` resource computation outside `resource_locator.py`" **over the `desktop_app/` sources**; the implemented guard (`tests/test_desktop_app_shell.py:608-616`) applies that particular identifier check to the **four new production files only**, while the toolkit, `war_pro`, network, and external-launch guards do span all nine sources. For the current tree the difference is nil (no other `desktop_app` file contains `parents[`), the Work Order's own A6 verification method is a `git grep` which I ran and reproduced exactly, and no behaviour or requirement state is affected. Recorded as **O-5a**, not a Condition. **No other undisclosed deviation was found; no deviation was mischaracterised; nothing described elsewhere in the record is contradicted by a "None" declaration.**

## 25. IR-059 assessment

| Required property | Finding |
|---|---|
| Decision is `Approved with Observation` | **Confirmed** (§14) |
| Defects: None | **Confirmed** (§13) — and I found none either |
| Conditions: None | **Confirmed** (§13) |
| Explicitly marks same-session / same-agent | **Confirmed** — a dedicated "Independence limitation" table states, row by row, that it was the same session, the same author of the Work Order, and the same implementer |
| Explicitly marks itself a session-level review | **Confirmed** (metadata row, §13 O-1) |
| Does not claim organization independence | **Confirmed** — states in terms that "an author does not become organizationally independent of their own work by writing a review of it" |
| Requires IR-060 | **Confirmed** (§14 pre-table text, O-1, F-1) |
| O-1…O-8 present and complete | **Confirmed** — independence, authorization provenance, uncovered widget path, no real launch, four seams, `main()` placement, registry staleness, `GUI_STARTUP_ERRORS` indexing |
| Does not mark ET-058 Closed | **Confirmed** (§15) |
| REQ-12213 kept Partial | **Confirmed** |
| ET-059 Not authorized | **Confirmed** |
| Push / Tag / Release Not ready | **Confirmed** |

**Assessment: IR-059 is accurate, appropriately scoped, and unusually candid about its own limits — its every factual claim that I re-tested independently held.** It is used here as **supporting evidence only**; no conclusion in this document rests on it. Its O-4 (no real launch) is now **discharged** by §22.2; its O-3 (uncovered widget path) is **de-risked** by §20 item 4 and carried forward as O-3.

## 26. Requirement impact

ET-058 completes, at most:

- Desktop Shell **skeleton**
- application entry point
- dependency composition root
- startup import inertness
- startup fail-closed seam
- headless startup verification
- Tkinter framework use

**Not completed, not advanced, and not claimed anywhere:** complete user workflow · file selection · complete validation presentation · complete error presentation · report preview · export interaction · packaging · frozen binary end-to-end · checksum · Windows 11 smoke test · security review · SBOM · release gate.

| Requirement | State after ET-058, as confirmed by this review |
|---|---|
| REQ-12201, 12202, 12203, 12204, 12219, 12220, 12222 | **Directly implemented and test-guarded** |
| REQ-12206, 12207 | **Partially advanced** — seam wired; no run triggered, startup-level halt only |
| **REQ-12213** | **`Partially implemented`** — unchanged. Frozen binary end-to-end **Pending**; the only frozen behaviour exercised anywhere is a `sys.frozen`/`sys._MEIPASS` **simulation**, which is **not** a binary demonstration |
| REQ-12218 | **Preserved prohibition** |
| REQ-12205, 12208, 12209, 12210, 12211, 12212, 12221 | **Not satisfied** |
| REQ-12214, 12215, 12216, 12217 | **Not implemented** |

REQ-12201..12222 is **not** complete overall, and no range-level claim appears in any ET-058 record.

## 27. Catalog / Matrix staleness

Independently confirmed: `git grep -n "desktop_app/shell\|desktop_app.shell\|__main__" -- spec` returns **no hit**. `spec/04-requirements-catalog.md` (DOC-004 v1.12.0) and `spec/governance/traceability-matrix.md` (GOV-001) are byte-identical across the commit and therefore **do not record** `desktop_app/shell/`, `desktop_app/__main__.py`, or the two new test modules.

**The registries are stale with respect to the tree** — for the third time in this structural pattern (ET-054/055/056 → GOV-009; ET-057 → GOV-010; ET-058 → next GOV). The pattern itself is **correct**: an executing role must not edit the registry that judges it, and ET-058 properly named the staleness instead of fixing it.

**This is follow-on GOV work. Per this review's instruction I have neither modified the Catalog or the Matrix nor created, derived, or authorized any GOV Work Order.** Recorded at **O-11**.

## 28. Factually incorrect statements

Exhaustive list of every inaccuracy found in the three ET-058 governance documents:

| # | Location | Statement | Correct value | Materiality |
|---|---|---|---|---|
| 1 | Execution Record §5, size column | `desktop_app/shell/main_window.py` — "125 lines" | **124 lines** (`git show --stat` reports `124 +`; an independent line count agrees) | **Immaterial.** A descriptive size column. No control, requirement state, test count, hash, scope claim, or decision depends on it. Every other size and count in the record is correct, and the same record cites `main_window.py:124` correctly for `mainloop()` in §14 |

**No other factually incorrect statement was found** in the Work Order, the Execution Record, or IR-059. Specifically: no fabricated test evidence, no inflated pass count, no misreported skip or warning, no baseline mis-statement, no requirement over-claim, and no undisclosed file change. Item 1 is recorded as **O-12** and, being a one-digit error in a non-normative column, does **not** fail Governance record accuracy.

## 29. Defects

```
None
```

No scope violation · no import-time side effect · no service duplication · no auto-analysis · no auto-export · no fallback resource resolution · no GUI framework violation · no swallowed startup exception · no cleanup failure · no fabricated test evidence · no requirement over-claim.

## 30. Conditions

```
None
```

Nothing must be corrected before ET-058 is formally closed. Each candidate was assessed on risk rather than on coverage percentage: the one uncovered production path was **executed against the real toolkit by this reviewer** and found correct (§20), and the literal entry point was **launched by this reviewer** and returned both of its documented exit codes (§22.2). No open item has an unbounded failure mode at source level.

## 31. Observations

| ID | Observation |
|---|---|
| **O-1** | **Independence is now satisfied at the session and role level** — this review discharges Work Order §21 and Definition of Done item 9, the sole control IR-059 left open |
| **O-2** | **Authorization provenance remains non-Repository-verifiable.** The external ET-058 execution instruction is not a tracked artifact, so an auditor can confirm only that the Work Order disclaims self-authorization and that the Execution Record asserts an external authorization. Structural (IR-058 O-2, IR-059 O-2); correctly restated, not glossed; **not** an ET-058 defect. A governance improvement worth considering: record the authorizing instruction's text as a tracked artifact at execution time |
| **O-3** | **`build_placeholder_content`'s two real `ttk` statements are unexercised by the suite** — the only such production path. Bounded, disclosed (D-3/D-4, IR-059 O-3), and **independently verified correct by this review** against a real `Tk`/`ttk` 8.6 (text, `padding`, `justify`, and `pack` all accepted). The next UI stage should cover it with a fake-`ttk` substitution, which §20 item 3 demonstrates needs no display and no environment-conditional skip |
| **O-4** | **`GUI_STARTUP_ERRORS` is indexed positionally in three tests** (`…startup_errors.py:193, 215, 330`). Behaviourally correct, type-correct, and stable on supported Python/Tk — but it binds those tests to tuple position rather than exception identity, so adding a member would silently change what they exercise. Cosmetic; the production definition itself is sound and correctly placed in the one toolkit-importing module |
| **O-5** | **`main()` carries four factory seams in a 38-line function.** Each is exercised by a test, all default to production callables, and production behaviour is identical — independently confirmed. Still, a fifth should not be added without a test that requires it |
| **O-5a** | **One minor undisclosed deviation:** the resource-derivation static guard is applied to the four new production files, whereas Work Order §15 T5 words it over "the `desktop_app/` sources". No effect on the current tree, and the Work Order's own A6 `git grep` method — which I ran and reproduced — covers the full scope. Widening the guard's `parametrize` list to all `desktop_app` sources is a one-line change for a future stage |
| **O-6** | **`main()` lives in `composition.py`**, giving that module two jobs (dependency composition and the startup sequence with its error boundary). Reasonable at 121 lines and correctly disclosed as D-1; worth splitting once the startup path grows |
| **O-7** | **Three near-tautological assertions** (`not hasattr(module, "_CONFIG_DIR")` / `"_RESOURCE_ROOT"`, `CONFIG_DIR_NAME == "config"`, `len(modules) == len(names) + 1`). None is vacuous — each test's force comes from an armed monkeypatch — but the asserts themselves add no evidence and could mislead a later reader about what is proven |
| **O-8** | **AST static guards cannot see dynamic imports or dynamic attribute access** (`importlib.import_module("PySide6")`, `__import__`, `getattr(sys, "fro"+"zen")`, `ctypes`). Using `ast` rather than raw text is nonetheless the right call, because it is what lets the prohibitions be documented in prose without breaking their own guards. A future stage could add a runtime import-audit hook if the risk ever becomes material |
| **O-9** | **The "102 shell tests" figure is 71% parametrised static guards** (72 of 102 cases); roughly 30 cases carry distinct behavioural evidence. The Execution Record labels this honestly ("37 test functions → 102 cases (parametrized guards)"), so this is a reading caution, not a misstatement |
| **O-10** | **The startup error surface is `stderr` only** (D-2). Sound as implemented — a message box would require creating a new root during a failed startup, which X3 forbids presenting. Consequence to carry into packaging: a **windowed** (`--noconsole`) PyInstaller build has no console, so this message would be invisible to an end user. The phase that adds packaging must supply a GUI-visible fatal-error surface, or the fail-closed message will be silent in the shipped product |
| **O-11** | **Catalog and Matrix are stale by design** (§27) — third occurrence of the pattern. The reconciliation GOV item should be raised promptly and **must not** be folded into any ET. Not created, derived, or authorized here |
| **O-12** | **One immaterial factual error** in the Execution Record's size column: `main_window.py` recorded as 125 lines, actually 124 (§28) |
| **O-13** | **`main_window.py` imports `tkinter` at module top level** (authorized by Work Order §9). Consequence: on a Python build without Tk, `import desktop_app.shell` fails outright and all 116 ET-058 tests would error rather than skip. Immaterial in this environment (Tk 8.6 present) and irrelevant to a bundled Windows build, but worth knowing before any Tk-less CI runner is introduced |
| **O-14** | **The single pre-existing skip is unrelated to ET-058** — `tests/test_desktop_app_resource_locator.py:212`, symlink creation not permitted in this environment. Correctly reported as skipped and never counted as a pass. It leaves the Locator's symlink-escape rejection unproven **in this environment only**; the assertion itself exists and would run where symlink creation is permitted |

## 32. Release blockers

None of the following blocks ET-058's **source-level** closure; every one blocks a **Desktop release**. IR-058's eleven all stand, independently re-confirmed against the tree.

| ID | State |
|---|---|
| **RB-1** | Frozen binary end-to-end **unproven** — only a `sys.frozen` simulation exists |
| **RB-2** | **Advanced at source level only, not discharged** — a shell skeleton and entry point now exist; no user workflow, no validation presentation, no preview, no export interaction, and no launched packaged binary do |
| **RB-3** | No PyInstaller `.spec`, build, `dist/`, or binary — `git ls-files` confirms **empty** |
| **RB-4** | No published SHA-256 checksum |
| **RB-5** | No Windows 11 smoke test |
| **RB-6** | No offline security review |
| **RB-7** | No SBOM |
| **RB-8** | No unsigned-binary / SmartScreen disclosure |
| **RB-9** | No v0.3.0 Release Gate |
| **RB-10** | REQ-12214..REQ-12217 not implemented |
| **RB-11** | **No push, tag, or Release authorization exists anywhere in the Repository** — `main` is ahead 12 / behind 0; `origin/main` remains `v0.2.0` (`e8e906e`) |
| **RB-12** *(new, raised by this review)* | **No GUI-visible fatal-error surface.** Startup failures report only on `stderr` (O-10). A windowed PyInstaller build has no console, so the fail-closed message would be invisible to an end user. Must be resolved by the packaging or error-presentation phase before any Desktop release — **not** before ET-058's source-level closure |

**Desktop v0.3.0 remains not release-ready.**

---

## 33. IR-060 Decision

```
Approved with Observation
```

ET-058 did the smallest honest thing and stopped. Import of every shell module and of the entry point is inert — proven not by grep but by importing them with `Tk`, `mainloop`, all three service constructors, and every filesystem write armed to fail, under a frozen simulation with no resolvable resource root. Composition happens in exactly one function, constructs exactly one `AnalysisService` and one `ExportService` per startup, passes no `config_dir` so ET-057's locator default is the path actually exercised, and introduces no second resolver, no `parents[N]`, no CWD guess, and no executable-directory fallback. The window receives those same two instances by identity, constructs neither, runs nothing, schedules nothing, and enters the loop only from `start()`. Startup runs no analysis and writes no artifact — proven by doubles that raise if asked, not by an absence assertion. Every one of seven failure paths fails closed with a stable non-zero code, builds no window, enters no loop, substitutes no fallback, and destroys an already-created root exactly once while attempting no destroy when there was nothing to create; an unexpected `RuntimeError` and an event-loop failure both propagate rather than being laundered into an exit code. Nothing outside the nine authorized paths moved: I compared blob hashes and all three production modules, both package `__init__` files, `pyproject.toml`, the Catalog, the Matrix, ADR-0012, RCR-007, and all thirty-one pre-existing test files are **byte-identical**.

Two things this review adds rather than inherits. I launched the entry point as a real process — the one item IR-059 flagged as unperformed — and it returned `1` with a single readable `stderr` line when GUI creation failed against the real services and real packaged `config/`, and `0` through the real content builder on the success path. And I executed the one uncovered production path against a real `Tk`/`ttk` 8.6 root, confirming the placeholder widget's options are accepted and its text is intact. Both open risks IR-059 could only record, this review discharged.

| Gate | Verdict |
|---|---|
| Commit scope | **Pass** |
| Work Order compliance | **Pass** |
| Architecture | **Pass** |
| Tkinter boundary | **Pass** |
| Import inertness | **Pass** |
| Composition root | **Pass** |
| Service injection | **Pass** |
| Startup behaviour | **Pass** |
| Fail-closed behaviour | **Pass** |
| Root cleanup | **Pass** |
| Headless test adequacy | **Pass** |
| Test evidence accuracy | **Pass** |
| Governance record accuracy | **Pass** — one immaterial size error (O-12); every normative statement, count, status, and requirement state correct |
| Organization-independent review | **Satisfied** |

Fourteen observations are recorded. **No Defect. No Condition.** All eleven closure preconditions hold, so ET-058 may be recorded **Closed** at source level.

## 34. Organization-independent Review Decision

```
Organization-independent review satisfied
```

Different session, different agent instance, no participation in authoring, authorizing, executing, testing, recording, reviewing, or committing ET-058; all evidence rebuilt from the Repository, the commit objects, re-executed validation, and an independently written verification harness. Work Order §21 and Definition of Done item 9 are **discharged**. The one residual limitation — non-Repository-resident authorization provenance — is structural, disclosed at **O-2**, and not treated as satisfied.

## 35. ET-058 Final Status

```
Closed
```

Closed at **source level**, by this organization-independent review. Closure covers exactly: Desktop Shell skeleton, application entry point, dependency composition root, startup import inertness, startup fail-closed seam, headless startup verification, and Tkinter framework use. It covers **nothing** about user workflow, validation or error presentation, preview, export interaction, packaging, frozen binary, or release readiness.

## 36. REQ-12213 Final Status

```
Partially implemented
```

Unchanged by ET-058. Frozen binary end-to-end remains **Pending**: no `.spec`, no build, and no binary exists, and the only frozen behaviour exercised anywhere — including in this review's own harness — is a controlled `sys.frozen` / `sys._MEIPASS` **simulation**, which is **not** a binary end-to-end demonstration.

## 37. ET-059 Authorization Status

```
Not authorized, not scoped, not derived, not prepared, not started
```

`git grep -l "ET-059"` returns only the ET-058 Work Order, the ET-058 Execution Record, and IR-059 — in each case as a **prohibition**. No ET-059 artifact exists. **This review creates none, scopes none, derives none, and authorizes none**, and nothing in this document may be read as authorizing, scoping, or implying any subsequent ET, including ADR-0012 phase 4 (Validation and Error Presentation), phase 5 (Report Preview and Export), phase 6 (PyInstaller Packaging), or the GOV item that will reconcile the registries.

## 38. Push / Tag / Release Readiness

| Item | Status |
|---|---|
| Push | **Not ready** — no push authorization exists anywhere in the Repository, and this review grants none. `main` is ahead 12 / behind 0; nothing was pushed |
| Tag | **Not ready** — no tag was created; HEAD carries none; `v0.2.0` still points at `e8e906e` |
| GitHub Release | **Not ready** — RB-1..RB-12 all standing |

## 39. Files Changed

| File | Action |
|---|---|
| `tasks/IR-060-et-058-independent-product-and-governance-closure-review.md` | **Created** — this file, the only addition |

No existing file was modified, renamed, or deleted. No commit, no stage, no amend, no push, no tag, no GitHub Release. The Catalog, the Traceability Matrix, every ADR, every RCR, every committed ET/IR/GOV document, `pyproject.toml`, all production modules, and all test files are untouched. `wheelhouse/` was not entered, read, hashed, staged, or committed. All verification scripts this review used were written outside the Repository and removed afterwards.

## 40. Final Repository Status

| Command | Observed |
|---|---|
| `git status --short` | `?? tasks/IR-060-et-058-independent-product-and-governance-closure-review.md` and `?? wheelhouse/` — nothing else |
| `git diff --check` | exit **0** |
| `git diff --stat` | **empty** — no tracked file modified |
| HEAD | `fd03b4e8de5e2c6b46b94613a4c87abf78ef735a`, unchanged |
| Branch / divergence | `main`, ahead 12 / behind 0 of `origin/main` |
| Tag at HEAD | none |

---

## Traceability

IR-060 (this review, **organization-independent**, closing ET-058 at source level); IR-059 (**session-level**, supporting evidence only, its O-3 de-risked and O-4 discharged here); ET-058 Work Order (**Proposed — not authorized for execution**, unedited, 414 lines) and ET-058 Execution Record (**Complete — independent review pending**), both treated as objects under review; ET-058 commit `fd03b4e8de5e2c6b46b94613a4c87abf78ef735a`, parent `756b6d16d3ad9dbc09bc96ae9b172e5f0ca66261`; ADR-0012 (**Accepted**, unmodified) **D1/D2/D3/D6/D7/D8/D9/D10/D11** and Phase K item 3; RCR-007 (**Approved**, unmodified) REQ-12201/12202/12203/12204/12219/12220/12222 directly, REQ-12206/12207/12213 partially, REQ-12205/12208/12209/12210/12211/12212/12214..12217/12221 unsatisfied, REQ-12218 preserved; DOC-004 **v1.12.0** and `spec/governance/traceability-matrix.md` (GOV-001) — both **unmodified and stale** (O-11), reconciliation reserved for a later separately authorized GOV item **not created here**; GOV-008 (Complete, IR-048); GOV-009 (Closed, IR-054); GOV-010 (**Closed**, IR-057 session-level, IR-058 organization-independent); ET-054 (evidence boundary); ET-055 (`936a61d`, IR-049); ET-056 (`e524ece`, IR-050, IR-051); ET-057 (**Closed**, `eece362`, IR-055, IR-056) — all three production modules **byte-identical across ET-058**; IR-056 **O-4** (package exports untouched) and **O-5** (`sys.modules` restored in new tests); IR-058 **O-1/O-2** and **RB-1..RB-11** (all standing), plus **RB-12** raised here; ET-059 (**not authorized, not scoped, not derived, not prepared, not started**); EDS-ET-001, EDS-LC-001, EDS-TRACE-001, EDS-RUNTIME-001, EDS-IR-001.
