# ET-085 — Controlled Windows Pytest Basetemp / ACL Revalidation of the ET-083 Stop Condition (Execution Record)

| Field | Value |
|---|---|
| Work Order | `tasks/ET-085-controlled-windows-pytest-basetemp-acl-revalidation-work-order.md` |
| Date | 2026-08-12 |
| Result | **Completed — Organization-Independent Review Pending** |
| Scope result | Controlled diagnostic evidence only; no ACL, source, product, test, build, or release mutation. |

## 1. Fresh reconstruction and Git integrity

Repository root is `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill`; branch is `main`; HEAD is `289fd67e71e5ac433a68716966255f65e5bce439` (`docs(ir-141): independently review et-084 reconciliation`), parent `ead4f726e847bbb237939d1559dd0e5e5b7c093f`. `origin/main` is 0 ahead / 105 behind the local branch in the `origin/main...HEAD` comparison. Local and remote tags are `v0.1.0` and `v0.2.0`; no `v0.3.0` tag exists.

The sole pre-existing untracked content was `wheelhouse/`; it was not read, changed, staged, or removed. There was no staged or tracked unstaged diff. Worktree and cached `git diff --check` were clean. A single normal worktree existed before the temporary diagnostic worktree was added and was again the sole worktree after it was removed.

Relevant fresh reads included ET-084, IR-141, ET-080, IR-137, ET-082-R1, IR-140, ET-077 / IR-131, RR-004, RB-4, RB-9, RB-10, RB-11, and REQ-12214. IR-141's ZIP-path precision observation remains non-blocking documentation context only: no ZIP was read, changed, rebuilt, or reused by this work order.

## 2. Diagnostic source baseline

The detached diagnostic worktree was created at `C:\tmp\et085-9eecda3-20260812-source` from exactly `C = 9eecda3896528c8c878d922cbc66b6cad4a2c8e8` (`chore(release): prepare v0.3.0 candidate build source`). It was clean, used solely to execute tests, and then removed. `C` was neither amended, tagged, pushed, nor reclassified as a release candidate.

## 3. Windows and pytest environment

| Fact | Observed value |
|---|---|
| OS | Microsoft Windows NT `10.0.26200.0` |
| Active identity | `msi\林豐穎` |
| System Python | Python `3.10.6`; no system pytest installed |
| Test interpreter | repository `.venv\Scripts\python.exe`, Python `3.14.2` |
| pytest | `9.1.1` |
| pytest configuration | `pyproject.toml` only; `testpaths = ["tests"]`, `pythonpath = ["."]` |
| Test selection | Root invocation; no `-k`, `-m`, test path operand, deselection, or environment filtering; `-p no:cacheprovider` disables only cache provider |

The inaccessible repository `.pytest_cache` observed in ET-084 / IR-141 was not opened, modified, or used: both commands disabled the cache provider and used repository-external bases.

## 4. Path A — `C:\tmp` failure-path class

Path A was the fresh unique directory `C:\tmp\et085-9eecda3-20260812-path-a`. Before pytest it existed and passed a create/write/read/delete probe. Its observed inherited ACL included modify access for the active user SID and `NT AUTHORITY\Authenticated Users`, plus full access for `SYSTEM` and `Administrators`; no ownership or ACL command was run. The probe demonstrates actual access rather than inferring it from ACL text alone.

Exact command, executed from the detached `C` worktree:

```text
C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill\.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider --basetemp C:\tmp\et085-9eecda3-20260812-path-a
```

## 5. Run A result and cleanup result

| Category | Result |
|---|---|
| Collection | 572 tests (derived from 565 passed + 7 skipped; full normal terminal summary) |
| Test result | **565 passed, 7 skipped, 2 warnings**, exit code `0`, 8.34 s |
| Assertion / collection / test errors | None |
| `PermissionError` / `WinError 5` | None |
| pytest cleanup error | None reported |
| Post-pytest base state | Base existed and contained 121 pytest temporary items; post-run ACL read succeeded |
| Manual cleanup | First PowerShell `Remove-Item` attempt failed with host `NullReferenceException`, leaving the base. Exact-path Windows .NET deletion then succeeded; base confirmed absent. |

The two warnings are the existing `jsonschema.RefResolver` deprecation warnings from `tests/test_knowledge_repository_runtime.py:7`.

## 6. Path B — known-good repository-external base

