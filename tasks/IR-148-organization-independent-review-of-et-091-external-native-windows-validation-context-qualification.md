# IR-148 — Organization-Independent Review of ET-091 External Native Windows Validation-Context Qualification

| Field | Value |
|---|---|
| Document ID | IR-148 |
| Date | 2026-08-12 |
| Reviewed | ET-091 Work Order, Execution Record, `evidence/et-091/`, IR-147, ET-090, IR-146, ET-089, IR-145, ET-088, ET-087/IR-144, ET-086, ET-085/IR-142, governance references, and fresh repository/runtime checks |
| Decision | **Approved with Observation** |
| Scope | Organization-independent review of external native Windows validation-context qualification only |

## 1. Organization-Independence Gate

This review was performed after the ET-091 Work Order, native command package, raw evidence, and Execution Record existed. The review did not execute the native command package, alter its evidence, change ACLs, modify Python/pytest/product/tests, or perform release work. The artifacts were independently read and cross-checked against fresh repository and runtime observations.

**Gate result: Passed.** No organization-independence impairment was identified from the available record.

## 2. Fresh Repository Reconstruction

| Check | Fresh observation |
|---|---|
| Repository | `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill` |
| Branch | `main` |
| HEAD | `5bc5ea3b68efa29233483c3bae68a15d0aa29dbb` |
| HEAD parent | `5d1deda925cedeeadd080878910e274dfd98ca24` |
| HEAD subject | `docs(et-090): evaluate qualified execution contexts` |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` |
| Ahead / behind | `118 / 0` |
| Worktrees | One worktree |
| Tags | `v0.1.0`, `v0.2.0`; no `v0.3.0` tag |
| Tracked diff | None; `git diff --check` clean |
| Untracked state | ET-091 evidence and records, IR-147, and pre-existing `wheelhouse/`; no tracked drift |

The ET-091 authorized revision is therefore the current HEAD. The untracked evidence and task files are review inputs, not committed release state.

## 3. Authorization Chain and Scope

Fresh reads of ET-091 and its predecessor chain support the stated scope: **external native Windows validation-context qualification only**. ET-091 does not authorize product/test changes, ACL/ownership mutation, Python/pytest changes, build, package, scan, checksum publication, Release Notes/Declaration, candidate promotion, RR-005, tag, push, publication, or release authorization.

The chain from ET-088/IR-145 through ET-090/IR-147 is coherent: Context A's repeated pytest temporary-directory `WinError 5` remained unqualified, and ET-091 was the separately bounded external-context qualification work.

## 4. Raw Evidence Integrity

The complete generated package is present: `native-environment.json`, `execution-summary.json`, both stdout files, and both stderr files. The stdout files are complete pytest transcripts ending in normal summaries; both stderr files are zero bytes. The environment record captures native identity, `elevated: false`, Windows/PowerShell, Python executable/version, pytest version, repository path/revision, `TEMP`, `TMP`, `PYTEST_ADDOPTS`, and an external temp probe.

No evidence shows Administrator elevation, `takeown`, `icacls`, ACL/ownership mutation, toolchain modification, product/test modification, or hidden test selection.

## 5. Revision, Runtime, and Hidden-Selection Binding

The authorized and observed revision is identical in the Work Order, environment, summary, and both run records:

```text
5bc5ea3b68efa29233483c3bae68a15d0aa29dbb
```

Both runs used:

```text
.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider
```

Fresh runtime checks report Python 3.14.2 and pytest 9.1.1. Fresh collection reports `572 tests collected`. `PYTEST_ADDOPTS` is `null`; the command contains no path, node-id, keyword, marker, deselection, or filtering argument. The evidence supports a complete, unfiltered suite.

## 6. Native Context Authenticity

The evidence identifies a normal native Windows PowerShell process for `MSI\林豐穎`, with `elevated: false`, Windows 11 Home `10.0.26200`, and PowerShell `5.1.26100.8875`. The command package explicitly stops in an Administrator process and performs no remediation. The external `C:\tmp` probe successfully created, read, enumerated, and deleted its temporary directory.

**Finding:** Context B is authentic as a native non-Administrator Windows execution context. No contrary elevation or mutation evidence was found.

## 7. Runs and Repeatability

| Run | Exact result | Exit | stderr |
|---|---|---:|---:|
| 1 | `565 passed, 7 skipped, 2 warnings in 2.48s` | 0 | 0 bytes |
| 2 | `565 passed, 7 skipped, 2 warnings in 2.47s` | 0 | 0 bytes |

Both transcripts reach `100%`. The only warnings are known `jsonschema.RefResolver` deprecation warnings. No failed test, collection error, fixture/setup error, traceback, `PermissionError`, or `WinError 5` marker appears.

The two runs have separate timestamps, transcripts, exit-code records, and fresh invocations with the same revision, Python/pytest versions, and native non-admin context. The probe records `create=true`, `read=true`, `list=1`, `delete=true`. Normal summaries, exit code 0, and empty stderr support successful session completion.

## 8. Evidence-Quality Observations

1. `native-environment.json` does not preserve a separate raw native-time `git status --short`. Revision binding, the command-package status guard, and fresh current reconstruction support no tracked drift, but the native-time status transcript is not independently replayable from a saved field.
2. The command package does not emit a separately named `pytest_sessionfinish` marker or post-run temp inventory. Session completion is supported by normal summaries, exit code 0, empty stderr, progress completion, and absence of failure markers.

Neither observation is a qualification invalidator, and neither indicates a product/test defect or permission problem.

## 9. Context A versus Context B

Context A remains unqualified: its governed pytest lifecycle repeatedly produced `445 passed / 6 skipped / 121 errors` with `WinError 5` during temporary-directory setup/session finish. Those runs are environment-affected and are not formal regression results.

Context B produced the complete `572 collected / 565 passed / 7 skipped / 2 warnings` baseline twice, with exit code 0 and no `WinError 5`. No product or test defect is identified by either record.

## 10. Qualified Context Decision

**Context B is Qualified for ET-091 native Windows regression-validation evidence.** It satisfies native non-admin execution, runtime parity, exact revision binding, no hidden selection, external temp compatibility, two complete repeatable regressions, normal summaries, exit code 0, empty stderr, and no setup/product/permission failure.

Qualification confidence is **high**, subject to the two evidence-quality observations above.

## 11. Formal Validation and Release Boundary

Context B may be used as the formal validation context for a future separately authorized regression-validation execution. ET-091 does not qualify build, packaging, security scan, checksum publication, or release/publication context; this review makes no finding that those contexts are qualified.

A fresh release-preparation retry is **eligible for a separate authorization decision**, not automatically authorized. Any retry must freshly derive candidate identity rather than retroactively continue ET-083 or reuse stopped ET-086 state. The recommended future identity is **C3**, subject to that future Work Order's own derivation and authorization.

ET-083 remains Aborted/quarantined historical evidence. ET-086 remains Stopped. C2 remains diagnostic-only. IR-143 remains a non-blocking append-only reconciliation item and is not fabricated here.

## 12. Governance and Authorization Leakage

RB-4, RB-9, RB-10, and RB-11 remain Standing. REQ-12214 remains `implemented (engineering-complete), release-unverified`. RR-005 is not created. The published-checksum/readiness/authorization/publication circularity remains unresolved.

No authorization leakage was found. ET-091 and this review do not discharge blockers, promote REQ-12214 to release-verified, create C3, build, package, scan, publish checksums, create Release Notes/Declaration/E-chain, create RR-005, tag, push, publish a GitHub Release, or grant release authorization.

## 13. Ranked Findings

| Rank | Finding | Disposition |
|---|---|---|
| B-1 | Context B produces two clean full regressions at the authorized revision. | Qualification criterion satisfied |
| B-2 | Context A's 121 `WinError 5` errors are environment/setup evidence, not product failures. | Historical boundary preserved |
| O-1 | Native-time raw `git status --short` is not separately saved. | Non-blocking evidence-quality observation |
| O-2 | No explicit post-run session-finish marker or temp inventory is saved. | Non-blocking evidence-quality observation |
| O-3 | ET-091 evidence is currently untracked pending artifact commit. | Normal review-artifact state; no release claim |

## 14. Final Decision

**Approved with Observation.** ET-091's native non-admin Windows evidence is materially authentic, revision-bound, complete enough to establish two repeatable clean full regressions, and sufficient to qualify Context B for future regression validation. The two evidence-packaging observations should be corrected or explicitly carried forward in any subsequent package, but do not invalidate this qualification.

## 15. Review Artifact and Exact Recommended Next Work Order

This file is the sole IR-148 review artifact. It makes no product, test, ACL, Python, pytest, dependency, build, scan, checksum, release-note, declaration, blocker/requirement, tag, push, publication, or release-authorization change.

> **ET-092 — Fresh Release-Preparation Retry in Qualified Native Validation Context (C3)**

ET-092 must be separately authorized, freshly derive candidate identity, capture native-time `git status --short`, preserve explicit post-run temp/session-finish evidence, run a standalone full regression in Context B, and stop before any release action unless its own Work Order and subsequent review authorize the next boundary. It must not retroactively continue ET-083 or ET-086.

## Traceability

ET-091; IR-147; ET-090; IR-146; ET-089; IR-145; ET-088; ET-087; IR-144; ET-086; ET-085; IR-142; ET-084; IR-141; ET-083; IR-140; RR-004; ADR-0012 D12; RCR-007; REQ-12214; RB-4; RB-9; RB-10; RB-11; IR-143 missing-artifact finding.
