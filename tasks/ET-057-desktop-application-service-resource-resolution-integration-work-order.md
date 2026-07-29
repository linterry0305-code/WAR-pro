# ET-057 - Desktop Application Service Resource Resolution Integration (Work Order)

| Field | Value |
|---|---|
| Status | **Executed** — see `tasks/ET-057-desktop-application-service-resource-resolution-integration-execution-record.md`. Authored as *"Proposed — not authorized for execution"*; authorization came afterwards and externally, from the ET-057 execution instruction of 2026-07-29, **not** from this document at authoring. Only this row was changed after authoring; no scope, control, or prohibition below was altered. |
| Date | 2026-07-29 |
| Governing process | `spec/governance/requirement-change-process.md`; EDS-001 (`EDS-ET-001`, `EDS-LC-001`, `EDS-TRACE-001`, `EDS-RUNTIME-001`, `EDS-IR-001`) |
| Architecture authority | `adr/ADR-0012-windows-desktop-mvp-architecture.md` **D7** (Accepted, unmodified) |
| Requirement authority | `tasks/RCR-007-windows-desktop-mvp-authorization.md` **REQ-12213** (Approved, unmodified); DOC-004 v1.11.0 clause (c) |
| Raised by | IR-051 Required Follow-up **F-1**, second route ("or the default is otherwise removed from the frozen path"); IR-054 Release Blocker **RB-1** |
| Baseline at authoring | Repository root `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`; branch `main`; HEAD `6e8267ad7a99e47bb39dad7636a4519825e57d40`; Parent `3e32032da96b7e6b7566b78e526841003dfda01d`; `git status --short` = `?? wheelhouse/` only; `v0.2.0^{}` = `origin/main` = `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`; ahead 7 / behind 0 |
| Identifier check | `ET-057` unclaimed — no `ET-057` file exists at HEAD; every existing occurrence is a prohibition or a forward-format rule. `ET-053` is a pre-existing, unfiled reservation for an unrelated "DOC-004 / GOV-001 Lifecycle-Status Reconciliation Decision" (ADR-0012 Non-goals) and is **not** touched by this Work Order. Next available Independent Review identifier: **IR-055** (highest existing is IR-054). |

## EDS-ET-001 field conformance

| # | `EDS-ET-001` required field | Section |
|---|---|---|
| 1 | Background | §1 |
| 2 | Objective | §2 |
| 3 | Architecture Boundary | §3.2 |
| 4 | Required Work | §3.3 |
| 5 | Deliverables | §6 |
| 6 | Definition of Done | §8 |
| 7 | Runtime Boundary | §9 |
| 8 | Backward Compatibility | §10 |
| 9 | Architecture Impact | §11 |
| 10 | Validation plan | §12.1 |
| 11 | Regression plan | §12.2 |

Additional sections required by the commissioning instruction: Scope (§3), Non-goals (§4), Inputs/Dependencies (§5), Acceptance Criteria (§7).

---

## 1. Background

ADR-0012 **D7** states, as an Accepted architecture decision, that Desktop MVP resource resolution "must not assume the process's current working directory or any `Path(__file__).resolve().parents[N]` computation that breaks once the code runs from a PyInstaller-frozen location; it must be resolvable both in a normal source checkout and under a frozen build."

Three Desktop components are committed:

| Component | Commit | State |
|---|---|---|
| `desktop_app/application/analysis_service.py` (ET-054) | `d6035e19563235824708ae9fbd8be533981273eb` | Implemented; **line 28 still computes `_REPO_ROOT = Path(__file__).resolve().parents[2]`** as the module-level default config root |
| `desktop_app/application/export_service.py` (ET-055) | `936a61db8e1efa43be42b0e78631070abcaea75a` | Implemented; takes a caller-supplied output directory; contains no `parents[N]` computation |
| `desktop_app/resource_locator.py` (ET-056) | `e524ece55fdec6102fda14524bfa0553d60d54cb` | Implemented; resolves `config/` in source **and** frozen (`sys._MEIPASS`, executable dir, `_internal/`) modes, fail-closed |

