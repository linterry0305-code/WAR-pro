# ET-057 - Desktop Application Service Resource Resolution Integration (Execution Record)

| Field | Value |
|---|---|
| Status | Complete |
| Date | 2026-07-29 |
| Work order | `tasks/ET-057-desktop-application-service-resource-resolution-integration-work-order.md` |
| Independent review | `tasks/IR-055-et-057-desktop-application-service-resource-resolution-review.md` |
| Discharges | IR-051 Required Follow-up **F-1** (second route); IR-054 Release Blocker **RB-1** |
| Does **not** discharge | DOC-004 v1.11.0 clause (d) / IR-054 **RB-2** — frozen runtime end-to-end on a real PyInstaller `--onedir` build |

## 1. Baseline verification (before any modification)

| Check | Observed | Expected |
|---|---|---|
| Repository root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` | matched |
| Branch | `main` | matched |
| HEAD | `6e8267ad7a99e47bb39dad7636a4519825e57d40` | matched |
| Parent | `3e32032da96b7e6b7566b78e526841003dfda01d` | matched |
| Subject | `docs(ir-054): record independent gov-009 closure` | matched |
| `git status --short` | `?? tasks/ET-057-...-work-order.md`, `?? wheelhouse/` | matched |
| `v0.2.0^{}` / `origin/main` | both `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` | matched |
| ahead / behind | ahead 7, behind 0 | matched |

No deviation; no stop-and-report condition triggered.

## 2. Authorization

The Work Order was authored on 2026-07-29 with Status **"Proposed — not authorized for execution"** and was, by its own terms, not self-authorizing.

**Execution authority for this record is the ET-057 execution instruction issued on 2026-07-29**, which reviewed the Work Order against ten required controls and, on their all being present, declared its execution status `Authorized for execution`. That instruction is the authorization source; the Work Order did not acquire authority retroactively.

The Work Order's Status row was subsequently updated to `Executed`, following the `ET-055` / `ET-056` convention of recording execution in the Work Order's own Status field. The updated row states plainly that the document was authored as Proposed and that authorization arrived later and externally. **No other line of the Work Order was altered** — no scope, deliverable, prohibition, acceptance criterion, or field was added, removed, widened, or reworded. This is recorded here rather than left to inference.

### Work Order control review (Phase B)

| # | Required control | Result |
|---|---|---|
| 1 | Identifier is `ET-057` | Pass — H1 and metadata; no other `ET-057` document exists |
| 2 | Status was `Proposed — not authorized for execution` at authoring | Pass |
| 3 | All eleven `EDS-ET-001` fields | Pass — the Work Order's own conformance map: Background §1, Objective §2, Architecture Boundary §3.2, Required Work §3.3, Deliverables §6, Definition of Done §8, Runtime Boundary §9, Backward Compatibility §10, Architecture Impact §11, Validation plan §12.1, Regression plan §12.2 |
| 4 | Authorized scope limited to the Analysis Service, its integration tests, and the three governance records | Pass — §6.1 |
| 5 | Excludes GUI, `tkinter`, Desktop Shell, `main.py`, `__main__.py`, entry point, PyInstaller `.spec`, build/dist, executable, packaging dependency, `pyproject.toml`, ExportService behaviour, ResourceLocator behaviour, Requirements Catalog, Traceability Matrix, ADR, ET-058, push/tag/Release | Pass — §4 and §6.2 |
| 6 | Explicit `config_dir` injection keeps highest precedence | Pass — R4 |
| 7 | Default config path resolved through `ResourceLocator` | Pass — R2 |
| 8 | No frozen-runtime resolution at module import time | Pass — R2 ("lazy … never at module import time") |
| 9 | Locator failure is fail-closed, with no fallback to `parents[N]`, CWD, or a fuzzy search | Pass — R5 and §4 |
| 10 | Does not claim ET-057 alone completes REQ-12213's frozen end-to-end requirement | Pass — §2 states the opposite in terms |

**Path-naming note.** The execution instruction referred to `desktop_app/analysis_service.py` and `desktop_app/export_service.py`. The Repository's actual paths are `desktop_app/application/analysis_service.py` and `desktop_app/application/export_service.py`; each name is unique in the tree, so the referent was unambiguous. The actual paths were used. No second module was created to match the instruction's spelling.

## 3. Pre-change behaviour (verified read-only, before editing)

| Observation | Evidence |
|---|---|
| `AnalysisService` derived its default config directory from the source tree | `analysis_service.py:28-29` — `_REPO_ROOT = Path(__file__).resolve().parents[2]`; `_DEFAULT_CONFIG_DIR = _REPO_ROOT / "config"`, both evaluated at module import |
| `ResourceLocator` already resolves source, editable, and frozen layouts | `resource_locator.py` — `_SOURCE_BASE_PATH` for source/editable; `_frozen_base_candidates()` covering `sys._MEIPASS`, the executable directory, and `_internal/`, each gated on containing `config/` |
| `config_dir()` validates the required config set | `resource_locator.py:164-183` — raises `ResourceError` naming every missing file among the four `REQUIRED_CONFIG_FILENAMES` |
| Explicit `config_dir` injection already worked | `analysis_service.py` `__init__` signature, exercised by `tests/test_desktop_app_resource_locator.py:463` |
| No production caller used the Locator | `git grep "resource_locator\|ResourceLocator" -- "*.py"` — only the module itself and its own test |
| No GUI, Shell, entry point, or binary | no `tkinter` import in `desktop_app/`; no `__main__.py`; no `[project.scripts]` or `[build-system]` in `pyproject.toml`; no `*.spec`, `build/`, or `dist/` |

### Pre-change test baseline

| Suite | Result |
|---|---|
| `tests/test_desktop_app_analysis_service.py` | 11 passed |
| `tests/test_desktop_app_export_service.py` | 17 passed |
| `tests/test_desktop_app_resource_locator.py` | 42 passed, 1 skipped |
| Full suite | **319 passed, 1 skipped, 2 warnings** |

## 4. Implementation

One product file changed: `desktop_app/application/analysis_service.py` — **12 insertions, 3 deletions**.

| Work Order item | What was done |
|---|---|
| **R1** — remove the source-tree assumption | Deleted `_REPO_ROOT` and `_DEFAULT_CONFIG_DIR`. The `parents[2]` expression is gone from the file entirely — not relocated to another constant, helper, fallback branch, or comment |
| **R2** — integrate the Locator, lazily | `__init__` now reads: `if config_dir is None: config_dir = ResourceLocator().config_dir()`. `ResourceLocator` is imported at module level (a name binding only); **construction and resolution happen per instance, inside `__init__`** |
| **R3** — keep the decision-config derivation | Unchanged: `config_dir / _DEFAULT_DECISION_CONFIG_NAME` when the caller passes none. `config_dir()` has already verified that file exists, so no second existence check was added |
| **R4** — preserve explicit injection | The `if config_dir is None:` guard short-circuits: with an explicit `config_dir`, no `ResourceLocator` is constructed and no frozen-runtime attribute is read |
| **R5** — fail closed | `ResourceError` propagates out of `__init__` untouched. It is not caught, swallowed, converted to a fallback path, or re-wrapped in `AnalysisError` — `AnalysisError` carries an `AnalysisStage` marker and no stage has begun at construction time. **No new exception type or hierarchy was introduced**; `ResourceError` is `ResourceLocator`'s existing type |
| **R6** — docstring accuracy | Six lines added to the `AnalysisService` class docstring recording Locator-based resolution, per-instance timing, and fail-closed semantics. The pre-existing stale module-docstring clause "the Export Service, not yet built" was **left untouched**, as §3.3 R6 requires — it is ET-055-era staleness, outside this Work Order |

No other production file was opened for writing. `ResourceLocator`, `ExportService`, both `__init__.py` files, every V1 engine, every `scripts/*.py`, and `pyproject.toml` are byte-identical.

### Import placement — decision and justification

`from desktop_app.resource_locator import ResourceLocator` is a module-level import, matching `export_service.py`'s existing absolute-import idiom for cross-module `desktop_app` references. This is a name binding, not resolution: `resource_locator`'s module level reads no `sys.frozen`, no `sys._MEIPASS`, and performs no config validation. Test §5 E6 proves this behaviourally rather than by argument.

## 5. Tests

Added `tests/test_desktop_app_analysis_service_resource_resolution.py` — 9 test functions, **16 collected cases** (7 from one parametrised static-boundary test). No existing test file was modified; none was deleted, weakened, or re-baselined.

| Work Order / instruction item | Test | Method |
|---|---|---|
| Guard for every marker assertion | `test_source_config_carries_no_marker` | Asserts the source-tree `decision_weights.yaml` carries no marker key, so a source fallback can never counterfeit a match |
| **E1** — default resolution uses the Locator | `test_default_config_dir_is_supplied_by_the_resource_locator` | A spy subclass records construction; the resolved root's marker is then read back off `_decision_engine.config` **and** `_evidence_pipeline.source_scores`, proving the value reached the engines rather than merely that a call occurred |
| **E2** — explicit injection has priority | `test_explicit_config_dir_never_constructs_a_resource_locator` | `ResourceLocator` is replaced with a class that raises on construction; construction with an explicit `config_dir` still succeeds and loads the caller's directory |
| **E2 / D5** — injection under frozen simulation | `test_explicit_config_dir_still_wins_in_a_simulated_frozen_runtime` | `sys.frozen` set with no valid resource root; explicit injection still wins, proving no frozen attribute is consulted on that path |
| **E3** — source layout default | `test_source_layout_default_resolves_the_repository_config_regardless_of_cwd` | `monkeypatch.chdir(tmp_path)` first, then asserts the loaded decision config equals the Repository's own file — correct default, and provably CWD-independent |
| **E4** — frozen layout integration | `test_frozen_runtime_default_resolves_the_packaged_resource_root` | `sys.frozen` + `sys._MEIPASS` pointed at a temporary root carrying a marked config set; both engines load the marked values. No binary is built, and the Locator's candidate ordering and validation rules are **not** restated — only the seam is tested |
| **E5** — fail-closed propagation | `test_frozen_runtime_without_a_resource_root_fails_closed` | Frozen with no qualifying root: `ResourceError` is raised, is not an `AnalysisError`, and its message contains no Repository-root path — proving no silent fallback |
| **E5** — incomplete config set | `test_incomplete_required_config_fails_closed_and_names_the_missing_file` | One required file removed; `ResourceError` names it |
| **E6** — no import-time resolution | `test_importing_the_module_performs_no_resource_resolution` | Under frozen simulation with no resource root, `desktop_app` is purged from `sys.modules` and the module re-imported. Were resolution at module level, the import itself would raise `ResourceError`. Also asserts `_REPO_ROOT` and `_DEFAULT_CONFIG_DIR` no longer exist on the module |
| Static boundary | `test_analysis_service_source_holds_no_path_derivation_of_its_own` (7 cases) | Source-text assertion for `parents[`, `_REPO_ROOT`, `_DEFAULT_CONFIG_DIR`, `getcwd`, `Path.cwd`, `_MEIPASS`, `sys.frozen` |

**Disclosure — string-based assertions.** Exactly one test is string-based: the 7-case static-boundary parametrisation above. It is a *supplement* to, not a substitute for, the behavioural tests: E1/E3/E4 prove the resolved directory actually fed the engines, and E6 proves import inertness by attempting a real import under a failing frozen simulation. The string test exists to catch a future re-introduction of the forbidden pattern in a form the behavioural tests could not see (for example, a `parents[N]` computation left in a dead branch).

**E7 — existing behaviour regression.** All 11 pre-existing `AnalysisService` tests pass unchanged, as do the 17 `ExportService` and 42 (+1 skip) `ResourceLocator` tests. The first two suites construct `AnalysisService()` with no arguments and therefore exercise the changed default path directly.

## 6. Static boundary checks (Phase F)

| Command | Result |
|---|---|
| `git grep -n "parents\[2\]" -- desktop_app` | **No match** |
| `git grep -n "_REPO_ROOT" -- desktop_app` | **No match** |
| `git grep -n "_DEFAULT_CONFIG_DIR" -- desktop_app` | **No match** |
| `git grep -n "getcwd\|Path.cwd\|os.getcwd" -- desktop_app/application/analysis_service.py` | **No match** |
| `git grep -n "_MEIPASS\|sys.frozen" -- desktop_app/application/analysis_service.py` | **No match** |
| `git grep -n "parents\[" -- desktop_app` | Only `resource_locator.py:69` (`_SOURCE_BASE_PATH`, the sanctioned single point) and `resource_locator.py:5` (a docstring reference to the pattern it exists to remove) |

Frozen detection now exists in exactly one place in the Repository.

## 7. Validation results (Phase G)

| Suite | Test functions | Collected cases | Passed | Skipped | Baseline delta |
|---|---|---|---|---|---|
| `test_desktop_app_analysis_service.py` | 9 | 11 | 11 | 0 | ±0 |
| `test_desktop_app_analysis_service_resource_resolution.py` | 9 | 16 | 16 | 0 | **+16 (new)** |
| `test_desktop_app_export_service.py` | — | 17 | 17 | 0 | ±0 |
| `test_desktop_app_resource_locator.py` | 35 | 43 | 42 | 1 | ±0 |
| **Full suite** | — | **336** | **335** | **1** | **319 → 335 (+16)** |

| Check | Result |
|---|---|
| Warnings | 2 — the same pre-existing `jsonschema.RefResolver` deprecations from `tests/test_knowledge_repository_runtime.py:7`. No new warning |
| Skip reason | `symlink creation not permitted in this environment` (`tests/test_desktop_app_resource_locator.py:212`). Environment permission limitation, unchanged, pre-existing, and **counted as skipped, never as passed** |
| Pre-existing 319 | All still pass. No failure, error, collection error, new skip, or new warning |
| `python -m pip check` | `No broken requirements found.` |
| `git diff --check` | Pass, exit 0 |
| Interpreter | The Repository's `.venv` (the system Python has no `pytest` installed). An environment fact; no environment or configuration was changed |

## 8. Acceptance criteria

| # | Criterion | Result |
|---|---|---|
| A1 | No `parents[` in `analysis_service.py` | Pass |
| A2 | `resource_locator.py:69` is the only `parents[N]` resource computation in `desktop_app/` | Pass |
| A3 | Source mode resolves the same directory as before | Pass — E3 |
| A4 | Frozen mode resolves the `_MEIPASS` root | Pass — E4 |
| A5 | Frozen mode never falls back to the source tree | Pass — E4 markers plus E5's message assertion |
| A6 | Frozen with no qualifying root raises `ResourceError` | Pass — E5 |
| A7 | Incomplete required config raises `ResourceError` naming the file | Pass — E5 |
| A8 | Explicit `config_dir` wins, with no Locator constructed | Pass — E2 |
| A9 | Import performs no resolution and raises nothing | Pass — E6 |
| A10 | `ResourceError` propagates un-rewrapped | Pass — E5 asserts it is not an `AnalysisError` |
| A11 | Domain behaviour unchanged | Pass — all 11 existing tests, including the full end-to-end run over `examples/2330_v2_input.json`, pass unchanged |
| A12 | No new import beyond `desktop_app.resource_locator` | Pass — the diff adds exactly one import; the pre-existing forbidden-token and isolated-import tests still pass |
| A13 | No governance document edited; no over-claim | Pass — see §9 and §10 |

## 9. Runtime boundary check (`EDS-RUNTIME-001`)

| Capability | Status |
|---|---|
| AI / LLM | Not added |
| Decision / Recommendation / Scoring | Not added — no score, posture, confidence, weight, or stance is computed, altered, or re-derived; the four V1 engines are called exactly as before |
| Repository / Search | Not added |
| Scheduler / Background Job | Not added |
| Database / Cache | Not added |
| Network Call / Crawler / External API | Not added |
| GUI / Presentation | Not added — no `tkinter`, no Shell, no `main.py`, no `__main__.py`, no entry point |
| Packaging / Build tooling | Not added — no `.spec`, no build, no `dist/`, no packaging dependency, no `pyproject.toml` change |

The only new dependency edge is `desktop_app.application.analysis_service` → `desktop_app.resource_locator`, both inside `desktop_app/`.

## 10. Requirements impact

| Item | State after ET-057 |
|---|---|
| Consumer integration (DOC-004 clause (c)) | **Implemented** — the Analysis Service now obtains its default config directory from the Resource Locator; no runtime path in `desktop_app/` derives resources from the source tree |
| Component integration verification | **Verified** — 16 new integration cases plus the unchanged 11 / 17 / 42 component suites, all re-executed |
| Frozen binary end-to-end (DOC-004 clause (d), RB-2) | **Still pending** — resolution is proven by controlled simulation of `sys.frozen` / `sys._MEIPASS`. No PyInstaller `.spec`, build, or binary exists, so it remains unproven that a real `--onedir` build packages `config/` where the Locator looks |
| REQ-12213 overall | **Not yet fully satisfied.** It must not be recorded as satisfied, verified, closed, or complete |
| REQ-12201, 12205, 12208, 12210 (confirmation surface), 12212, 12214..12217, 12221, 12222 | Unchanged — still not implemented |
| v0.3.0 release readiness | **Not ready.** RB-2, RB-3, and RB-4 stand |

**No governance document was edited.** The Requirements Catalog and Traceability Matrix now understate the state and will need reconciliation — that is a **separate authorized GOV item**, forbidden inside ET-057 by §4 and §6.2, per the GOV-009 precedent and `EDS-TRACE-001`.

## 11. Deviations

**None.** Every change falls inside Work Order §6.1. The one post-authoring edit to the Work Order — its Status row — is disclosed in §2 above, together with what it does and does not assert.

`tests/test_desktop_app_analysis_service.py` was **not** modified: §6.1 permitted modification only if an existing assertion were invalidated, and none was.

## 12. Files changed

| File | Action |
|---|---|
| `desktop_app/application/analysis_service.py` | Modified — 12 insertions, 3 deletions |
| `tests/test_desktop_app_analysis_service_resource_resolution.py` | Created — 9 test functions, 16 cases |
| `tasks/ET-057-...-work-order.md` | Created (previously untracked), with the Status row updated per §2 |
| `tasks/ET-057-...-execution-record.md` | Created — this file |
| `tasks/IR-055-et-057-desktop-application-service-resource-resolution-review.md` | Created |

`wheelhouse/` was not entered, read, hashed, staged, or committed.

## 13. Commit status

Committed as a single commit; see the Commit-object Verification in IR-055 §12, which is derived from `git` output against the commit object rather than from this record. **No push, no tag, no GitHub Release. No amend, squash, or rebase of any existing commit. ET-058 not authorized, not scoped, and not started.**

## Traceability

ET-057 (this record); ADR-0012 D7/D9 (Accepted, unmodified); RCR-007 (Approved, unmodified) REQ-12213, with REQ-12202/12203/12204/12219/12220 preserved as boundary constraints; DOC-004 v1.11.0 clauses (c) and (d); `spec/governance/traceability-matrix.md` `REQ-12201..12222` row (unmodified, now understating the state); GOV-008 (Complete, IR-048); GOV-009 (Closed, IR-054) and its eleven-field forward rule; ET-054 (evidence boundary); ET-055 and its governance addendum; ET-056, IR-050, IR-051 (F-1, A-1) and its governance addendum; IR-052; IR-053; IR-054 (O-1..O-10, RB-1..RB-4); IR-055 (Independent Review); EDS-ET-001, EDS-LC-001, EDS-TRACE-001, EDS-RUNTIME-001, EDS-IR-001.
