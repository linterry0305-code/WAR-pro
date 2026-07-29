# ET-056 - Desktop Resource Locator and Frozen Runtime Path Resolution (Execution Record)

| Field | Value |
|---|---|
| Status | Complete |
| Date | 2026-07-29 |
| Work order | `tasks/ET-056-desktop-resource-locator-work-order.md` |
| Independent review | `tasks/IR-050-et-056-desktop-resource-locator-review.md` |

## Baseline verification (performed before any work)

| Check | Observed | Expected |
|---|---|---|
| Repository root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` | matched |
| Current branch | `main` | matched |
| HEAD | `936a61db8e1efa43be42b0e78631070abcaea75a` | matched |
| Parent | `d6035e19563235824708ae9fbd8be533981273eb` | matched |
| `git status --short` | `?? wheelhouse/` (only entry) | matched |
| `v0.2.0^{}` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` | consistent |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` | consistent |
| ahead / behind | ahead 3, behind 0 | consistent |

No deviation from the expected baseline was found, so no stop-and-report condition was triggered.

## Files created

| File | Purpose |
|---|---|
| `desktop_app/resource_locator.py` | `ResourceLocator`, `ResourceError`, `RuntimeMode`, `is_frozen`, directory-name and required-config constants |
| `tests/test_desktop_app_resource_locator.py` | 35 test functions / 43 collected cases |
| `tasks/ET-056-desktop-resource-locator-work-order.md` | This Work Order's own record |
| `tasks/IR-050-et-056-desktop-resource-locator-review.md` | Independent review |
| `tasks/ET-056-desktop-resource-locator-execution-record.md` | This file |

## Files updated

None. `git status --short` before staging showed exactly three new paths plus the
pre-existing `?? wheelhouse/`, and **no modified file at all** — no `M` entry. In
particular `desktop_app/__init__.py`, `desktop_app/application/__init__.py`,
`desktop_app/application/analysis_service.py`, and
`desktop_app/application/export_service.py` are unchanged. The Locator is reachable as
`from desktop_app.resource_locator import ResourceLocator`; it was deliberately **not**
re-exported through any `__init__.py`, because doing so would have required modifying an
existing file for no functional gain.

## Resource Locator public API

```python
class RuntimeMode(str, Enum): SOURCE = "source"; FROZEN = "frozen"

def is_frozen() -> bool: ...

class ResourceError(Exception):
    def __init__(self, message: str, *, path: Path | None = None) -> None: ...

class ResourceLocator:
    def __init__(self, base_path: Path | None = None) -> None: ...
    mode: RuntimeMode           # property
    base_path: Path             # property
    def config_dir(self) -> Path: ...
    def config_path(self, filename: str | Path) -> Path: ...
    def schema_dir(self) -> Path: ...
    def schema_path(self, relative: str | Path) -> Path: ...
    def template_dir(self) -> Path: ...
    def template_path(self, relative: str | Path) -> Path: ...
    def resource_path(self, relative: str | Path) -> Path: ...
    def is_within_resource_root(self, path: str | Path) -> bool: ...
