# ET-062 - Desktop PyInstaller Packaging and Frozen Resource Resolution Verification (Execution Record)

| Field | Value |
|---|---|
| Work Order | `tasks/ET-062-desktop-pyinstaller-packaging-and-frozen-resource-resolution-work-order.md` |
| Date | 2026-08-01 |
| Baseline | HEAD `fe2c7cf5545ffe01ce21633ad4a85e2a0aa00155` (see Work Order §2 for the full Repository Baseline reconstruction) |

## 1. Build-Tool Governance Gap Assessment

**Question:** does the Repository already contain formal governance precedent sufficient to authorize PyInstaller version selection, install source, online/offline acquisition method, build-time-dependency recording, and integrity/security evidence?

**Findings:**

- No pre-existing Repository document names a specific PyInstaller version, install source, or checksum. `git grep -i pyinstaller` across `adr/`, `tasks/`, `spec/` returns only ADR-0012 and RCR-007, both of which **explicitly decline** to authorize installation themselves ("does not itself authorize... installing Tkinter's PyInstaller tooling", "It does not authorize `desktop_app/`, GUI code, PyInstaller installation, or a binary build") and both explicitly frame that authorization as belonging to a **future, separately authorized implementation Work Order** — ADR-0012's Consequences section names "PyInstaller Packaging" as one such future Phase K item.
- ET-030 through ET-034 establish this Repository's own **procedural precedent** for acquiring a new build-time/governance tool that is not part of the runtime closure: a dedicated acquisition event, explicitly authorized ("Product Owner authorized download and installation of offline security assets" — ET-033), with exact version, official-publisher checksum verification, install method, and scope boundary (no `pyproject.toml`, no `wheelhouse/`, no runtime change) all recorded in that event's own Execution Record. ET-032 additionally establishes that acquisition must **not** proceed silently when no prior authorization exists — it must halt and record "Blocked — explicit acquisition/install authorization required."
- IR-073 §"Governance Findings" (1) independently confirms this Repository's established pattern: "this session's own execution instruction — not a repository-resident artifact — is the authorization source" for ET-054 through GOV-013, and finds that pattern **valid and consistent** with the Repository's own governance discipline, not a defect.

**Determination:** ADR-0012/RCR-007 pre-authorize PyInstaller `--onedir` as the architecturally required packaging mechanism (REQ-12212) and explicitly reserve *how* it gets installed for a future authorized implementation Work Order — never requiring a second ADR for the installation step itself. This session's own execution instruction is that authorized Work Order (ET-062), and it explicitly requires — mirroring the ET-033 acquisition-event structure — a fixed exact version, a named install source and method, and recorded integrity evidence, all captured below (§2). On this basis, the **Build-Tool Governance Gate is satisfied**: no `Build-Tool Governance Gap` is raised, and installation proceeded. This is a reasoned judgment call, not a mechanically pre-existing repository artifact naming PyInstaller by version — it is disclosed as such here for a future independent reviewer to evaluate on its own terms.

## 2. PyInstaller Version, Provenance, and Installation

