# ET-080 — Controlled Fresh-Validation / Temporary-Directory Reproducibility (Execution Record)

| Field | Value |
|---|---|
| Work Order | `tasks/ET-080-controlled-fresh-validation-temporary-directory-reproducibility-work-order.md` |
| Date | 2026-08-11 |
| Result | **Environment reproducibility observation reproduced; no fresh full-suite PASS** |
| Baseline | `main` `5b4b3f6ade39b734ddf04182209258076c3bcf35`; no pre-existing tracked drift; only pre-existing untracked `wheelhouse/`. |

## 1. Controlled Bases and Probes

Two unique, repository-external bases were used and never reused:

| Attempt | Base | Pre-pytest probe | Post-run cleanup |
|---|---|---|---|
| 1 | `C:\\tmp\\wuzhi-invest-et080-5b4b3f6` | Created; wrote and read `et080-access-ok`; removed probe; **PASS** | Directory access was denied after pytest; targeted removal verified the directory absent. |
| 2 | `C:\\tmp\\wuzhi-invest-et080-5b4b3f6-r2` | Created; wrote and read `et080-r2-access-ok`; removed probe; **PASS** | Directory access was denied after pytest; targeted removal verified the directory absent. |

The directories were outside the repository source tree. Cleanup removed only the exact unique directories created by this Work Order. No ACL was changed.

## 2. Validation Results

| Command | Result | Actual evidence |
|---|---:|---|
| `.venv\\Scripts\\python.exe -m pip check` | 0 | `No broken requirements found.` |
| `.venv\\Scripts\\python.exe -m pytest --collect-only -q -p no:cacheprovider` | 0 | **572 tests collected**; existing two `jsonschema.RefResolver` deprecation warnings. |
| `.venv\\Scripts\\python.exe -m pytest -q -p no:cacheprovider --basetemp C:\\tmp\\wuzhi-invest-et080-5b4b3f6` | 1 | At session finish, pytest `tmpdir.cleanup_dead_symlinks()` failed at `pathlib.Path.iterdir()` with `PermissionError: [WinError 5] Access is denied` for the selected base. |
| `.venv\\Scripts\\python.exe -m pytest -q -p no:cacheprovider --basetemp C:\\tmp\\wuzhi-invest-et080-5b4b3f6-r2` | 1 | Independently reproduced the same session-finish `PermissionError: [WinError 5] Access is denied` for the second selected base. |
| `git diff --check` and cached equivalent | 0 | Clean before evidence-record authoring. |

Both full runs reached 100% test-progress display, then terminated during pytest's temporary-directory session cleanup. Pytest emitted error-progress markers before terminal reporting, but its session-finalization exception prevented a normal terminal summary or per-test failure report. Consequently this cycle does not infer any product assertion failure from those markers, and it does not claim a passing regression result.

## 3. Classification

The observation is reproducible at the **test-execution environment / pytest temporary-directory cleanup** boundary:

- The base directories were create/read/write/remove-capable immediately before pytest.
- The same unique-path access denial occurred only after pytest ran, in pytest's own `cleanup_dead_symlinks()` session-finalization path.
- The failure reproduced on a second newly created repository-external base.
- No pytest assertion-failure report, collection failure, production exception, or source/test change was produced by this Work Order.

This is therefore a reproduced **environment reproducibility observation**, not evidence sufficient to classify a production defect or a regression defect. It leaves this cycle without a current full-suite PASS.

## 4. Scope and Governance Boundary

No production, test, ACL, version, blocker, REQ-12214, or release-facing record was modified. No push, tag, GitHub Release, publication, or release authorization occurred. RB-4, RB-9, RB-10, and RB-11 remain standing; RB-9 remains the aggregate Release Gate. Local execution evidence remains distinct from published release evidence under ADR-0012 D12.

The controlled validation phase is complete with a reproduced observation. Any subsequent release-preparation planning remains separately authorized work and cannot treat this record as a positive readiness or release gate decision.

## Traceability

ET-080 Work Order; IR-136; ET-079; RR-004; IR-134; ET-077; IR-131; `spec/governance/release-readiness-checklist.md` Sections D/E; `pyproject.toml`.