`analysis_service.py:28` is the **only remaining `parents[N]` resource computation in `desktop_app/`** outside the Locator's own sanctioned single point (`desktop_app/resource_locator.py:69`). It is therefore the one surviving instance of the exact pattern D7 forbids.

The Locator was built for this consumer: `ResourceLocator.config_dir()`'s own docstring states "This is the value to hand to `AnalysisService(config_dir=...)`." Yet no production code imports the Locator — the only importer in the Repository is its own test module. IR-051 recorded this as material architecture finding **A-1** and Required Follow-up **F-1**, naming two routes to close it: the Desktop Shell constructing `AnalysisService(config_dir=locator.config_dir())`, **or** the default being "otherwise removed from the frozen path." This Work Order takes the second route, because it is the smaller, independently reviewable change and does not require the Desktop Shell (Phase K item 3) to exist first.

DOC-004 v1.11.0 records REQ-12201..12222 as partially implemented, with clause (c) "production consumer integration — not completed" and clause (d) "frozen runtime end-to-end behaviour — not completed". IR-054 recorded this state as **RB-1** and **RB-2**: a v0.3.0 binary built today would still resolve `config/` through `parents[2]` and fail at runtime.

## 2. Objective

Remove the frozen-unsafe default resource resolution from `desktop_app/application/analysis_service.py` by resolving its default config directory through `ResourceLocator`, so that **no `Path(__file__).resolve().parents[N]` resource computation remains reachable anywhere in `desktop_app/` except the Locator's own single sanctioned point**, and so that `AnalysisService` resolves `config/` correctly in both a source checkout and a simulated PyInstaller-frozen runtime.

This brings the Application Service into conformance with an already-Accepted architecture decision (ADR-0012 D7) and an already-registered requirement (REQ-12213). It is a conformance task, not a new decision.

**This Work Order does not complete REQ-12213.** It discharges the source-and-frozen *resolution* obligation at the Application Service level. Clause (d) — frozen runtime end-to-end behaviour demonstrated on a real PyInstaller `--onedir` build — remains outstanding and remains release-blocking. No record produced by this work may state or imply that REQ-12213, REQ-12201..12222, or v0.3.0 is complete, satisfied, verified, closed, or release-ready.

## 3. Scope

### 3.1 In scope

1. `desktop_app/application/analysis_service.py` — replace the module-level `_REPO_ROOT` / `_DEFAULT_CONFIG_DIR` constants with **lazy** default resolution via `ResourceLocator`, performed inside `AnalysisService.__init__` and only when the caller passed no `config_dir`.
2. Tests proving the new resolution behaviour in source mode, in a simulated frozen mode, and on the fail-closed paths.

### 3.2 Architecture Boundary (`EDS-ET-001` field 3)

Application-layer wiring only, inside `desktop_app/`. No Contract, Schema, Runtime engine, API surface, CLI, dependency, packaging artifact, or product behaviour outside `AnalysisService`'s default-config-resolution path is created, changed, or authorized.

Out of bounds for this Work Order: `desktop_app/resource_locator.py`, `desktop_app/application/export_service.py`, `desktop_app/__init__.py`, `desktop_app/application/__init__.py`, `evidence/`, `decision/`, `committee/`, `reports/`, `war_pro/`, `scripts/`, `config/`, `schemas/`, `templates/`, `examples/`, `pyproject.toml`, `wheelhouse/`, every ADR and RCR, `spec/**`, and every already-committed ET / IR / GOV document.

### 3.3 Required Work (`EDS-ET-001` field 4)

