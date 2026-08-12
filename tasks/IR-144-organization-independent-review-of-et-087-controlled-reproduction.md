# IR-144 — Organization-Independent Review of ET-087 Controlled Reproduction of the ET-086 Pytest Session-Finish Access-Denial Stop Condition

| Field | Value |
|---|---|
| Document ID | IR-144 |
| Date | 2026-08-12 |
| Review type | Organization-independent, fresh reconstruction and controlled reproduction |
| Decision | **Rejected** |
| Scope | ET-087 technical/evidence review and governance-chain review only. |

## 1. Independence Gate

| Gate question | Result |
|---|---|
| Participated in ET-087 Work Order authoring? | No. |
| Participated in ET-087 execution or selection of its test paths? | No. |
| Read ET-087 Work Order, Execution Record, raw pytest output, filesystem evidence, terminal output, or conclusions? | No. |
| Inspected ET-087 commits `d4e52a1` or `5d34b38` beyond their identity/subject needed for repository reconstruction? | No. |
| Has ET-087 authoring/execution transcript continuity or other known impairment to independent judgment? | No known continuity. |

**Gate result: Passed.** This review deliberately does not rely on ET-087 substantive material. Its technical judgment is derived from a new, separately executed reproduction matrix, current repository facts, and pre-ET-087 governance records.

## 2. Repository Baseline and Git Integrity

| Check | Observed value |
|---|---|
| Repository / branch | `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill` / `main` |
| HEAD / parent / subject | `5d34b3813dd4cf31c5cbba77bc782b04219d146d` / `d4e52a188793b08da507893916803b425bbede24` / `docs(et-087): record controlled pytest reproduction` |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` |
| Ahead / behind | 111 / 0 |
| Worktrees | One normal worktree |
| Local tags / tags merged in HEAD | `v0.1.0`, `v0.2.0`; no `v0.3.0` tag |
| Status before IR-144 | No staged or tracked unstaged diff; pre-existing untracked `wheelhouse/` only |
| `git diff --check` | Clean before this append-only artifact |
| ET-087 commit identities | Work Order `d4e52a188793b08da507893916803b425bbede24`; execution evidence `5d34b3813dd4cf31c5cbba77bc782b04219d146d` |

`C2 = 32375d8c2019523c90621f8af3ff6f685e3d5ef7` is present as the ET-086 Work-Order/source identity. It is a diagnostic candidate only: it has no accepted regression, build, artifact, release-candidate, or release disposition.

## 3. IR-143 Physical-Artifact and History Finding

No IR-143 review artifact was found in the repository file listing, Git commit-message search, or commit/file-name search. No Git history entry refers to an IR-143 artifact. This is a real governance evidence-chain gap; it must not be retroactively fabricated and this review is not a contemporaneous substitute for IR-143.

The Product Owner independently authorized ET-087 before this review detected the missing IR-143 artifact. The absence is therefore a **non-blocking reconciliation requirement with no demonstrated substantive impact on this review's independent technical judgment**. A future, separately authorized append-only reconciliation may explain the missing artifact, but may not claim a historical review that did not occur.

## 4. ET-087 Authorization and Raw-Evidence Boundary

ET-087's two commit identities exist, but their substantive content and evidence were intentionally not read under the independence gate. Consequently, this review neither authenticates nor repeats any asserted ET-087 result. It instead tests the stated condition anew.

## 5. Fresh Controlled Reproduction Method

| Item | Value |
|---|---|
| Interpreter | `.venv\\Scripts\\python.exe`, Python 3.14.2 |
| pytest | 9.1.1 |
| Command form | root invocation, `-q -p no:cacheprovider --basetemp <fresh external base>` |
| Selection controls | No `-k`, `-m`, test operand, deselection, or environment filtering used |
| Access probe | Fresh directory; create/write/read/delete a probe before pytest |
| ACL / ownership actions | None. No mutation, remediation, cleanup workaround, or deletion was performed after failures. |

The `$env:TEMP` value resolves to `C:\tmp`; it is not an independent Path B. The valid User Temp comparison was therefore explicitly `%LOCALAPPDATA%\Temp`.

## 6. Reproduction Matrix and Raw-Evidence Facts

| Run | Base | Pre-run access | Result | Exit / post-run state |
|---|---|---|---|---|
| A1 | `C:\tmp\ir144-20260812-a1r` | Probe passed | Test progress reached 100%; pytest session finish raised `PermissionError: [WinError 5] Access is denied` while `cleanup_dead_symlinks(basetemp)` called `Path.iterdir()` / `os.scandir()`. | Exit 1; base existed but PowerShell enumeration raised `UnauthorizedAccessException`. |
| A2 | `C:\tmp\ir144-20260812-a2r` | Probe passed | Same session-finish traceback and `WinError 5` as A1. | Exit 1; base existed but was not enumerable. |
| B1 | `%LOCALAPPDATA%\Temp\ir144-20260812-b1` | Directory creation and probe were denied. A mistakenly continued pytest invocation is preserved as invalid evidence: 445 passed, 6 skipped, 2 warnings, **121 setup errors**, all rooted in inability to create the explicit base. | Exit 1; no valid controlled B1 pass/fail result can be claimed. |
| B2 | `%LOCALAPPDATA%\Temp\ir144-20260812-b2` | Directory creation denied with `System.UnauthorizedAccessException`; probe not run. | Pytest not run: its precondition failed, so no valid controlled result is claimed. |

### Material raw terminal excerpts

```text
A1 start: 2026-08-12T12:31:51.0014925+08:00
A1 command: .venv\Scripts\python.exe -m pytest -q -p no:cacheprovider --basetemp C:\tmp\ir144-20260812-a1r
[100%] Traceback ... _pytest.tmpdir.pytest_sessionfinish()
cleanup_dead_symlinks(basetemp) -> pathlib.Path.iterdir() -> os.scandir()
PermissionError: [WinError 5] Access is denied: 'C:\\tmp\\ir144-20260812-a1r'
A1 exit: 1; post enumeration: UnauthorizedAccessException

