# IR-142 — Organization-Independent Review of ET-085 Controlled Windows Pytest Basetemp / ACL Revalidation

| Field | Value |
|---|---|
| Document ID | IR-142 |
| Reviews | ET-085 Work Order and Execution Record |
| Reviewed commit | `dab10b78c3153a202360a4e440e6d64906b9ced4` |
| Date | 2026-08-12 |
| Decision | **Approved with Observation** |

## 1. Organization-Independence Gate

| Gate question | Result |
|---|---|
| Participated in ET-085 Work Order authoring? | No. |
| Participated in ET-085 Execution Record authoring? | No. |
| Performed either ET-085 pytest run? | No. |
| Selected either ET-085 basetemp? | No. |
| Interpreted the ET-085 pytest, cleanup, or ACL results before this review? | No. |
| Created commit `dab10b7`? | No. |
| Decided that the ACL issue was not reproduced? | No. |
| Has ET-085 authoring/execution transcript continuity? | No. |
| Has any other continuity that impairs independent judgment? | No known continuity. |

**Gate result: Passed.** This review is reconstructed from committed Git objects, the governing records, the ET-085 evidence record, and a static inspection of the installed pytest temporary-directory implementation. It does not treat an authoring or execution transcript as evidence.

## 2. Repository Baseline and Git Integrity

| Check | Observed value |
|---|---|
| Repository root / branch | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` / `main` |
| HEAD / parent | `dab10b78c3153a202360a4e440e6d64906b9ced4` / `289fd67e71e5ac433a68716966255f65e5bce439` |
| HEAD subject | `docs(et-085): revalidate pytest basetemp acl stop condition` |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` |
| Ahead / behind | 106 ahead / 0 behind |
| Worktrees | One normal worktree |
| Local / remote tags | `v0.1.0`, `v0.2.0` only; no `v0.3.0` tag |
| Current status | No staged or tracked unstaged diff; pre-existing untracked `wheelhouse/` remains |
| Whitespace | Worktree and cached `git diff --check` are clean |

The reviewed commit has the stated full SHA, its stated parent, and exactly two added files:

- `tasks/ET-085-controlled-windows-pytest-basetemp-acl-revalidation-work-order.md`
- `tasks/ET-085-controlled-windows-pytest-basetemp-acl-revalidation-execution-record.md`

`git show --check dab10b7` is clean. The commit is limited to ET-085 governance artifacts; it contains no product, test, pytest-configuration, ACL, version, build, package, checksum, scan, release-record, blocker, requirement, tag, push, publication, or authorization change.

## 3. Reviewed Governance and Historical Evidence

This review read ET-085; ET-084 and IR-141; the ET-083 aborted-execution reconstruction in those records; ET-082-R1 and IR-140; ET-080 and IR-137; ET-077 and IR-131; RR-004; and the current Requirements Catalog, Traceability Matrix, and Release Readiness Checklist.

The governing chain remains internally consistent:

`ET-077 / IR-131 fresh PASS → ET-080 claimed cleanup reproduction → IR-137 rejection after two fresh PASSes → ET-084 reconciliation of ET-083 as aborted and C/ZIP quarantine → IR-141 approval → ET-085 controlled diagnostic revalidation`.

ET-085 adds bounded diagnostic evidence. It does not rewrite ET-083, ET-080, or IR-137.

## 4. Controlled-Test Reconstruction

ET-085's committed Execution Record identifies a detached repository-external worktree at exactly `C = 9eecda3896528c8c878d922cbc66b6cad4a2c8e8`, with no source, product, test, configuration, or ACL change. `C` is the historical version-only candidate commit and remains diagnostic only.

The documented test interpreter is the repository `.venv\\Scripts\\python.exe` (Python 3.14.2) with pytest 9.1.1. The root invocation has no test operand, `-k`, `-m`, deselection, or environment filtering. `-p no:cacheprovider` disables only pytest's cache provider; it does not select tests.