| # | Change | Constraint |
|---|---|---|
| R1 | Delete `_REPO_ROOT = Path(__file__).resolve().parents[2]` and `_DEFAULT_CONFIG_DIR = _REPO_ROOT / "config"` (lines 28–29) | The `parents[2]` expression must not survive anywhere in the file, including in a comment or a fallback branch |
| R2 | In `AnalysisService.__init__`, when `config_dir is None`, obtain it from `ResourceLocator().config_dir()` | Resolution SHALL be **lazy** — performed inside `__init__`, never at module import time, so importing the module in a frozen runtime with no packaged resource root does not raise |
| R3 | Keep `decision_config_path`'s existing derivation: `config_dir / _DEFAULT_DECISION_CONFIG_NAME` when the caller passed none | `config_dir()` has already verified all four required config files exist, so no second existence check is added |
| R4 | Preserve explicit injection: an explicitly supplied `config_dir` (or `decision_config_path`) SHALL continue to win outright, with **no** Locator construction and **no** required-config validation performed | Test callers and a future Desktop Shell must retain full control |
| R5 | Let `ResourceError` propagate unchanged out of `__init__` | It SHALL NOT be caught, swallowed, converted to a fallback path, or re-wrapped in `AnalysisError` — `AnalysisError` carries an `AnalysisStage` marker and no stage has begun at construction time |
| R6 | Update the module docstring only where it is now inaccurate about resource resolution | The pre-existing stale clause "the Export Service, not yet built" (line 7) is **out of scope** — it is an ET-055-era staleness, not this task's concern, and must not be opportunistically fixed here |

### 3.4 Evidence that R2 is behaviour-preserving in a source checkout

`_SOURCE_BASE_PATH = Path(__file__).resolve().parents[1]` in `desktop_app/resource_locator.py` and `_REPO_ROOT = Path(__file__).resolve().parents[2]` in `desktop_app/application/analysis_service.py` both resolve to the Repository root. `config/` contains exactly the four required files (`decision_weights.yaml`, `evidence_lifetime.yaml`, `extraction_rules.yaml`, `source_trust.yaml`). In a source checkout the resolved config directory is therefore **identical** before and after this change, which is why the existing 11 `AnalysisService` tests and the 17 `ExportService` tests that construct `AnalysisService()` with no arguments are expected to pass unchanged.

## 4. Non-goals

Explicitly **not** delivered, authorized, prepared, or implied by this Work Order:

- Any GUI, `tkinter` import, Desktop Shell, `main.py`, `__main__.py`, entry point, console script, or application composition root.
- Any PyInstaller `.spec` file, build, `dist/`, `build/`, binary, zip, checksum, smoke test, or offline security scan.
- Installing PyInstaller or any other packaging-time or runtime dependency; any change to `pyproject.toml` or the ADR-0008 / RCR-001 eight-package closure.
- Any change to `ResourceLocator`, `ExportService`, or any V1 Runtime engine (`evidence/`, `decision/`, `committee/`, `reports/`).
- Any change to `AnalysisService`'s domain behaviour: the four-stage sequence, `AnalysisStage`, `AnalysisResult`, `AnalysisError`, `ProgressCallback`, `analyze`, `analyze_file`, the non-mutation guarantee, or the exception-chaining contract are all unchanged.
- Any Requirements Catalog, Traceability Matrix, ADR, RCR, EDS, or existing ET/IR/GOV document edit. DOC-004 clause (c) will require reconciliation **after** this work's IR; that reconciliation is a **separate GOV item** and is forbidden here (see §13).
- Any `war_pro/` import or capability, any network call, any Knowledge Repository integration.
- Any push, tag, GitHub Release, or `wheelhouse/` entry, read, hash, stage, or commit.
- **ET-058 and every later ET are not authorized, not scoped, and not prepared by this document.**

## 5. Inputs / Dependencies

| Input | Role | State |
|---|---|---|
| ADR-0012 D7 | Architecture authority for the change | Accepted, unmodified; requires exactly this conformance |
| RCR-007 REQ-12213 | Requirement authority | Approved, unmodified: "The Desktop App SHALL resolve packaged config resources (the four `config/*.yaml` files) correctly both in a source checkout and under a PyInstaller-frozen `--onedir` build" |
| DOC-004 v1.11.0 clause (c) | Recorded outstanding state | Committed at `3e32032…` |
| `desktop_app/resource_locator.py` | The component consumed | Committed at `e524ece…`, reviewed by IR-050 and IR-051; **read-only input, not modified** |
| IR-051 F-1 / A-1 | Origin of the change, and the authority for taking the non-Shell route | Committed at `f6f40c2…` |
| IR-054 RB-1 | Independent confirmation that this is the standing release blocker | Committed at `6e8267a…` |
| GOV-009 forward rule | Requires this Work Order to carry all eleven `EDS-ET-001` fields before execution | Satisfied — see the conformance map above |

