# IR-050 - ET-056 Desktop Resource Locator Review

| Field | Value |
|---|---|
| Status | Approved with Observation |
| Date | 2026-07-29 |
| Scope | Independent review of ET-056's `desktop_app/resource_locator.py` and `tests/test_desktop_app_resource_locator.py` |
| Reviewer role | Independent Reviewer (distinct from the ET-056 authoring role) |

## Baseline and file-scope check

`git status --short` re-run independently shows exactly:

```
?? desktop_app/resource_locator.py
?? tests/test_desktop_app_resource_locator.py
?? wheelhouse/
```

(plus this Work Order's own three `tasks/` documents). There is **no `M` entry at all** —
not one existing file was modified. `git diff --stat` re-run independently over
`desktop_app/application/analysis_service.py`, `desktop_app/application/export_service.py`,
`desktop_app/__init__.py`, `desktop_app/application/__init__.py`, `pyproject.toml`,
`scripts/`, `config/`, and `schemas/` returns empty for every one of them. The Execution
Record's "Files updated: None" claim is therefore accurate and independently confirmed.
**Pass.**

## No GUI / no Desktop Shell / no PyInstaller artefact check

Independently searched the working tree (excluding `.venv/`, `wheelhouse/`, `.git/`) for
`*.spec` and `main.py`: zero hits. `Test-Path build` → False; `Test-Path dist` → False;
`Test-Path desktop_app/__main__.py` → False. No `desktop_app/presentation/` exists. No
Tkinter widget, window, dialog, or event-loop construct appears anywhere in the reviewed
module — its entire public surface takes and returns `Path`/`str`/`bool`/enum values.
**Pass.**

## Runtime-boundary check (EDS-RUNTIME-001)

Independently re-grepped `resource_locator.py` for `import requests`, `import urllib`,
`import socket`, `import http.client`, `import subprocess`, `import webbrowser`,
`import tkinter`, `import war_pro`, `from war_pro`, `os.startfile`, `import PyInstaller`:
zero matches. The module's own AST-verified import closure is exactly
`{__future__, sys, enum, pathlib}` — standard library only, and `pyproject.toml` is
unchanged, so ADR-0008 / RCR-001's eight-package closure is untouched and no new dependency
was introduced. No AI/LLM, scoring, repository/search, scheduler, database/cache, or network
capability is added. **Pass.**

## Read-only / no-side-effect check

Independently re-grepped the module for `open(`, `write_text`, `mkdir`, and `unlink`: zero
matches. The only filesystem operations present are `is_dir()`, `is_file()`, `resolve()`,
and path joining. The Execution Record's "read-only" claim is not merely asserted in prose:
`test_resolution_is_read_only_and_creates_nothing` snapshots the recursive listing of a
synthetic resource root, runs a mixed sequence of succeeding and failing calls, and asserts
the listing is unchanged. **Pass.**

## Current-working-directory independence check (the core REQ-12213 risk)

Read the resolution path directly. Source mode uses a module-level
`Path(__file__).resolve().parents[1]`; frozen mode uses `sys._MEIPASS` / `sys.executable`.
`Path.cwd()`, `os.getcwd`, and `os.chdir` appear nowhere in executable code — verified here
by the same AST inspection the test uses (`cwd`, `getcwd`, `chdir` absent from every
`Attribute` and `Name` node), which I specifically checked is *not* a text grep: the module
docstring does mention `Path.cwd()` while promising not to call it, and a naive text check
would have produced a false positive. That is the correct reading of EDS-001's Runtime
Boundary Standard ("text that merely mentions a prohibited capability is not a violation").
The behavioural test (`monkeypatch.chdir` before/after) independently confirms identical
resolution. **Pass.**

## Frozen-runtime resolution check (REQ-12213 / REQ-12212)

The frozen search order is `sys._MEIPASS` → executable directory → executable
`_internal/`, each accepted only if it actually contains `config/`, de-duplicated in order.
This covers both PyInstaller onedir layouts (5.x resources beside the exe, 6.x under
`_internal/`) and is exercised by three separate tests plus a precedence test asserting
`_MEIPASS` wins when both candidates are valid. Critically,
`test_frozen_runtime_never_falls_back_to_the_source_tree` asserts the Repository root does
not appear in the raised error — so a frozen build with no packaged resources fails loudly
rather than silently resolving against a source tree that will not exist on a user's
machine. This is the exact failure mode ADR-0012 D7 was written to prevent, and it is
tested, not assumed. **Pass.**

I note the frozen tests simulate PyInstaller by monkeypatching `sys.frozen`/`sys._MEIPASS`
against synthetic directory layouts, not by building a binary. That is the correct choice
here: this Work Order explicitly prohibits creating a `.spec` file or running a build, so
simulation is the only available evidence, and the Execution Record does not claim a real
frozen binary was produced or launched.

## Fail-closed validation check

Read `_resolve_within` directly. Order of checks: NUL → empty/whitespace → absolute or
drive/root anchor → any `..` component → post-`resolve()` containment inside the category
root. The final containment check is what makes this robust rather than pattern-matching:
even a name that passes the syntactic checks cannot escape, because the resolved result must
still lie under the root. Every rejection raises `ResourceError` — one error type for the
whole module, no mixed `ValueError`/`ResourceError` taxonomy for a caller to untangle. A
missing resource is never returned as a path; `test_missing_resource_never_returns_a_nonexistent_path`
asserts this across all four accessors at once. **Pass.**

## Required-config completeness check

`config_dir()` verifies all four `REQUIRED_CONFIG_FILENAMES` before returning, naming the
missing ones. Reading `evidence/pipeline.py` and `decision/engine.py`'s construction paths
confirms the four are genuinely all needed for a run (three by `EvidencePipeline`, the
fourth by `DecisionEngine`), so this is a real precondition rather than an invented one, and
consolidating it here turns up to four late, separate engine `ValueError`s into one early,
readable failure. `config_path()` deliberately does *not* impose the completeness check, so a
caller wanting one file is not forced to satisfy the whole runtime set — an appropriate
split. **Pass.**

## ADR-0012 D7 scope-boundary check

ADR-0012 D7 excludes `schemas/` and `templates/` from v0.3.0 *packaging* scope while the
Work Order requires schema and template path resolution. The implementation reconciles these
correctly: only `config/` is Required-at-runtime; schema/template resolution fails closed
when the directory is absent, and `test_schema_directory_absent_fails_closed_not_silently`
explicitly asserts that `config_dir()` still works in that state — i.e. a conforming v0.3.0
frozen build that ships no schemas is not broken by this module. Nothing in the module or
its tests adds a directory to the packaging scope, and the Execution Record states this
boundary rather than glossing it. **Pass.**

## No business logic / no second analysis path check

The module reads no config *content* — it resolves paths and performs existence checks only.
It imports no `EvidencePipeline`, `DecisionEngine`, `WuzhiReviewCommittee`,
`MorningReportBuilder`, `AnalysisService`, or `ExportService`, and computes no score,
posture, confidence, or stance (REQ-12219). The one integration test constructs the real,
unmodified `AnalysisService(config_dir=locator.config_dir())` and runs it over
`examples/2330_v2_input.json`, asserting the real five-member committee output — proving the
resolved path actually drives the untouched ET-054 service, which is the only claim that
matters here. **Pass.**

## REQ-12211 boundary check

`is_within_resource_root()` is a pure predicate. It writes nothing, refuses nothing on the
caller's behalf, and does not wrap, subclass, or modify `ExportService` — ET-055's module is
byte-identical to its committed state (`git diff --stat` empty). Adding the read-side check
here rather than inside `ExportService` respects this Work Order's "do not modify
ExportService" prohibition while still making REQ-12211 checkable by a future shell.
**Pass.**

## `wheelhouse/` untouched check

`git status --porcelain=v1` re-run independently still shows `?? wheelhouse/` — untracked,
unstaged, unmodified, exactly as at baseline. No test file in
`tests/test_desktop_app_resource_locator.py` references `wheelhouse` in any path; every test
that touches the filesystem writes only under `tmp_path`. Staging was done by naming
authorized paths explicitly rather than with `git add -A`/`.`. **Pass.**

## Test-evidence honesty check

Full regression re-read from the run output: **319 passed, 1 skipped, 2 warnings**. The
skip is `test_symlink_escaping_the_resource_root_is_rejected`, skipped because this Windows
11 host refuses symlink creation without Developer Mode/elevation. The Execution Record
discloses this explicitly and does **not** count it as a passing check — it states that the
symlink case specifically was not executed on this host, while the containment guard it
targets is unconditional code also covered indirectly by the four `..` traversal cases. The
2 warnings are the pre-existing `jsonschema.RefResolver` deprecations from
`tests/test_knowledge_repository_runtime.py`, present before this change. Arithmetic checks
out: 277 prior + 42 new passes = 319. **Pass.**

## Findings

**Blocking Findings:** None.

**Non-blocking Observations:**

1. **Symlink-escape test is environment-conditional.** On this Windows 11 host it skips. The
   guard is unconditional code and the traversal cases cover the same containment
   assertion, but the specific symlink scenario has not been executed in this environment.
   If a POSIX or Developer-Mode Windows runner is ever added to this project's verification
   routine, that skip should be re-checked as a pass rather than left permanently unproven.
2. **Frozen behaviour is simulated, not built.** Correct for this Work Order's prohibitions,
   but the first real PyInstaller `--onedir` build (a future, separately-authorized Work
   Order) remains the only thing that can confirm the assumed `_MEIPASS` / `_internal`
   layout matches the actual PyInstaller version used. The search order is deliberately
   tolerant of both known layouts, which lowers but does not eliminate that risk.
3. **Locator is not re-exported from any `__init__.py`.** Callers must use
   `from desktop_app.resource_locator import ResourceLocator`. This was a deliberate choice
   to avoid modifying an existing file, and it is disclosed in the Execution Record. If a
   future Work Order is already modifying `desktop_app/__init__.py` for other reasons,
   adding the re-export there would be a reasonable tidy-up — it is not required now.

## Decision

```
Approved with Observation
```

## Traceability

ET-056; ET-055 (Completed); ET-054 (Completed); ADR-0012 D7/D8 (Accepted); RCR-007
(Approved); GOV-008 (Finalized and Commit-Bound); REQ-12213, REQ-12211, REQ-12202,
REQ-12203, REQ-12204, REQ-12212, REQ-12219; EDS-RUNTIME-001.
