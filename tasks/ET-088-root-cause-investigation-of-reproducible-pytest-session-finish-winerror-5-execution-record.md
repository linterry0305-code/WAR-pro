# ET-088 — Root-Cause Investigation of Reproducible Pytest Session-Finish WinError 5 on Windows (Execution Record)

| Field | Value |
|---|---|
| Work Order | `tasks/ET-088-root-cause-investigation-of-reproducible-pytest-session-finish-winerror-5-work-order.md` |
| Date | 2026-08-12 |
| Status | **Completed — Organization-Independent Review Pending** |
| Classification | **Root cause identified — high confidence** |

## 1. Repository, authorization, and evidence integrity

The investigation began only after the ET-088 Work Order was committed as `9eae5b1`. Baseline was `main` at IR-144 `7b89462`, `origin/main` `e8e906e`, 112 ahead/0 behind, one worktree, tags `v0.1.0` and `v0.2.0`, clean tracked/cached whitespace, and pre-existing untracked `wheelhouse/` untouched. ET-086, ET-085/IR-142, IR-137, and IR-144 were freshly reconstructed. IR-144's two `C:\tmp` reproductions and its rejection are valid predecessors; ET-087 is not treated as a clean 0/4 result.

All new commands, outputs, timestamps, identities, source observations, and DACL query results are retained in [raw-command-transcript.md](../evidence/et-088/raw-command-transcript.md). The diagnostic-only plugin is [basetemp_probe_plugin.py](../evidence/et-088/basetemp_probe_plugin.py). `wheelhouse/` was neither read, altered, staged, nor committed.

## 2. Reproduction matrix

| Path | Preflight | Pytest result | Filesystem/session-finish result |
|---|---|---|---|
| A: `C:\tmp` | IR-144 A1/A2 create/read/write/delete passed | Both executions reached progress 100%; no valid normal summary | Both exited 1 in `cleanup_dead_symlinks` / `Path.iterdir` / `os.scandir` with `WinError 5`; the bases became unlistable. |
| B: `%LOCALAPPDATA%\Temp` | Creation denied; B1 was an invalid run and B2 was correctly not run | No valid external-control summary | `UnauthorizedAccessException` at base creation. |
| C: neutral external visualizations root | C1/C2/C3 preflight passed | C2/C3 reached progress 100%; no valid normal summary | C2/C3 reproduced the same session-finish `WinError 5` and inaccessible base. |

The instrumented C3 run showed `PermissionError` at `pytest_sessionstart`, before any test ran. Thus progress markers do not establish product PASS; the 121 B1 setup errors are invalid-control evidence, not product/test failures.

## 3. Hypothesis results

| Hypothesis | Finding |
|---|---|
| `C:\tmp` parent ACL or inheritance | Not causal as a path-specific cause: the same result occurs in neutral Path C. Its parent is an ordinary non-reparse directory with usable inherited access before pytest. |
| Unique basetemp child ACL / owner | Causal. Python `mkdir(mode=0o700)` produces a protected child DACL containing only Owner Rights, SYSTEM, and Administrators; it drops inherited `CodexSandboxUsers` access. |
| pytest 9.1.1 behavior | Causal trigger, not independently a pytest defect. For explicit `--basetemp`, `TempPathFactory.getbasetemp()` removes an existing base then calls `basetemp.mkdir(mode=0o700)`; session finish later calls `cleanup_dead_symlinks()` and `Path.iterdir()`. |
| `Path.iterdir()` access semantics | It faithfully surfaces the already-existing DACL denial through `os.scandir`; it is the exact failing operation, not the cause of the access state. |
| Symlink, junction, reparse point | Not supported. Parent has no reparse point; fresh direct `mode=0o700` creation reproduces the issue without a reparse point. |
| Defender, antivirus, indexing, external process | Not supported. No Python/pytest process remained; Defender and SearchIndexer presence has no handle/path correlation. No handle tool was available. |
| Delayed handles / worker retention | Not supported. The instrumented probe is denied at session start, before workers or tests. |
| Python 3.14 Windows behavior | Causal contributing platform behavior. A direct Python 3.14 `mkdir(mode=0o700)` followed immediately by `os.scandir` fails with WinError 5; default-mode sibling creation and scan succeeds. |
| Intermittent state | Rejected. The behavior is deterministic across fresh A and C paths and direct mode control. |

## 4. ACL, owner, and official behavior

The read-only owner/DACL query found the mode-0700 directory owned by `MSI\林豐穎`, with protected SDDL `D:P` and ACEs only for OWNER RIGHTS, SYSTEM, and Administrators. This conflicts with the restricted CodexSandboxUsers execution context, which needs the inherited access present on normal-default-mode directories. No owner, DACL, inheritance, integrity level, or effective-access setting was changed.

Python's official documentation states that since 3.13 Windows specially handles `mode=0o700` by applying access control for the current user and administrators. Pytest's official source documents the matching explicit-basetemp `mkdir(mode=0o700)` behavior and its session-finish dead-symlink cleanup. The direct controls demonstrate that this interaction, rather than product code or a single parent path, causes the denied directory.

## 5. Product, test, release, and governance boundaries

No product defect and no test defect are established. No source/product/test/configuration/dependency/version change, pytest patch, ACL remediation, ownership change, antivirus disablement, build, ZIP, scan, checksum evidence, Release Notes, Declaration, E-chain, RR-005, RB/REQ disposition, tag, push, publication, or release authorization was performed.

ACL is causally involved in the Python-3.14/pytest/limited-token interaction. Pytest is causal as the caller selecting `mode=0o700`, but this evidence does not justify an upstream pytest patch. Path specificity is not causal. External interference is unsupported.

Minimum mitigation is a separately authorized environment/workflow decision: run the governed test cycle in a test environment whose token can access Python-created mode-0700 directories, or use an explicitly qualified interpreter/runtime that does not exhibit this Windows mode behavior. It is **not** authorization to mutate ACLs, patch pytest, or select a workaround in this execution.

Release-preparation retry remains blocked. RB-4, RB-9, RB-10, and RB-11 remain Standing; REQ-12214 remains `implemented (engineering-complete), release-unverified`; RR-002/RR-003/RR-004 remain historical and RR-005 is not created. IR-143 remains an outstanding append-only governance reconciliation item and did not block this diagnostic investigation.

## 6. Decision and recommended next Work Order

ET-088 is **Completed — Organization-Independent Review Pending**. The root cause is identified with **high confidence**: the Python 3.14 Windows handling of `mkdir(mode=0o700)`, invoked by pytest 9.1.1 for explicit `--basetemp`, creates a protected DACL incompatible with the restricted execution token; pytest then exposes the existing denial at session finish through `Path.iterdir()`.

> **IR-145 — Organization-Independent Review of ET-088 Python 3.14 / Pytest Explicit-Basetemp DACL Root-Cause Investigation**

That review must independently validate this attribution and decide whether a separately authorized environment/workflow mitigation investigation is warranted. It must not authorize ACL mutation, pytest patching, product/test changes, release preparation, or release action.

## Files changed and evidence saved

- `tasks/ET-088-root-cause-investigation-of-reproducible-pytest-session-finish-winerror-5-execution-record.md`
- `evidence/et-088/raw-command-transcript.md`
- `evidence/et-088/basetemp_probe_plugin.py`

## Traceability

IR-144; ET-087 commit identities; ET-086; ET-085; IR-142; IR-137; RB-4; RB-9; RB-10; RB-11; REQ-12214; RR-002; RR-003; RR-004.