**No new ADR, RCR, or GOV decision is required.** This work implements an existing Accepted decision against an existing Approved requirement. If execution reveals that the change cannot be made without altering a requirement's meaning, altering `ResourceLocator`, or introducing a dependency, execution SHALL stop and raise an RCR or ADR instead of proceeding.

**Prerequisite check:** no open governance item takes priority. ET-053 is an unfiled reservation for an unrelated DOC-004/GOV-001 lifecycle-status reconciliation and is recorded as independent maintenance scope, explicitly not a prerequisite. RCR-004 / RCR-005 / RCR-006 and ADR-0009 / ADR-0010 / ADR-0011 concern the Knowledge Repository, which ADR-0012 D1 places out of v0.3.0 scope. IR-054's observations O-1..O-10 are all non-blocking and none is a precondition for this work.

## 6. Deliverables

### 6.1 Authorized files

| File | Action |
|---|---|
| `desktop_app/application/analysis_service.py` | **Modify** — §3.3 R1–R6 only |
| `tests/test_desktop_app_analysis_service_resource_resolution.py` | **Create** — the new resolution tests of §7 |
| `tests/test_desktop_app_analysis_service.py` | **Modify only if** an existing assertion is invalidated by R1–R6; any such edit SHALL be itemised and justified in the Execution Record. No existing test may be deleted or weakened to make the change pass |
| `tasks/ET-057-desktop-application-service-resource-resolution-integration-work-order.md` | This file |
| `tasks/ET-057-desktop-application-service-resource-resolution-integration-execution-record.md` | **Create** at execution time |
| `tasks/IR-055-et-057-desktop-application-service-resource-resolution-review.md` | **Create** — Independent Review |

No other file may be created or modified.

### 6.2 Forbidden files (non-exhaustive, all enforced)

`desktop_app/resource_locator.py`; `desktop_app/application/export_service.py`; `desktop_app/__init__.py`; `desktop_app/application/__init__.py`; `evidence/**`; `decision/**`; `committee/**`; `reports/**`; `war_pro/**`; `scripts/**`; `config/**`; `schemas/**`; `templates/**`; `examples/**`; `pyproject.toml`; `requirements-et026.txt`; `wheelhouse/**`; `adr/**`; `spec/**` (including `spec/04-requirements-catalog.md` and `spec/governance/traceability-matrix.md`); every existing `tasks/**` document.

## 7. Acceptance Criteria

Every criterion is verifiable in the source and test environment alone — **none requires building a binary.**

