# ET-077 — Fresh Pytest Environment Availability and Full Regression Validation (Execution Record)

| Field | Value |
|---|---|
| Work Order | `tasks/ET-077-fresh-pytest-environment-availability-and-full-regression-validation-work-order.md` |
| Date | 2026-08-11 |
| Result | **Regression Validation Completed** |
| Baseline | `main` `9138c96883235c9a6d01ee7f63f4a27b6a4d1477`; no tracked drift; `wheelhouse/` only untracked. |

## 1. Cause Reconstruction

The prior default pytest base (`C:\tmp\pytest-of-林豐穎`) is not usable by this execution context: its ACL cannot be read. A workspace-local controlled base initially passed a direct create/read/write/delete probe, but pytest's Python 3.14 recreation of that base produced an owner-only ACL under the sandbox execution context. This caused fixture errors and pytest session-cleanup `PermissionError`; it was an environment/setup permission failure, not a product assertion result.

A second workspace-local base, run with normal Windows permissions, allowed pytest to finish but produced three assertions solely because the test's temporary path was nested under the Repository root. Those tests correctly assert that frozen-runtime error text must not contain the source-tree root; placing the simulated frozen paths beneath that root makes the check false by construction. This is a test-environment placement error, not a production defect. The three actual failures were:

- `test_frozen_runtime_without_a_resource_root_fails_closed`
- `test_frozen_runtime_never_falls_back_to_the_source_tree`
- `test_a_frozen_runtime_without_resources_fails_closed_with_no_source_tree_fallback`

No source or test file was changed.

## 2. Selected Controlled Environment

| Property | Evidence |
|---|---|
| Chosen path | `C:\tmp\wuzhi-invest-et077-9138c96` |
| Source-tree separation | Outside `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill` |
| Creation | `New-Item -ItemType Directory` succeeded. |
| Read/write probe | Wrote and read `access-probe.txt` with the exact value `et077-access-ok`. |
| Probe cleanup | Removed probe successfully and confirmed absence. |
| Pytest direction | `.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider --basetemp C:\tmp\wuzhi-invest-et077-9138c96` |
| Post-run cleanup | 121 pytest temporary children were present before cleanup; recursive removal succeeded and absence was confirmed. |

## 3. Fresh Validation Evidence

| Command | Exit code | Actual result |
|---|---:|---|
| `.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider --basetemp C:\tmp\wuzhi-invest-et077-9138c96` | 0 | **565 passed, 7 skipped, 2 warnings in 2.29s** |
| `.venv\Scripts\python.exe -m pip check` | 0 | `No broken requirements found.` |
| `git diff --check` and cached equivalent | 0 | Clean. |

The two warnings are the existing `jsonschema.RefResolver` deprecation warnings in `tests/test_knowledge_repository_runtime.py`. No failure, test error, collection failure, timeout, or permission failure occurred in the selected controlled environment.

## 4. Cleanup and Scope Verification

All three ET-077 controlled temporary paths were verified absent after the runs. The first workspace-local base was removed under normal Windows privileges because pytest had made it inaccessible to the sandboxed process; this was cleanup of a uniquely named directory created by this cycle, not an ACL change. No artifact, release record, tag, remote, or blocker/Requirement state was modified.

## 5. Result Boundary

Fresh regression evidence is now closed for this baseline. This result does **not** discharge any Release Blocker, change REQ-12214, amend RR-002/RR-003, authorize publication, or make v0.3.0 Ready for Release. It only resolves the fresh-test-environment item recorded by RR-003.

## Traceability

ET-077 Work Order; RR-003 §2(D/E), §6; IR-127 §9; IR-129 §6; `pyproject.toml`; `tests/test_desktop_app_analysis_service_resource_resolution.py`; `tests/test_desktop_app_resource_locator.py`; `tests/test_desktop_app_shell_startup_errors.py`.