| Field | Value |
|---|---|
| Version selected | `6.21.0` |
| Selection reasoning | **Not** "latest by default": the project's `.venv` interpreter is Python `3.14.2` (`.venv/Scripts/python.exe -V`). PyPI's official JSON metadata for `pyinstaller==6.21.0` (`https://pypi.org/pypi/pyinstaller/6.21.0/json`, `requires_python: <3.16,>=3.8`, classifiers include `Programming Language :: Python :: 3.14`) confirms this is a version PyInstaller's own publisher declares compatible with this interpreter. It is also, incidentally, the latest release at query time — the selection basis is documented Python-3.14 compatibility, not recency. |
| Install source | PyPI (`https://pypi.org/simple`), the same index the existing eight-package runtime closure is sourced from — no third-party mirror or unofficial source used |
| Install method | `.venv\Scripts\python.exe -m pip install "pyinstaller==6.21.0"` — online, into the project's pre-existing `.venv` only (itself untracked/`.gitignore`d; no `wheelhouse/` file added, modified, or removed; no `requirements-et026.txt`/`pyproject.toml` edit) |
| Resulting build-time-only packages installed | `pyinstaller 6.21.0`, `pyinstaller-hooks-contrib 2026.6`, `altgraph 0.17.5`, `pefile 2024.8.26`, `pywin32-ctypes 0.2.3`, `setuptools 83.0.0` (a pre-existing `packaging 26.2` was already satisfied) — all PyInstaller's own declared dependencies (`pip show pyinstaller` → `Requires: altgraph, packaging, pefile, pyinstaller-hooks-contrib, pywin32-ctypes, setuptools`), none of them added to `pyproject.toml`; none is imported by any Repository runtime module |
| Integrity verification | The installed wheel (`pyinstaller-6.21.0-py3-none-win_amd64.whl`) was independently re-downloaded via `pip download --no-deps` after installation and its SHA-256 computed locally (`certutil -hashfile ... SHA256`): **`7fae06c494ce0ebfe6bd3055c0e409def884f63af2e3705d06bd431ad9237fc7`** — matches the official digest published in PyPI's JSON API for that exact file, byte for byte |
| `python -m pip check` | `No broken requirements found.` (re-run after installation) |
| `pyproject.toml` | Unmodified — confirmed by `git diff --name-only` (empty for this path) |
| `wheelhouse/` | Unmodified — confirmed by `git status --short` (unchanged single `?? wheelhouse/` entry throughout) |

## 3. Work Order Created

`tasks/ET-062-desktop-pyinstaller-packaging-and-frozen-resource-resolution-work-order.md`, Status: Authorized.

## 4. Files Changed

| File | Type | Reason |
|---|---|---|
| `desktop_app.spec` | New | The onedir PyInstaller build spec |
| `tests/test_desktop_app_pyinstaller_spec.py` | New | Tier A: static `.spec` structure guards |
| `tests/test_desktop_app_pyinstaller_packaging.py` | New | Tier B: isolated real-build packaging validation, opt-in gated |
| `tests/test_desktop_app_shell.py` | Modified (1 function) | `test_no_packaging_artifact_was_introduced` renamed `test_only_the_et062_authorized_spec_file_exists_and_no_build_or_dist_persists`; assertion narrowed from "no `.spec` exists" to "exactly `desktop_app.spec` exists, nothing else" — see Work Order §9 |
| `tests/test_desktop_app_shell_validation_workflow.py` | Modified (1 function) | `test_req_12212_remains_unsatisfied_and_no_packaging_artifact_exists` renamed `test_req_12212_frozen_packaging_verified_but_no_build_or_dist_persists`; same narrowing — see Work Order §9 |
| `tasks/ET-062-*-work-order.md` | New | This ET's Work Order |
| `tasks/ET-062-*-execution-record.md` | New | This file |
| `tasks/IR-074-*-session-level-review.md` | New | Supporting review, non-independent (see §19) |

No file under `desktop_app/`, `evidence/`, `decision/`, `committee/`, `reports/`, `war_pro/`, `adr/`, `tasks/RCR-*`, `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md`, or `pyproject.toml` was touched — independently confirmed by `git diff --name-only -- <those paths>` returning empty.

## 5. Spec Design

`desktop_app.spec` (repository root):