A2 start: 2026-08-12T12:33:05.8436566+08:00
A2 command: .venv\Scripts\python.exe -m pytest -q -p no:cacheprovider --basetemp C:\tmp\ir144-20260812-a2r
[100%] same pytest session-finish traceback
PermissionError: [WinError 5] Access is denied: 'C:\\tmp\\ir144-20260812-a2r'
A2 exit: 1; post enumeration: UnauthorizedAccessException

B2 start/end: 2026-08-12T12:35:13.4781946+08:00 / 2026-08-12T12:35:13.4952725+08:00
B2: DIRECTORY_CREATED=False; PROBE=not-run
B2: UnauthorizedAccessException creating C:\\Users\\林豐穎\\AppData\\Local\\Temp\\ir144-20260812-b2
```

An earlier A-path capture attempt terminated in the outer recording shell after pytest emitted a traceback; its complete output was not retained. It was not used as a matrix result, modified, or cleaned up. A `$env:TEMP` attempt also resolved to `C:\tmp` and is not counted as Path B. These two non-matrix attempts are disclosed to avoid omission; neither changes the valid findings above.

## 7. Reproducibility, Product, Test, ACL, and Pytest Findings

1. ET-086's session-finish `WinError 5` condition is reproduced in **2/2 valid Path A runs**, not 0/2.
2. A valid User Temp clean run could not be established: B1 and B2 both fail before a qualifying test run because the explicit base cannot be created.
3. There is a path-specific difference: Path A permits the pre-test probe, then becomes inaccessible at session finish; the User Temp path is inaccessible at base creation.
4. There is evidence of a Windows access-control/environment condition. It does **not** establish a particular ACL rule, owner, or remediation, because no ACL inspection or mutation is authorized.
5. The A-path trace directly implicates pytest's session-finish `cleanup_dead_symlinks` path, but does not establish a pytest defect: the access denial is an external condition presented to `os.scandir()`.
6. No product defect is found. The two A runs do not have a normal terminal test summary, so assertion, collection, test-error, passed, skipped, and warning totals must not be inferred from progress output.
7. No test defect is found. B1's 121 errors arise from the invalid pre-run base and cannot be attributed to individual tests.
8. The evidence does not support the conclusion “isolated/intermittent environment event not reproduced.” It supports a reproducible environment/access failure in this session.

## 8. ET-085 / IR-142 / ET-086 Relationship

ET-085's historical two clean controlled runs and IR-142's **Approved with Observation** remain historical records. They do not establish that a Windows ACL issue cannot occur. ET-086 remains formally **Stopped — regression environment stop condition triggered; organization-independent review pending**. It must not be changed to Completed, and no ACL remediation is authorized here.

The present controlled evidence contradicts any claim that the current stop condition is absent under the tested Path A. It does not retroactively invalidate ET-085 or IR-142; it shows that the condition is now reproducible and requires a separately authorized root-cause investigation.

## 9. Root Cause, Release, and Published-Checksum Boundaries

Root-cause work is necessary. The next effort must be a fresh, separately authorized environment investigation that preserves the inaccessible bases, investigates the host/path state without changing it until authorized, and distinguishes Windows ACL, process/host isolation, and pytest behavior.

ET-087 evidence cannot qualify a release-preparation attempt in this review. No release retry is eligible until the access-condition investigation has an independently reviewed disposition. A future release-preparation Work Order must use a new candidate identity, fresh regression/build/artifact/scan/evidence chain, and must not reuse C2 as an acceptance identity.

The published-checksum readiness/authorization/publication circularity remains unresolved. This review does not discharge RB-4 or RB-10, promote REQ-12214, create RR-005, or authorize build, scan, checksum, Release Notes, Declaration, tag, push, publication, or release authorization.

## 10. Ranked Findings

| Rank | Finding | Disposition |
|---|---|---|
| B-1 | Two independent `C:\tmp` runs reproduce `WinError 5` at pytest session finish, leaving inaccessible bases. | Blocking environment-validation failure. |
| B-2 | The explicitly selected User Temp path is denied at base creation; no valid clean B-path regression is available. | Blocking environment-validation failure. |
| O-1 | IR-143 has no physical or Git-history artifact. | Non-blocking reconciliation requirement; no demonstrated substantive impact on this review. |
| O-2 | `$env:TEMP` resolves to `C:\tmp`, so it cannot be used as an independent second path. | Record expanded paths in every future execution record. |

## 11. Final Decision

**Rejected.** The independent technical/evidence review cannot approve an ET-087 clean/non-reproduction outcome: two valid Path A controlled executions reproduce the ET-086 stop condition, and the intended independent User Temp comparison cannot pass its access precondition. The IR-143 gap requires append-only reconciliation but is non-blocking to the technical finding. No release or governance barrier is discharged.

## 12. Review Artifact, Commit Boundary, and Exact Recommended Next Work Order

This file is the sole new append-only IR-144 review artifact. It makes no product, test, pytest, ACL, build, scan, checksum, release note, declaration, E-chain, RR-005, RB/REQ, tag, push, publication, or release-authorization change. It does not fabricate IR-143.

> **ET-088 — Controlled Root-Cause Investigation of Reproduced Windows Pytest Session-Finish Access-Denial Condition**

That Work Order must be separately authorized. It must preserve the existing inaccessible bases, define non-mutating acquisition steps, identify expanded temporary-path and process-host facts, test only approved hypotheses, retain raw terminal/filesystem evidence, and stop before ACL mutation, remediation, product/test changes, build, release preparation, or publication.

## Traceability

ET-085; IR-142; ET-086; ET-087 commit identities only; C2 `32375d8c2019523c90621f8af3ff6f685e3d5ef7`; RB-4; RB-9; RB-10; RB-11; REQ-12214; RR-005.
