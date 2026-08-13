# IR-149 — Organization-Independent Review of ET-092 C3 Native Regression Gate

| Field | Value |
|---|---|
| Document ID | IR-149 |
| Date | 2026-08-12 |
| Reviewed | ET-092 Work Order, Execution Record, `evidence/et-092/`, IR-148, ET-091, and fresh repository/runtime checks |
| Decision | **Approved with Observation** |
| Scope | Organization-independent review of the ET-092 native regression gate only |

## 1. Independence Gate

The ET-092 Work Order, Execution Record, raw native evidence, and post-run evidence existed before this review. This review did not modify product code, tests, Python/pytest, ACLs, ownership, dependencies, or the raw ET-092 evidence. No release action was performed.

**Gate result: Passed.** No organization-independence impairment was identified.

## 2. Repository Baseline and Git Integrity

Fresh reconstruction produced:

| Check | Result |
|---|---|
| Repository | `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill` |
| Branch | `main` |
| Current HEAD | `79e097b316f12924c4e925c88081c9e8ea697cdf` |
| Reviewed C3 candidate | `0c289b79b2c4b140a0f3b1321e909e997ba5a99e` |
| Parent | `5bc5ea3b68efa29233483c3bae68a15d0aa29dbb` |
| Subject | `docs(ir-148): review et-091 native validation context` |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` |
| Ahead / behind | `0 / 120` relative to `origin/main...HEAD` |
| Tags | `v0.1.0`, `v0.2.0`; no tag at C3 |
| Worktrees | One |
| Tracked diff | None |
| Staged diff | None |
| `git diff --check` | Clean |

The untracked paths are the declared ET-091/ET-092 evidence and task artifacts plus `wheelhouse/`; no tracked drift was found. The current branch has since advanced beyond C3 with the ET-093 authorization-reconciliation commit. That later commit is not part of the reviewed regression source; all C3 findings below are bound to the exact candidate SHA and its native evidence.

## 3. C3 Identity and Revision Binding

C3 is freshly and exactly bound across the Work Order, Execution Record, `native-environment.json`, and `execution-summary.json` to `0c289b79b2c4b140a0f3b1321e909e997ba5a99e`. The native command package also re-checks the revision before execution. The C3 commit changes only the IR-148 review document; the product and test tree is unchanged at C3. The repository's current HEAD is later, but is explicitly excluded from the C3 regression finding.

**Finding:** The native regression evidence is bound to the exact C3 revision, not to C, C2, ET-083, ET-086, or the historical ZIP.

## 4. Native Context Authenticity and Runtime Parity

The evidence records native Windows PowerShell 5.1, normal user `MSI\\林豐穎`, `elevated: false`, Windows 11, `TEMP/TMP=C:\\tmp`, and no ACL or ownership mutation. It records Python 3.14.2 and pytest 9.1.1, matching the ET-092 requirements. The command package refuses Administrator elevation and refuses a set `PYTEST_ADDOPTS`.

Fresh runtime checks independently confirmed Python 3.14.2, pytest 9.1.1, and an empty process `PYTEST_ADDOPTS` value.

**Finding:** Context B authenticity and Python/pytest parity are supported.

## 5. Hidden Selection and Suite Integrity

The governed command is exactly:

```text
.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider
```

It contains no test path, node ID, keyword, marker, deselection, or subset filter. `pyproject.toml` declares `testpaths = ["tests"]` and no filtering configuration. Fresh `--collect-only -q -p no:cacheprovider` reported **572 tests collected**.

**Finding:** No hidden selection, marker filtering, reduced suite, or path filtering was identified.

## 6. Formal Regression and Raw Evidence

`regression.stdout.txt` is non-empty and ends with the normal pytest summary; `regression.stderr.txt` is zero bytes. The recorded native run is:

```text
572 collected
565 passed
7 skipped
2 warnings
exit code 0
```

The two warnings are the known `jsonschema.RefResolver` deprecation warnings. A fresh scan found no `PermissionError`, `WinError 5`, traceback, assertion failure, collection error, test error, or setup error in the raw stdout/stderr.

**Finding:** The formal native regression baseline is satisfied.

## 7. Session-Finish and Temp Lifecycle Evidence

`post-run-session-finish.json` contains the explicit marker `ET-092-POST-RUN-SESSION-FINISH`, pytest exit code 0, closed stdout/stderr, and a successful post-run probe. Both pre-run and post-run probes report `create=true`, `read=true`, `list=1`, and `delete=true`; fresh checks confirmed neither probe directory remains.

**Finding:** Session finish and temporary-directory lifecycle completed normally.

## 8. Defect Boundary and Historical Candidates

No product assertion defect, repository test-logic defect, or temporary/setup infrastructure error is established by the ET-092 evidence. The prior Context A `WinError 5` results remain environment-affected historical evidence and are not used as the ET-092 baseline. ET-083 remains aborted/quarantined, ET-086 remains stopped, and C2 remains diagnostic-only.

## 9. Regression Gate Decision

**ET-092 C3 native regression gate: PASS.**

All binding criteria are satisfied: C3 identity, native Context B authenticity, Python/pytest parity, full-suite integrity, 572 collection, 565 passed, 7 skipped, 2 warnings, exit code 0, explicit session-finish evidence, normal temp lifecycle, and no product/test/permission defect.

## 10. Build Eligibility and Boundary

C3 is eligible to serve as the immutable build source for the next separately authorized ET-092 build phase. This review does not itself authorize build, packaging, scan, checksum, Release Notes/Declaration, E3, RR-005, blocker or requirement disposition, tag, push, publication, or release authorization. The ET-092 Execution Record correctly leaves those gates pending.

## 11. Final Decision

**Approved with Observation.** The observation is procedural: the current Work Order explicitly ends at the native regression handoff, so build must remain a separately authorized next boundary. No evidence remains that blocks the regression gate or the use of immutable C3 as the proposed build source.

## 12. Completion Report

1. Independence Gate: Passed.
2. Repository baseline: Freshly reconstructed.
3. Git integrity: Clean tracked/staged state; `git diff --check` clean.
4. C3 identity: Exact full SHA verified.
5. C3 revision binding: Work Order and native evidence agree on the exact C3 candidate; later current HEAD is excluded.
6. Native context authenticity: Native Windows PowerShell, non-Administrator.
7. Non-Admin finding: `elevated: false`.
8. Python version: 3.14.2.
9. Pytest version: 9.1.1.
10. Hidden selection finding: None identified.
11. Formal collection baseline: 572.
12. Regression summary: 565 passed, 7 skipped, 2 warnings.
13. Exit code: 0.
14. Assertion/collection/test errors: 0.
15. PermissionError/WinError findings: 0.
16. Session-finish evidence: Explicit marker present.
17. Temp lifecycle: Create/read/list/delete passed before and after run.
18. Product defect finding: None.
19. Test defect finding: None.
20. Historical candidate preservation: ET-083/ET-086/C2 not reused.
21. Regression gate decision: PASS.
22. C3 build-source eligibility: Eligible, subject to build authorization.
23. ET-092 build-phase resumption: Permitted only at the separately authorized next boundary.
24. Remaining predecessor: No regression predecessor remains; build/package/release gates remain.
25. Final decision: Approved with Observation.
26. Review artifact: This IR-149 file; the review artifact remains uncommitted in the worktree.

## Traceability

ET-092; ET-091; IR-148; ET-090; IR-147; ET-089; IR-146; ET-088; IR-145; ET-086; ET-084; IR-141; ET-082-R1; IR-140; IR-137; RR-004; ADR-0012 D12; RCR-007; REQ-12214; RB-4; RB-9; RB-10; RB-11; IR-143.