| # | Criterion | Verification |
|---|---|---|
| A1 | `Path(__file__).resolve().parents[` appears nowhere in `desktop_app/application/analysis_service.py` | Source scan asserted by a test, in the style already used by `tests/test_desktop_app_resource_locator.py` |
| A2 | `desktop_app/resource_locator.py:69` remains the only `parents[N]` resource computation in `desktop_app/` | Repository-wide grep over `desktop_app/` |
| A3 | Source mode: `AnalysisService()` resolves the same config directory as before the change (Repository-root `config/`) | Assert equality against the known source-checkout path |
| A4 | Frozen mode: with `sys.frozen` set and `sys._MEIPASS` pointing at a temporary directory containing `config/` with all four required files, `AnalysisService()` constructs successfully and resolves **that** directory | Monkeypatched frozen simulation, mirroring the technique already proven in `tests/test_desktop_app_resource_locator.py` |
| A5 | Frozen mode never falls back to the source tree: the path resolved under A4 is **not** the Repository root, and its string form does not contain the Repository root | Negative assertion in the same test |
| A6 | Frozen mode with no qualifying resource root raises `ResourceError` from construction — no fallback, no silent success | Fail-closed test |
| A7 | Missing or incomplete required config raises `ResourceError` at construction, naming the missing file(s) | Fail-closed test |
| A8 | Explicit `config_dir=` still wins: no Locator is constructed and no required-config validation runs | Injection test, including a directory that would fail `config_dir()`'s completeness check |
| A9 | Importing `desktop_app.application.analysis_service` performs no resource resolution and raises nothing, even with `sys.frozen` set and no resource root present | Import-time laziness test |
| A10 | `ResourceError` propagates uncaught and un-rewrapped — it is never converted to `AnalysisError` or to a fallback path | Exception-type assertion |
| A11 | Domain behaviour unchanged: a real `AnalysisService().analyze_file(...)` run over `examples/2330_v2_input.json` produces the same four artifacts as before | End-to-end test using the untouched V1 engines |
| A12 | No new import beyond `desktop_app.resource_locator`; no `war_pro`, `tkinter`, `PyInstaller`, `requests`, `urllib`, `socket`, `http.client`, `subprocess`, `webbrowser`, or `os.startfile` | Forbidden-token scan plus isolated-import assertion, matching the established Desktop test pattern |
| A13 | No governance document is edited, and no record states REQ-12213, REQ-12201..12222, or v0.3.0 is complete, satisfied, verified, closed, or release-ready | `git diff --name-status` confined to §6.1; wording review of the Execution Record and IR-055 |

## 8. Definition of Done

1. R1–R6 are implemented exactly, with no additional refactor, rename, or "while I was here" change.
2. A1–A13 all hold.
3. The full suite passes at the pre-existing 319 plus the new tests, with the same single environment skip and the same two pre-existing warnings.
4. `python -m pip check` reports `No broken requirements found.`; `git diff --check` exits 0.
5. `git diff --name-status` shows changes confined to §6.1's paths — no product file other than `analysis_service.py`, no `pyproject.toml`, no ADR, no schema, no `spec/**`, no `wheelhouse/`.
6. The Execution Record states plainly that clause (d) — frozen runtime end-to-end on a real `--onedir` build — is **not** discharged, that REQ-12213 remains **partially implemented**, and that v0.3.0 remains not release-ready.
7. Any deviation from §3.3 or §6.1 is disclosed in the Execution Record at the point it occurs, never absorbed silently.
8. IR-055 is produced by a reviewer separate from the executing role and records whether A1–A13 are discharged.
9. One commit. No push, no tag, no GitHub Release.

## 9. Runtime Boundary (`EDS-RUNTIME-001`)

| Capability | Status |
|---|---|
| AI / LLM | Not added |
| Decision / Recommendation / Scoring | Not added — no score, posture, confidence, weight, or stance is computed, altered, or re-derived; the four V1 engines are called exactly as today |
| Repository / Search | Not added |
| Scheduler / Background Job | Not added |
| Database / Cache | Not added |
| Network Call / Crawler / External API | Not added |
| GUI / Presentation | Not added |
| Packaging / Build tooling | Not added |

Verification method: forbidden-token scan of `desktop_app/application/analysis_service.py`; an isolated-import assertion that no module under `war_pro`, `tkinter`, `PyInstaller`, or any network root newly enters `sys.modules`; and `git diff --name-status` confined to §6.1.

The only new intra-package dependency is `desktop_app.application.analysis_service` → `desktop_app.resource_locator`, both already inside `desktop_app/`.

## 10. Backward Compatibility

| Aspect | Status |
|---|---|
| Public Python surface | Unchanged — no name added, removed, or renamed; `desktop_app/application/__init__.py` is untouched; `AnalysisService.__init__`'s signature is unchanged |
| Explicit-injection callers | Unchanged — an explicitly supplied `config_dir` behaves exactly as today (R4) |
| Source-checkout default resolution | Unchanged — resolves to the same Repository-root `config/` (§3.4) |
| Domain behaviour | Unchanged — stage sequence, `AnalysisResult`, `AnalysisError`, chaining, and non-mutation are untouched |
| CLI scripts (`scripts/*.py`) | Unaffected — they do not import `desktop_app`; their own `parents[1]` derivation is outside this Work Order's scope and is **not** to be changed |
| Contract / Schema / API / wire format | Unchanged |
| Dependency closure | Unchanged — `pyproject.toml` and the ADR-0008 / RCR-001 eight-package closure are untouched; `ResourceLocator` imports only `__future__`, `sys`, `enum`, `pathlib` |