```

Module constants: `CONFIG_DIR_NAME`, `SCHEMA_DIR_NAME`, `TEMPLATE_DIR_NAME`,
`REQUIRED_CONFIG_FILENAMES` (the four `config/*.yaml` files named by ADR-0012 D7).

No `argparse`, `sys.argv`, `print`, or `sys.exit`; no Tkinter, file dialog, or messagebox
import; no GUI object of any kind crosses this API — every value in and out is a `Path`,
`str`, `bool`, or enum member.

## Runtime path resolution behaviour

| Runtime | Resolution |
|---|---|
| Source checkout | `Path(__file__).resolve().parents[1]`, computed once at import as the Repository root |
| Editable install | Identical — an editable install leaves `desktop_app/` in the source tree, so the same derivation holds |
| PyInstaller `--onedir` | `sys._MEIPASS` first; then the executable's directory; then the executable's `_internal/` subdirectory — covering the PyInstaller 5.x (resources beside the exe) and 6.x (`_internal/`) onedir layouts |
| Future frozen runtime | Anything setting `sys.frozen` takes the same frozen search order; nothing is onedir-specific |
| Explicit override | `ResourceLocator(base_path=...)` constructor argument only. **No environment-variable override exists**, deliberately: resource resolution must not be redirectable by ambient process state that no review saw |

A frozen candidate is accepted only if it actually contains `config/`; candidates are
de-duplicated in order. If no candidate qualifies, construction raises `ResourceError`
naming every path searched — a frozen runtime **never** falls back to a source-tree path
(covered by a dedicated test asserting the Repository root does not appear in the error).

## Current-working-directory independence

`Path.cwd()`, `os.getcwd`, and `os.chdir` are absent from the module's executable code.
This is verified by AST inspection (`ast.walk` over the parsed module, asserting `cwd`,
`getcwd`, and `chdir` appear in no `Attribute` or `Name` node) rather than by text
grepping — the module docstring legitimately *mentions* `Path.cwd()` while promising not to
call it, and EDS-001's Runtime Boundary Standard states that mentioning a prohibited
capability in text is not a violation, only imports/calls/behaviour are. A second test
resolves `config_dir()` before and after `monkeypatch.chdir(tmp_path)` and asserts both
results are the same Repository-root path.

## Fail-closed path validation

Single error type for the whole module (`ResourceError`), so a caller needs exactly one
`except` clause whether a name was malformed or a resource was simply absent.

| Condition | Result |
|---|---|
| Missing resource root under a frozen build | `ResourceError` at construction, naming every searched path |
| `base_path` that is missing, or is a file | `ResourceError` at construction |
| Missing `config/`, `schemas/`, or `templates/` directory | `ResourceError` ("Resource directory not found") |
| `config/` present but any of the four required files missing | `ResourceError` naming the missing file(s) |
| Missing individual file | `ResourceError` ("Resource file not found") — never a non-existent path returned as if valid |
| Name containing `..` in any position (`../x`, `a/../../x`, `..`) | `ResourceError` ("must not traverse upwards") |
| Absolute name, or one carrying a drive/root anchor | `ResourceError` ("must be relative") |
| Empty or whitespace-only name | `ResourceError` ("must not be empty") |
| Name containing a NUL character | `ResourceError` ("NUL") |
| Resolved path outside its category root (e.g. via symlink) | `ResourceError` ("escapes its resource root") |

Nothing is created, defaulted, downloaded, or silently substituted on any failure path. A
dedicated test snapshots the full recursive listing of a synthetic resource root before and
after a mixed sequence of successful and failing calls and asserts it is byte-for-byte the
same set of paths: the Locator is read-only.

## Config / schema / template scope reconciliation (ADR-0012 D7)

Only the four `config/*.yaml` files are Required-at-runtime, and `config_dir()` verifies the
complete set before returning — so an incomplete packaged build fails once, at one place,
instead of surfacing later as separate engine-level `ValueError`s at up to four different
points in a run. `schemas/` and `templates/` are outside v0.3.0's packaging scope per
ADR-0012 D7, so they are resolvable when present and fail closed when absent, and are never
required at construction. A dedicated test asserts that with `schemas/` absent, `config_dir()`
still works — i.e. a valid v0.3.0 frozen build that packages no schemas is not broken by this
module. This Work Order adds no directory to the packaging scope.

`templates/` exists in this checkout as an empty, untracked directory (it contains no
tracked file, so a fresh clone would not have it). Template resolution is therefore tested
against synthetic packaged layouts under `tmp_path`, never against the Repository's own
`templates/`, so the tests do not depend on an untracked directory's presence.

## REQ-12211 read-side support (no output-path responsibility taken)

`is_within_resource_root(path)` is a read-only predicate letting a future caller refuse an
output directory that points into packaged-resource space (under a frozen build, PyInstaller's
extraction path, which is not an output location and is not guaranteed to persist). It decides
nothing on the caller's behalf, writes nothing, and does **not** modify or wrap `ExportService`
— ET-055's module is untouched. Output writing remains entirely the Export Service's
responsibility.

## Runtime boundary check (EDS-RUNTIME-001)

| Capability | Status |
|---|---|
| AI / LLM | Not added |
| Decision / Recommendation / Scoring | Not added — this module resolves paths only; it reads no config *content* and interprets no analytical value |
| Repository / Search | Not added |
| Scheduler / Background Job | Not added |
| Database / Cache | Not added |
| Network Call / Crawler / External API | Not added |

Verification method: (1) AST import analysis asserting the module's entire import set is
exactly `{__future__, sys, enum, pathlib}` — no third-party package, no `war_pro`, no GUI
toolkit, nothing network- or process-capable; (2) a text scan for `import requests`,
`import urllib`, `import socket`, `import http.client`, `import subprocess`,
`import webbrowser`, `import tkinter`, `import war_pro`, `from war_pro`, `os.startfile`,
`import PyInstaller` — zero hits; (3) an isolated-import test that clears `desktop_app*` from
`sys.modules`, imports `desktop_app.resource_locator`, and asserts no module under any of
those roots newly appears in `sys.modules`. The module also adds no new dependency:
`pyproject.toml` is unchanged and its eight-package closure (ADR-0008 / RCR-001) is untouched.

## Testing Results

### Focused tests

`tests/test_desktop_app_resource_locator.py`: **42 passed, 1 skipped** (35 test functions,
43 collected cases). Coverage: source-checkout root derivation; each of the four required
config files; CWD independence (both AST and behavioural); AST-verified import closure;
explicit `base_path` override and its rejection of a missing path / a file; missing config
directory; incomplete required-config set; unknown config file; "missing resource never
returns a non-existent path" across all four accessors; four traversal shapes; absolute
name; three empty/whitespace names; NUL character; symlink escape; containment of every
resolved path; schema resolution including a nested `knowledge/…` path; schema directory
absent while config still works; template directory and file resolution from a packaged
layout; template directory absent; generic `resource_path`; frozen resolution via
`sys._MEIPASS`; frozen fallback to the executable directory; frozen fallback to
`_internal/`; frozen with no packaged resources failing closed; frozen never falling back to
the source tree; `_MEIPASS` winning over the executable directory; `is_within_resource_root`
for REQ-12211; read-only/no-side-effect verification; repeat-call consistency; forbidden-token
scan; isolated-import scan; and a real end-to-end run of the untouched ET-054
`AnalysisService(config_dir=locator.config_dir())` over `examples/2330_v2_input.json`.

**Disclosed skip (1):** `test_symlink_escaping_the_resource_root_is_rejected` skips when the
OS refuses symlink creation — which is the case on this Windows 11 host without Developer
Mode or elevation. The escape guard itself is unconditional code
(`resolved.is_relative_to(root.resolve())`); on this host it is proven by the four `..`
traversal cases and the containment assertion, while the symlink case specifically is
**not** executed here and would run on a POSIX host or an elevated/Developer-Mode Windows
host. This is stated rather than presented as a passing check.

### Regression of prior Desktop work

`tests/test_desktop_app_analysis_service.py` (ET-054) + `tests/test_desktop_app_export_service.py`
(ET-055): **28 passed**, unchanged (11 + 17).

### Full Regression

`pytest` (whole suite, from the Repository root): **319 passed, 1 skipped, 2 warnings in
2.26s**. Prior baseline was 277 passed; 277 + 42 new passes = 319, plus the one disclosed
skip = 43 new collected cases. The 2 warnings are the pre-existing
`jsonschema.RefResolver` deprecation warnings from `tests/test_knowledge_repository_runtime.py`,
unrelated to this change. No failure, error, collection error, or unexpected skip.

## pip check

`No broken requirements found.`

## git diff --check

Pass (staged diff) — no whitespace error, no trailing-whitespace or space-before-tab hit.

## wheelhouse/ handling

`wheelhouse/` was not entered, read, hashed, modified, staged, or committed. It remains
`?? wheelhouse/` after this Work Order, exactly as at baseline. Staging was performed by
naming the five authorized paths explicitly — no `git add -A`, `git add .`, or `git commit -a`
was used.

## Commit Status

Committed — single commit, see the Commit-object Verification in this Work Order's delivery
summary. No push, no tag, no GitHub Release.

## Traceability

ET-056 (this record); ET-055 (Completed); ET-054 (Completed); ADR-0012 D7/D8 (Accepted);
RCR-007 (Approved); GOV-008 (Finalized and Commit-Bound); REQ-12213 (primary), REQ-12211
(read-side support), REQ-12202/12203/12204/12212 (boundary constraints); EDS-RUNTIME-001;
IR-050 (Independent Review).