| Item | Path A — failure-path class | Path B — known-good user Temp path |
|---|---|---|
| Base | `C:\\tmp\\et085-9eecda3-20260812-path-a` | `%LOCALAPPDATA%\\Temp\\et085-9eecda3-20260812-path-b` |
| Pre-run state | Fresh unique external directory; create/write/read/delete probe passed | Fresh unique external directory; same probe passed |
| Exact documented command | `...python.exe -m pytest -q -p no:cacheprovider --basetemp C:\\tmp\\et085-9eecda3-20260812-path-a` | `...python.exe -m pytest -q -p no:cacheprovider --basetemp %LOCALAPPDATA%\\Temp\\et085-9eecda3-20260812-path-b` |
| Collection | 572 | 572 |
| Result | 565 passed, 7 skipped, 2 warnings | 565 passed, 7 skipped, 2 warnings |
| Exit code | 0 | 0 |
| Assertion / collection / test errors | None | None |
| `PermissionError` / `WinError 5` | None | None |
| Pytest cleanup error | None reported | None reported |
| Post-run base | Readable; 121 pytest temporary items remained | Readable; 121 pytest temporary items remained |
| Final cleanup | Exact-path .NET deletion succeeded; base absent | Exact-path .NET deletion succeeded; base absent |

The stated two warnings are the existing `jsonschema.RefResolver` deprecations at `tests/test_knowledge_repository_runtime.py:7`. The record distinguishes the initial host `Remove-Item` `NullReferenceException` from a permission denial; it is not `PermissionError` or `WinError 5`.

## 5. Regression, Product, and Test Findings

The documented totals exactly account for the current expected baseline: **572 collected = 565 passed + 7 skipped**, with two warnings and no deselection. The existing ET-077 / IR-131 and IR-137 fresh results corroborate that same baseline.

**No product defect found.** Neither run records an assertion failure, a product exception, a failed test, a test error, or a collection failure. **No test defect found.** The evidence does not support inventing either type of defect from retained temporary files.

## 6. ACL, Environment, and Cleanup Semantics

Both paths passed their pre-test access probes; neither path produced pre-test access failure, post-test access denial, pytest cleanup failure, `PermissionError`, or `WinError 5`. No ACL, owner, inherited-permission, or system temporary-directory setting was changed. Both exact named directories were eventually deleted.

Static inspection of the installed pytest 9.1.1 implementation confirms the relevant distinction. With a user-specified `--basetemp`, pytest removes any pre-existing base and recreates it at session setup. On normal session finish, its success-path automatic `rmtree` applies only when no explicit basetemp was given; it then performs dead-symlink cleanup rather than requiring deletion of the explicitly supplied base root. Therefore retained content under the two specified bases is normal/acceptable `--basetemp` persistence behavior, not an independently established cleanup failure.

The successful manual deletion is materially different from the ET-083-class stop condition: it demonstrates that the bases were accessible and removable without an ACL intervention. It must not be generalized into a claim that Windows can never have an ACL issue.

**Environment reproducibility finding:** ET-083's observed access/cleanup stop condition was **not reproduced under ET-085's controlled revalidation**. The evidence is sufficient for that bounded statement only. There is no evidence for a general reproducible ACL defect or for ACL remediation.

## 7. ET-083, IR-137, C, and ZIP Dispositions

ET-083 remains a valid historical event with status **Aborted — release-preparation objective incomplete**. ET-085 does not retroactively complete it; its effect is limited to a controlled non-reproduction finding.

IR-137 remains valid. ET-085's two clean runs are consistent with IR-137's two controlled fresh passes and provide no reason to reopen a general reproducible ACL-defect finding.

`C = 9eecda3...` remains a historical/quarantined diagnostic baseline, not an accepted release candidate. The quarantined ET-083 ZIP remains historical/intermediate evidence and is not eligible as final-release, published-checksum, or RR-005 evidence. No artifact acceptance occurred.