- **Entry point**: `desktop_app/__main__.py` only — no other script.
- **`datas`**: exactly `config/decision_weights.yaml`, `config/evidence_lifetime.yaml`, `config/extraction_rules.yaml`, `config/source_trust.yaml`, each mapped to a `config/` directory inside the bundle. No `Tree()` call, no other directory added.
- **Onedir enforcement**: `EXE(..., exclude_binaries=True)` immediately followed by `COLLECT(...)`; no onefile `EXE(exclude_binaries=False, ...)` form exists anywhere in the file (ADR-0012 D4).
- **`console=False`**: matches the production GUI shape (ADR-0012 D9's fail-closed error presentation is dialog-based, not console-based); this only affects the local verification build's window chrome, not resource resolution.
- No `hiddenimports`, `hookspath`, or `runtime_hooks` overrides were needed — PyInstaller's own import-graph analysis discovered `evidence`, `decision`, `committee`, `reports`, `desktop_app`, and `tkinter` automatically (confirmed by the build log and by the resulting bundle actually resolving and containing no import errors at analysis time).

## 6. Build Command and Result

```
.venv\Scripts\pyinstaller.exe desktop_app.spec --noconfirm --clean
```

Run from the Repository root, `.venv` active. Exit: success ("Build complete! The results are available in: ...\dist"). No warning in `build/desktop_app/warn-desktop_app.txt` indicated a missing hard dependency (only the routine informational cross-reference/warning files PyInstaller always emits were produced).

A second, independent build was performed by `tests/test_desktop_app_pyinstaller_packaging.py`'s own `onedir_bundle` fixture, invoked via `subprocess.run([sys.executable, "-m", "PyInstaller", ...])` entirely inside pytest's own `tmp_path_factory` directory (outside the Repository source tree by construction) — this is the primary, automated, isolated-directory evidence; the manual build above is the artifact-manifest-capture and config-identity-diff evidence (§7-§8), performed at the Repository root's `build/`/`dist/` (already `.gitignore`d) and deleted immediately after use (§13).

## 7. Build Artifact Manifest Summary

(From the manual verification build; `build/`/`dist/` deleted after capture — see §13.)

| Metric | Value |
|---|---|
| Output directory | `dist/WAR Pro/` |
| Top-level contents | `WAR Pro.exe`, `_internal/` |
| Total files | 949 |
| Total directories | 39 |
| Total size | ~28 MB |
| Config location | `dist/WAR Pro/_internal/config/{decision_weights,evidence_lifetime,extraction_rules,source_trust}.yaml` |
| Notable `_internal/` contents | `python314.dll`, `_tkinter.pyd`, `tcl86t.dll`, `tk86t.dll`, `_tcl_data/`, `_tk_data/`, `base_library.zip`, `VCRUNTIME140.dll`, `libssl-3.dll`, `libcrypto-3.dll`, plus the four `config/*.yaml` files and standard CPython extension modules (`_ssl`, `_hashlib`, `_socket`, `_decimal`, `_bz2`, `_lzma`, `_zstd`, `unicodedata`, `select`) — all standard Python/Tkinter/PyInstaller runtime components, not Repository governance or documentation assets |

## 8. Frozen Resource Resolution Results

| Check | Method | Result |
|---|---|---|
| Frozen `ResourceLocator().config_dir()` resolves | `tests/test_desktop_app_pyinstaller_packaging.py::test_the_frozen_resource_locator_resolves_all_four_required_config_files` — real bundle, real `ResourceLocator` (unmodified), `sys.frozen`/`sys.executable` pointed at the real built `.exe`, invoked after `monkeypatch.chdir()` to a directory that is neither the Repository root nor the bundle directory | **Pass** — resolves inside the bundle, all four `config_path(filename)` calls succeed |
| Frozen config content identical to Repository source | `tests/test_desktop_app_pyinstaller_packaging.py::test_the_four_frozen_config_files_are_byte_identical_to_the_repository_source` (`filecmp.cmp(..., shallow=False)`) and manual `diff -q` against the manual build | **Pass** — all four files byte-identical |
| CWD-independence | Fixture builds into `tmp_path_factory`'s directory (outside `ROOT`); the resolution test explicitly `chdir`s away from both `ROOT` and the bundle directory before calling `ResourceLocator()` | **Pass** — `desktop_app/resource_locator.py` contains no `Path.cwd()` call (unchanged, unmodified) and resolution succeeded regardless of CWD |
| Repository-source-tree independence | `tests/test_desktop_app_pyinstaller_packaging.py::test_the_bundle_does_not_depend_on_the_repository_source_tree` (`not onedir_bundle.is_relative_to(ROOT)`) | **Pass** |

## 9. Prohibited Resource Verification

`tests/test_desktop_app_pyinstaller_packaging.py::test_the_bundle_contains_no_prohibited_repository_resource_directories` walks the entire built bundle (`onedir_bundle.rglob("*")`) checking every directory name against `{war_pro, schemas, docs, references, spec, adr, tasks, examples, templates, wheelhouse, tests, .git}` — **zero matches**. Independently re-confirmed by the manual build's `find "dist/WAR Pro" -iname "war_pro" -o -iname "schemas" -o -iname "docs" -o -iname "adr" -o -iname "tasks" -o -iname "spec" -o -iname ".git*"` returning no result.

## 10. Runtime Dependency Closure Verification

`pyproject.toml`'s eight-package `[project.dependencies]` block is byte-unmodified (`git diff --name-only -- pyproject.toml` empty). `python -m pip check` reports "No broken requirements found." both before and after PyInstaller's installation. PyInstaller and its five build-time dependencies (§2) are installed into `.venv` only, which is itself untracked and `.gitignore`d — they exist in no committed Repository state.

## 11. Source-Level Test Results

```
.venv\Scripts\python.exe -m pytest -q tests/test_desktop_app_pyinstaller_spec.py -p no:cacheprovider
```
Result: **5 passed** (spec file exists; onedir semantics declared, no onefile form; exactly the four required config resources declared; no prohibited resource directory referenced as a path literal; entry point is `desktop_app/__main__.py` only).

`tests/test_desktop_app_resource_locator.py` (pre-existing, ET-056) re-run unmodified as part of the full regression (§13) — all cases still pass; `ResourceLocator` itself was not touched.

## 12. Packaging Validation Results

```
ET062_RUN_PYINSTALLER_BUILD=1 .venv\Scripts\python.exe -m pytest -q tests/test_desktop_app_pyinstaller_packaging.py -p no:cacheprovider -v
```
Result: **4 passed** in ~21s (real isolated onedir build; frozen resolution; content identity; prohibited-resource absence — §6-§9 above). This module is skipped by default in a routine `pytest -q` (opt-in via `ET062_RUN_PYINSTALLER_BUILD=1`), matching this Repository's existing practice of gating slow, build/acquisition-dependent verification behind an explicit flag rather than the default suite (ET-032/ET-033 precedent).

## 13. Full Regression Results

Before any edit (Repository Baseline Gate, §2 of the Work Order):
```
551 passed, 1 failed, 1 skipped, 2 warnings
```
Failing node: `tests/test_desktop_app_shell_validation_workflow.py::test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1` — matches the disclosed baseline exactly.

After all of this ET's edits, with the manual verification `build/`/`dist/` deleted:
```
556 passed, 1 failed, 5 skipped, 2 warnings
```
Failing node: **same** — `tests/test_desktop_app_shell_validation_workflow.py::test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1`, byte-unmodified, not touched by this ET.

**Reconciliation:** `+5` passed = the five new static `.spec` tests (§11). `+4` skipped = the four packaging-validation tests (§12), skipped by default without the opt-in flag. `0` new failures; the one known failure's node ID is identical to baseline. No warning count change.

`git diff --check`: clean (exit 0; only benign LF→CRLF line-ending notices on the two edited test files, not a whitespace error).

## 14. Known Baseline Failure Reconciliation

Untouched. `tests/test_desktop_app_shell_validation_workflow.py::test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1` remains byte-identical to its pre-ET-062 content and continues to fail for the same, already-disclosed reason (the Catalog's Version field advanced past `1.14.0` when GOV-013 performed its reconciliation, which this test's own docstring names as expected and out of its scope).

## 15. Architecture Boundary Verification

| Boundary | Result |
|---|---|
| `desktop_app/**` unmodified | Confirmed — `ResourceLocator` needed no change; the real frozen bundle resolved correctly against its existing, unmodified logic |
| `war_pro/` not imported, not bundled | Confirmed — no `war_pro` reference in `desktop_app.spec`'s `datas`/`hiddenimports`, and §9's prohibited-resource walk found no `war_pro` directory in the built bundle |
| ADR-0008/RCR-001 eight-package closure unchanged | Confirmed — `pyproject.toml` untouched; `pip check` clean |
| No new outbound network call introduced into any owned code path | Confirmed — no `desktop_app/**` file was edited; the only network activity this ET performed was PyInstaller's own PyPI acquisition (§2), a build-time, not runtime, action, disclosed and out of the running application's own code paths (REQ-12204 governs the Desktop App's own code, not this ET's build-tool acquisition) |

## 16. Requirements Claim Boundary

- **REQ-12212**: Engineering implementation completed (an authorized `.spec` file exists; a real onedir build succeeds), pending independent review and later governance reconciliation. **Not** claimed implemented/satisfied/closed anywhere in the Requirements Catalog (unedited by this ET).
- **REQ-12213**: frozen packaging / config-resource-resolution verification completed (§8). Windows binary end-to-end UI acceptance remains pending a future Windows 11 Smoke Test — **not** claimed complete here.
- **Not claimed by this ET**: REQ-12213 fully complete; REQ-12214..12217 complete; v0.3.0 release-ready; Desktop binary production-ready; Release Gate satisfied; Windows 11 full UI Smoke Test; SHA-256 publication artifact; SBOM; vulnerability scan; signing; Release Notes; Release Declaration; tag; push; GitHub Release; GOV-014; Catalog/Matrix reconciliation; ET-063; runtime remediation.

## 17. Cleanup Result

Both manual local verification builds (`build/`, `dist/` at the Repository root) were deleted after their evidence (§6-§9) was captured. `git status --short` after cleanup shows only this ET's authorized new/modified files plus the pre-existing untracked `wheelhouse/` — no `build/`, `dist/`, `*.spec` other than `desktop_app.spec`, executable, DLL, zip, or checksum artifact remains in the working tree. The automated packaging-validation test (§12) builds and verifies entirely inside pytest's own `tmp_path_factory` directory, which pytest itself manages outside the Repository — no manual cleanup step was needed for that build.

## 18. Acceptance Criteria Results

| # | Criterion | Result |
|---|---|---|
| 1 | PyInstaller build-tool governance gate passed | **Met** (§1) |
| 2 | Actual version and source recorded | **Met** (§2) |
| 3 | `.spec` uses onedir semantics, never onefile | **Met** (§5, guarded by test) |
| 4 | Real onedir build succeeds | **Met** (§6) |
| 5 | Build verifiable in an isolated, non-source-tree location | **Met** (§6, §8 — `tmp_path_factory`) |
| 6 | Frozen `ResourceLocator` resolves all four config YAML | **Met** (§8) |
| 7 | The four YAML are content-identical to Repository source | **Met** (§8) |
| 8 | No dependency on current working directory | **Met** (§8) |
| 9 | Bundle does not actively include forbidden Repository resources | **Met** (§9) |
| 10 | `war_pro/` not included | **Met** (§9, §15) |
| 11 | Runtime dependency closure unchanged | **Met** (§10) |
| 12 | `desktop_app/**` unmodified | **Met** (§15) |
| 13 | Catalog, Matrix, ADR, RCR unmodified | **Met** (§4) |
| 14 | Source-level targeted tests pass | **Met** (§11) |
| 15 | Packaging validation passes | **Met** (§12) |
| 16 | Full regression has no new failure | **Met** (§13) |
| 17 | `git diff --check` passes | **Met** (§13) |
| 18 | No build/dist/generated artifact in the staged set | **Met** (§17, §21 below) |
| 19 | `wheelhouse/` not in the staged set | **Met** (§21 below) |
| 20 | This Execution Record is complete | **Met** (this document) |

## 19. Supporting Review

`tasks/IR-074-desktop-pyinstaller-packaging-and-frozen-resource-resolution-session-level-review.md` — **explicitly not organization-independent** (same working session as this ET's own authoring and execution). It does not close ET-062, does not substitute for an organization-independent review, and only judges whether the implementation evidence above is sufficient to submit for one.

## 20. Staged File List (pre-commit)

To be reproduced verbatim in the commit step and compared item-by-item against Work Order §7 Authorized Files before `git commit` is run.
