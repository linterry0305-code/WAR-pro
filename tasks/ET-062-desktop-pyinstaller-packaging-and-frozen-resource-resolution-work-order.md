# ET-062 - Desktop PyInstaller Packaging and Frozen Resource Resolution Verification (Work Order)

## 1. Identifier and status

| Field | Value |
|---|---|
| Status | **Authorized** — authorized for execution by this session's own instruction (Engineering Implementation), identical in structure to the ET-054..ET-061 / GOV-008..GOV-013 authorization pattern (see IR-073 §Governance Findings 1) |
| Date | 2026-08-01 |
| Identifier | **ET-062** — `git ls-files "tasks/ET-062*"` returned no hit before this file was created; unclaimed. Highest prior ET is ET-061-R1; highest prior GOV/IR is GOV-013 / IR-073. |
| Work type | Engineering Implementation. Roles discharged: Software Architect; Technical Lead; Build and Packaging Engineer; Test Engineer; Governance-Constrained Work Order Executor |
| Origin of scope | This session's own execution instruction, naming REQ-12212/REQ-12213 (RCR-007) and ADR-0012 D4/D7/D12 as the requirement and architecture basis |

## 2. Repository Baseline (re-verified before any edit)

| Check | Result |
|---|---|
| Repository root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` |
| Branch | `main` |
| HEAD (full SHA) | `fe2c7cf5545ffe01ce21633ad4a85e2a0aa00155` |
| HEAD subject | `docs(ir-073): independently review GOV-013 reconciliation` |
| HEAD parent | `6121f96bfd04f40a757cebc4769ffb5e6c5bbeed` (GOV-013) |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` (v0.2.0 release commit) |
| Ahead / behind `origin/main` | ahead 24, behind 0 |
| `git status --short` (before this ET's own edits) | Exactly one entry: `?? wheelhouse/` — pre-existing, untracked |
| Staged files | None |
| Tracked modifications | None |
| Untracked files (other than `wheelhouse/`) | None |
| Git operation in progress (merge/rebase/cherry-pick/bisect/revert) | None |
| Next legal ET Document ID | **ET-062**, confirmed by `git ls-files`/directory listing of `tasks/ET-0*` — highest prior is ET-061-R1 |

**Verdict: matches the expected baseline exactly (branch `main`, HEAD `fe2c7cf5...`, subject `docs(ir-073): independently review GOV-013 reconciliation`, working tree = only pre-existing untracked `wheelhouse/`). No divergence found. Proceeding.**

## 3. Authorization Basis

- **ADR-0012** (Accepted, `05e5a76`, unmodified): D4 (PyInstaller `--onedir`, not `--onefile`), D7 (resource packaging / frozen resolution — exactly the four `config/*.yaml` files, `schemas/`/`docs/`/`references/`/`spec/`/`adr/`/`tasks/`/`examples/`/`templates/` out of scope), D12 (a Release Gate must exist before any v0.3.0 tag/Release — this ET does not create or satisfy that gate). ADR-0012's own Consequences section names "PyInstaller Packaging" as a Phase K item left to a **separately authorized implementation Work Order** — this ET is that Work Order for the packaging phase specifically; it does not require a new ADR.
- **RCR-007** (Approved, `05e5a76`, unmodified): REQ-12212 (packaging — primary scope of this ET) and REQ-12213 (frozen config resolution — primary scope of this ET, resolution logic already implemented by ET-056/REQ-12213, packaging verification only newly performed here).
- **ADR-0008 / RCR-001** (unchanged): the eight-package runtime dependency closure. PyInstaller is a build-time tool, never added to `[project.dependencies]`.
- **Requirements Catalog v1.15.0** / **Traceability Matrix GOV-008 section** (reconciled by GOV-013, independently re-verified by IR-073): REQ-12212 registered "not implemented"; REQ-12213 registered "partially implemented... frozen binary end-to-end pending" — both consistent with this ET's own claim boundary (§18).

## 4. Objectives

1. Package the Desktop MVP entry point (`desktop_app/__main__.py`) with PyInstaller in `--onedir` mode, including exactly the four Required-at-runtime config resources.
2. Verify the frozen `ResourceLocator` resolves all four config files from the real, packaged bundle — not a synthetic fixture — from a location outside the Repository source tree, independent of the process's current working directory.
3. Verify the frozen bundle contains no unauthorized Repository resource directory (`war_pro/`, `schemas/`, `docs/`, `references/`, `spec/`, `adr/`, `tasks/`, `examples/`, `templates/`, `wheelhouse/`, Git metadata).
4. Record every acquisition, build, and verification step as reproducible Execution Record evidence.

## 5. In Scope

- One new `.spec` file (`desktop_app.spec`) at the Repository root.
- One local `--onedir` verification build (not committed).
- Two new test modules: `tests/test_desktop_app_pyinstaller_spec.py` (static `.spec` structure guards) and `tests/test_desktop_app_pyinstaller_packaging.py` (isolated real-build packaging validation, opt-in gated).
- Minimal, justified edits to two pre-existing tests whose own assertions ("no `.spec` file exists yet") were made stale by this ET's own authorized action of adding exactly one `.spec` file (§9 details the boundary).
- PyInstaller `6.21.0` acquisition into the project `.venv` (build-time tool; `.venv` is itself untracked and outside Git).

## 6. Explicitly Out of Scope

REQ-12213 binary-level end-to-end UI acceptance; Windows 11 Smoke Test; SHA-256 release-artifact publication; SBOM; vulnerability scan; code signing; Release Notes/Declaration; tag; push; GitHub Release; GOV-014; Catalog/Matrix reconciliation; ET-063; any `desktop_app/**` runtime remediation; any Knowledge Repository / `war_pro/` capability.

## 7. Authorized Files

| File | Action |
|---|---|
| `desktop_app.spec` | New |
| `tests/test_desktop_app_pyinstaller_spec.py` | New |
| `tests/test_desktop_app_pyinstaller_packaging.py` | New |
| `tests/test_desktop_app_shell.py` | Minimal edit — one test function only (§9) |
| `tests/test_desktop_app_shell_validation_workflow.py` | Minimal edit — one test function only (§9) |
| `tasks/ET-062-*-work-order.md` | New (this file) |
| `tasks/ET-062-*-execution-record.md` | New |
| `tasks/IR-074-*-session-level-review.md` | New |

`.gitignore` is **not** modified: `build/` and `dist/` are already ignored (verified by reading the existing file before any build was run), so no direct-necessity evidence for a `.gitignore` change exists.

## 8. Forbidden Files

`desktop_app/**` (all production modules, including `resource_locator.py` — treated as not needing modification, see §9); `evidence/**`; `decision/**`; `committee/**`; `reports/**`; `war_pro/**`; `adr/**`; `tasks/RCR-*`; `spec/04-requirements-catalog.md`; `spec/governance/traceability-matrix.md`; `pyproject.toml` `[project.dependencies]`; any Runtime business logic; `tests/test_desktop_app_shell_validation_workflow.py::test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1` (the one known, pre-existing, disclosed GOV-013 temporal-baseline-guard failure — left byte-unmodified).

## 9. Architecture Constraints

- **ADR-0012 D4**: `desktop_app.spec` uses `EXE(..., exclude_binaries=True)` followed by `COLLECT(...)` — onedir semantics only; no onefile form exists anywhere in the file (guarded by `tests/test_desktop_app_pyinstaller_spec.py`).
- **ADR-0012 D7**: `ResourceLocator` (`desktop_app/resource_locator.py`, ET-056) already implements frozen-vs-source resolution, `sys._MEIPASS`/executable-directory search, fail-closed behavior, and CWD-independence. It is treated as **not needing modification** — verified sufficient by this ET's own packaging validation tests, which point the real, unmodified `ResourceLocator` at a real frozen bundle and confirm it resolves correctly. Per the Work Order's own special rule: had the real build instead proven a `ResourceLocator` defect, this ET would have stopped and output a remediation need rather than editing `desktop_app/**` — that path was not taken because no defect was found.
- **ADR-0012 D12**: no Release Gate is created or claimed satisfied by this ET.
- **Two pre-existing test edits** (`tests/test_desktop_app_shell.py::test_no_packaging_artifact_was_introduced` → renamed `test_only_the_et062_authorized_spec_file_exists_and_no_build_or_dist_persists`; `tests/test_desktop_app_shell_validation_workflow.py::test_req_12212_remains_unsatisfied_and_no_packaging_artifact_exists` → renamed `test_req_12212_frozen_packaging_verified_but_no_build_or_dist_persists`): both tests originally asserted `list(ROOT.glob("*.spec")) == []`, an assertion this ET's own explicitly authorized action (adding exactly one `.spec` file) necessarily falsifies. Both are outside the Forbidden Files list (only the GOV-013 baseline-guard test is protected from edits), and both are "relevant desktop targeted tests" within the Work Order's own Source-Level Tests layer. The edit is minimal and preserves each test's protective intent: it now asserts **exactly** `desktop_app.spec` exists (not "any spec file", still guarding against proliferation) and that `build/`/`dist/` never persist. No other assertion in either file was touched.

## 10. Build-Tool Governance Constraints

See §"Build-Tool Governance Gap Assessment" in the Execution Record for the full reasoning. Summary: PyInstaller is not added to `pyproject.toml`; the eight-package runtime closure is unchanged; no existing `wheelhouse/` file is added, modified, or removed; PyInstaller `6.21.0` was deliberately selected (not reflexively "latest") because it is the earliest/only version line whose official PyPI classifiers declare support for this project's pinned interpreter, Python 3.14; installation was performed via `pip install pyinstaller==6.21.0` from the standard, already-trusted PyPI index (the same index the eight-package closure is sourced from), with the installed wheel's SHA-256 independently re-verified against the official PyPI JSON API digest after installation.

## 11. Requirements in Scope

| Requirement | Claim this ET makes |
|---|---|
| REQ-12212 | Engineering implementation completed (a `.spec` file exists, onedir build succeeds), pending independent review and later governance reconciliation. **Not** claimed "implemented"/"satisfied"/"closed" in the Catalog (this ET does not edit the Catalog). |
| REQ-12213 | Frozen packaging / config-resource-resolution verification completed. Binary-level end-to-end UI acceptance remains pending a future Windows 11 Smoke Test. |

## 12. Required Evidence

Exact build command; PyInstaller version, source, and installation method; SHA-256 verification; artifact directory manifest; confirmation of the four config files' presence and content-identity; confirmation of excluded/prohibited resources; full regression results with baseline reconciliation; cleanup confirmation. All recorded in the Execution Record.

## 13. Validation Commands

```
.venv\Scripts\python.exe -m pytest -q tests/test_desktop_app_pyinstaller_spec.py -p no:cacheprovider
ET062_RUN_PYINSTALLER_BUILD=1 .venv\Scripts\python.exe -m pytest -q tests/test_desktop_app_pyinstaller_packaging.py -p no:cacheprovider
.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider
git diff --check
git status --short
```

## 14. Acceptance Criteria

All 20 criteria from this session's authorizing instruction — see Execution Record §"Acceptance Criteria Results" for the item-by-item verdict.

## 15. Review Gate

A session-level supporting review (IR-074) must be authored in the same session, explicitly disclosing it is **not** organization-independent, before any commit.

## 16. Commit Gate

Exactly one local commit, subject `feat(desktop): add PyInstaller onedir packaging`, staged-file list reviewed against §7 Authorized Files before committing. No push, tag, release, amend, or squash.

## 17. Closure Gate

This ET does **not** self-close. It produces Engineering-implementation evidence for REQ-12212 and frozen-packaging evidence for REQ-12213, awaiting a separate, later, organization-independent review and any subsequent governance reconciliation (a future GOV cycle) before either requirement's Catalog/Matrix status may be advanced.

## 18. Stop Conditions

Repository baseline drift; insufficient build-tool governance basis; a need to modify `desktop_app/**` or Runtime business logic; a new runtime dependency requirement; PyInstaller succeeding only in onefile mode; the bundle requiring `war_pro/` to function; any new regression failure or a changed/removed known-failure node; any need to touch Catalog/Matrix/ADR/RCR; any need to begin Smoke Test/SBOM/checksum/release activity; an unauthorized file in the staged set. None occurred during this ET's execution (see Execution Record).

## 19. Failure Handling

On any Stop Condition, halt and report — do not self-expand scope or self-remediate. Not triggered in this execution.

## 20. Non-goals

Release readiness; v0.3.0 release-candidate status; REQ-12214..12217; Windows Smoke Test; SBOM; vulnerability scan; signing; Release Notes/Declaration; tag; push; GitHub Release; GOV-014; ET-063; organization-independent review (performed elsewhere, later); Catalog/Traceability Matrix reconciliation.

## Traceability

ET-062 (this Work Order); origin: this session's own instruction, naming REQ-12212/REQ-12213, ADR-0012 D4/D7/D12, RCR-007; ADR-0012 (Accepted, unmodified); RCR-007 (Approved, unmodified); DOC-004 **v1.15.0** (unmodified by this ET); `spec/governance/traceability-matrix.md` GOV-008 section (unmodified by this ET); GOV-013 (Closed, unmodified); IR-073 (organization-independent, unmodified); ET-061 / ET-061-R1 (Closed, unmodified); ET-056 (Closed — `ResourceLocator`, unmodified by this ET); IR-074 (session-level supporting review of this ET, not organization-independent — created by this ET).