## 8. Release Boundaries and Retry Eligibility

ET-085 does not discharge RB-4, RB-9, RB-10, or RB-11; it does not promote REQ-12214; it does not create RR-005; and it does not authorize publication. The independent published-checksum ↔ readiness/authorization/publication circularity remains unresolved. RR-002 through RR-004 remain historical records, with RR-004's recorded decision still **Not Ready**.

| Item | Status after this review |
|---|---|
| RB-4 | Standing — published-checksum prerequisite remains unmet |
| RB-9 | Standing — aggregate release gate |
| RB-10 | Standing — REQ-12214 remains its sole constituent |
| RB-11 | Standing — distinct release-authorization boundary |
| REQ-12214 | `implemented (engineering-complete), release-unverified` |
| RR-005 | Must not yet be created |

ET-085 removes the observed environment/ACL concern as a predecessor to considering a **fresh** retry. No environment remediation is warranted on this evidence. A new, separately authorized Work Order may be created; it must not resume or mark ET-083 completed. It should create a fresh candidate **C2**, a newly built artifact, and a fresh evidence chain, with the existing C and ZIP retained solely as historical diagnostic/quarantine evidence.

## 9. Authorization-Leakage Review

No authorization leakage found. ET-085 neither implies nor grants ET-083 completion, C or ZIP acceptance, a new build, RR-005, blocker discharge, REQ promotion, release authorization, tag, push, GitHub Release, publication, or any ACL change.

## 10. Ranked Findings

| Rank | Finding | Disposition |
|---|---|---|
| O-1 | The Execution Record contains the summary results and commands, but not raw terminal-log artifacts for the two runs; Path B is expressed through `%LOCALAPPDATA%` rather than a separately recorded expanded absolute path. | Non-blocking auditability observation. Any fresh C2 release-preparation cycle should retain raw terminal output and the expanded path in its contemporaneous evidence. |
| I-1 | `wheelhouse/` is currently untracked. It is documented as pre-existing and untouched, but the worktree is not fully clean. | Do not stage, remove, or otherwise treat it as part of this review. It prevents a clean-worktree IR commit in this session. |

Neither observation undermines the bounded controlled-test, cleanup, C/ZIP-quarantine, or release-boundary conclusions.

## 11. Final Decision

**Approved with Observation.** ET-085 credibly records two complete, unfiltered controlled regressions at the established 572 / 565-pass / 7-skip / 2-warning baseline, with no product/test failure or permission failure. It correctly separates normal explicit-basetemp persistence from actual cleanup failure, and it supports only the bounded conclusion that the ET-083 stop condition was not reproduced. It does not change ET-083's aborted status or any release/governance disposition.

## 12. Review Artifact and Exact Recommended Next Work Order

This IR-142 document is the sole new review artifact. No product, test, ACL, pytest execution, version, build, scan, Release Notes/Declaration, RR-005, RB/REQ disposition, tag, push, GitHub Release, or publication was performed.

No local commit is created because the current worktree contains the pre-existing untracked `wheelhouse/` directory and is not fully clean.

> **ET-086 — Fresh v0.3.0 Release-Preparation Retry: C2, New Artifact, and Evidence Chain**

That future Work Order must be separately authorized; begin from a freshly qualified C2 source state; produce a new artifact and contemporaneous raw test/build/evidence records; preserve C and the ET-083 ZIP as quarantined historical evidence; and stop before RR-005, blocker/REQ disposition, tag, push, publication, or release authorization. It must not retroactively continue ET-083.

## Traceability

ET-085; ET-084; IR-141; ET-083 aborted-execution reconstruction; ET-082-R1; IR-140; ET-080; IR-137; ET-077; IR-131; RR-004; RB-4; RB-9; RB-10; RB-11; REQ-12214; `spec/04-requirements-catalog.md`; `spec/governance/traceability-matrix.md`; `spec/governance/release-readiness-checklist.md`; candidate `C`.