**One disclosed behavioural difference, deliberate and fail-closed.** With no explicit `config_dir`, construction now validates that all four required config files exist and raises `ResourceError` when they do not. Previously a missing config surfaced later as a `ValueError`/`OSError` from `EvidencePipeline` or `DecisionEngine`, at up to four separate points in a run. Failing once, at construction, with the missing filenames named, is stronger and is consistent with ADR-0012 D9's fail-closed presentation rule — but it **is** a change on the error path, it introduces `ResourceError` as an exception type escaping `AnalysisService.__init__`, and it must be recorded as such rather than presented as behaviour-neutral.

## 11. Architecture Impact

No architecture decision is made, amended, or superseded. ADR-0012 remains Accepted and unmodified; RCR-007 remains Approved and unmodified. This work **implements** ADR-0012 D7 where it is currently violated; recording conformance to an existing Accepted decision is not itself a decision.

The Application Service gains a dependency on the Resource Locator, in the direction infrastructure ← application, within a single package. This is the dependency the Locator was built to receive: its `config_dir()` docstring names `AnalysisService(config_dir=...)` as the intended consumer. It creates no second analysis path, no second resource-resolution point, and no second error taxonomy — `ResourceError` already mirrors `ExportError`'s shape by design.

**Design alternative considered and deferred, not rejected.** A stricter composition-root design would leave `AnalysisService` with no default at all and require the Desktop Shell to inject `locator.config_dir()`. That is IR-051 F-1's first route. It is deferred because the Shell does not exist, is Phase K item 3, and would enlarge this task into GUI scope; and because leaving `parents[2]` in place until the Shell lands leaves an ADR-0012 D7 violation reachable in the interim. R4 preserves full injection, so adopting the stricter design later remains a non-breaking change.

**Residual risk, stated:** simulated-frozen verification proves the resolution *logic*, not that a real PyInstaller `--onedir` build packages `config/` where the Locator looks. That proof belongs to the packaging task and is exactly what clause (d) and RB-2 still record as outstanding. This Work Order must not be read as closing it.

## 12. Validation and Regression Plan

### 12.1 Validation plan (`EDS-ET-001` field 10)

| Check | Method |
|---|---|
| A1 / A2 — no surviving `parents[N]` | Source-text assertion in the new test module, plus a manual grep over `desktop_app/` |
| A3 — source-mode equivalence | Assert `AnalysisService()`'s resolved config directory equals the Repository-root `config/` |
| A4 / A5 — frozen resolution and no source fallback | `monkeypatch.setattr(sys, "frozen", True, raising=False)` and `sys._MEIPASS` pointed at a `tmp_path` containing `config/` with all four files; assert the resolved path is that directory and is not the Repository root |
| A6 / A7 — fail-closed | Frozen with no qualifying root; and a resource root whose `config/` is missing one required file — both must raise `ResourceError` |
| A8 — injection precedence | Construct with an explicit `config_dir` that would fail `config_dir()`'s completeness check and assert construction still succeeds |
| A9 — import laziness | Set `sys.frozen` with no resource root, then `importlib.reload` the module and assert no exception |
| A10 — error taxonomy | `pytest.raises(ResourceError)`, plus an assertion that the raised object is not an `AnalysisError` |
| A11 — domain behaviour | Real end-to-end `analyze_file` over `examples/2330_v2_input.json`, comparing the four artifacts against the pre-change result |
| A12 — runtime boundary | Forbidden-token scan and isolated-import assertion |
| A13 — no governance drift | `git diff --name-status` limited to §6.1; `git diff --stat` empty for `spec/`, `adr/`, `pyproject.toml`, and all pre-existing `tasks/` files; wording review for prohibited completion language |
| Whitespace | `git diff --check` clean |
| Dependency integrity | `python -m pip check` |