Path B was the fresh unique directory `%LOCALAPPDATA%\Temp\et085-9eecda3-20260812-path-b`, outside the repository. Before pytest it existed and passed the same create/write/read/delete probe. Its observed inherited ACL included modify access for the active-user/Sandbox identities and full access for `SYSTEM`, `Administrators`, and the active user. No ACL or ownership change was made.

Exact command, executed from the same detached `C` worktree:

```text
C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill\.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider --basetemp %LOCALAPPDATA%\Temp\et085-9eecda3-20260812-path-b
```

## 7. Run B result and cleanup result

| Category | Result |
|---|---|
| Collection | 572 tests (derived from 565 passed + 7 skipped; full normal terminal summary) |
| Test result | **565 passed, 7 skipped, 2 warnings**, exit code `0`, 2.26 s |
| Assertion / collection / test errors | None |
| `PermissionError` / `WinError 5` | None |
| pytest cleanup error | None reported |
| Post-pytest base state | Base existed and contained 121 pytest temporary items; post-run ACL read succeeded |
| Manual cleanup | First PowerShell `Remove-Item` attempt failed with host `NullReferenceException`, leaving the base. Exact-path Windows .NET deletion then succeeded; base confirmed absent. |

The warnings are the same two existing `jsonschema.RefResolver` deprecation warnings.

## 8. Product result versus environment/cleanup result

Both complete, unfiltered regressions reached normal terminal pytest summaries. Therefore the product-test result is **PASS** for both paths: no assertion failure, collection failure, test error, or hidden test selection was observed. The environment/cleanup result is also **PASS with manual cleanup required**: pytest emitted no cleanup exception and no access denial; it left its `--basetemp` contents for the work order to remove. The initial PowerShell cleanup failure was a `NullReferenceException`, not a `PermissionError` or `WinError 5`; exact-path .NET cleanup succeeded for both bases without ACL intervention.

## 9. Classification and IR-137 relationship

**ACL classification: no reproduced ACL issue.** Path A, the ET-083 `C:\tmp` failure-path class, and Path B both passed pre-run access probes and the full suite. Neither run emitted `PermissionError`, `WinError 5`, or a pytest cleanup failure. The post-run bases were readable and ultimately removable without changing permissions.

This confirms the core IR-137 logic under a fresh controlled comparison: no path-specific `C:\tmp` access/cleanup issue was reproduced, and no broader reproducible cleanup issue was established. ET-085 does not alter IR-137's historical review or claim to explain the earlier observation; it adds bounded fresh evidence only.

## 10. ET-083, release, and candidate implications

No product or test defect was found. No ACL remediation is indicated by this evidence. ET-083 remains **Aborted — release-preparation objective incomplete** until a separately authorized decision; ET-085 itself does not make that decision. Its fresh PASS evidence makes a later release-preparation retry decision eligible for independent governance consideration, but does not authorize a retry, release readiness, blocker disposition, REQ-12214 promotion, RR-005, or release activity.

Candidate `C` remains diagnostic/historical only. A future separately authorized retry must freshly determine whether a later `C2` is required or whether a fresh build from an explicitly requalified source is appropriate. The quarantined ET-083 ZIP remains untouched and ineligible as final-release evidence.

RB-4, RB-9, RB-10, and RB-11 remain Standing. REQ-12214 remains `implemented (engineering-complete), release-unverified`.

## 11. Files changed, validation, and decision

Only this Work Order and Execution Record were added. Validation performed: Git baseline/status/diff checks; detached fixed-source verification; Windows/Python/pytest identity checks; pre-run access probes and ACL reads; two complete pytest runs; post-run state/ACL reads; exact temporary-path cleanup verification; and final worktree removal. No product/test/config/packaging/ACL mutation, build, ZIP operation, checksum, scan, tag, push, publication, or release action occurred.

**Final decision:** ET-085 is **Completed — Organization-Independent Review Pending**. The exact recommended next work order is:

> **IR-142 — Organization-Independent Review of ET-085 Controlled Windows Pytest Basetemp / ACL Revalidation**

Only after that independent review may a later, separately authorized governance cycle decide whether an ET-083 release-preparation retry is appropriate.

## Traceability

ET-084; IR-141; ET-082-R1; IR-140; ET-080; IR-137; ET-077 / IR-131; RR-004; RB-4; RB-9; RB-10; RB-11; REQ-12214; candidate `C`.