### 12.2 Regression plan (`EDS-ET-001` field 11)

| Item | Value |
|---|---|
| Pre-ET-057 baseline | **319 passed, 1 skipped**, 2 pre-existing `jsonschema.RefResolver` deprecation warnings (independently re-executed and reproduced by IR-054) |
| Expected post-ET-057 | 319 + N new passes, **1 skipped** (the same symlink-environment skip), **2 warnings** (the same two) |
| Pre-existing 319 | SHALL all still pass. Any movement — a failure, an error, a collection error, a new skip, or a new warning — is a **stop-and-investigate** condition, not a number to re-baseline |
| ET-054's 11 and ET-055's 17 | SHALL be re-run and reported explicitly, since both construct `AnalysisService()` with no arguments and therefore exercise the changed default path |
| ET-056's 42 (+1 skip) | SHALL be re-run unchanged; `resource_locator.py` is not modified |
| `python -m pip check` | `No broken requirements found.` |

## 13. Governance records and follow-on work

| Record | When | Note |
|---|---|---|
| ET-057 Work Order (this file) | Authored now, **Proposed** | Requires explicit authorization before any execution begins |
| ET-057 Execution Record | At execution | Must disclose every deviation and state that clause (d) is not discharged |
| IR-055 | After execution | By a reviewer separate from the executing role |
| **GOV-010 (or next available GOV) — Catalog/Matrix reconciliation** | **After IR-055 approves** | DOC-004 clause (c) and the Traceability Matrix `REQ-12201..12222` row will then be stale. Reconciling them is **forbidden inside ET-057** (§4, §6.2) and requires its own authorized governance item, per the GOV-009 precedent and `EDS-TRACE-001` |
| IR-054 observations O-1, O-2, O-5, O-6 | Unscheduled | Documentation-hygiene items; non-blocking; may be folded into the GOV item above or taken separately. They are **not** ET-057 scope |

## 14. Commit boundary

One commit containing exactly the §6.1 paths. Suggested subject: `feat(desktop): resolve application service config via resource locator`.

**No push. No tag. No GitHub Release. No `wheelhouse/` entry, read, hash, stage, or commit. No amend, squash, or rebase of any existing commit.**

## 15. Explicit prohibitions

No GUI, `tkinter`, Desktop Shell, `main.py`, `__main__.py`, entry point, or console script. No PyInstaller install, `.spec`, build, `dist/`, `build/`, or binary. No checksum, smoke test, security scan, Release Note, or disclosure document. No dependency, `pyproject.toml`, or eight-package-closure change. No modification of `ResourceLocator`, `ExportService`, any V1 engine, any `scripts/*.py`, any ADR, RCR, EDS document, the Requirements Catalog, the Traceability Matrix, or any already-committed ET/IR/GOV document. No test deleted or weakened to make the change pass. No record claiming REQ-12213 or v0.3.0 is complete. **No ET-058 Work Order and no preparation of one.**

## Traceability

ET-057 (this Work Order, Proposed); ADR-0012 D7/D9 (Accepted, unmodified); RCR-007 (Approved, unmodified) REQ-12213, with REQ-12202/12203/12204/12219/12220 preserved as boundary constraints; DOC-004 v1.11.0 clause (c); `spec/governance/traceability-matrix.md` `REQ-12201..12222` row; GOV-008 (Complete, IR-048); GOV-009 (Closed, IR-054) and its eleven-field forward rule; ET-054 (evidence boundary — no Work Order, Execution Record, or Independent Review exists; only its §5 facts may be relied upon); ET-055 and its governance addendum; ET-056, IR-050, IR-051 (F-1, A-1) and its governance addendum; IR-052; IR-053; IR-054 (O-1..O-10, RB-1..RB-4); EDS-ET-001, EDS-LC-001, EDS-TRACE-001, EDS-RUNTIME-001, EDS-IR-001; IR-055 (planned independent review).
