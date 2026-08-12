# IR-145 — Organization-Independent Review of ET-088 Python 3.14 / Pytest Explicit-Basetemp DACL Root-Cause Investigation

| Field | Value |
|---|---|
| Document ID | IR-145 |
| Date | 2026-08-12 |
| Reviews | ET-088 Work Order, Execution Record, and raw diagnostic evidence |
| Decision | **Approved with Observation** |
| Scope | Independent technical/evidence review only; no remediation, ACL mutation, product/test change, or release action. |

## 1. Organization-Independence Gate

| Gate question | Result |
|---|---|
| Participated in ET-088 authoring, execution, path selection, or evidence capture? | No. |
| Read ET-088 substantive content before this independently authorized review? | No. |
| Has ET-088 authoring/execution transcript continuity or other impairment to independent judgment? | No known continuity. |
| Has this review made an independent judgment rather than continuing ET-088's conclusion? | Yes; it reconstructed Git/environment facts, inspected source and raw evidence, and performed fresh controls. |

**Gate result: Passed.** The review does not treat the Execution Record as conclusive by itself.

## 2. Repository Baseline and Git Integrity

| Check | Observed value |
|---|---|
| Repository / branch | `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill` / `main` |
| HEAD / parent / subject | `f24a732cd46980952a5bc98fdbb59730b43cdf10` / `9eae5b1fb221172e0a4c6203b5d571ce09cd5913` / `docs(et-088): record winerror root cause` |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` |
| Ahead / behind | 114 / 0 |
| Worktrees | One normal worktree |
| Local tags | `v0.1.0`, `v0.2.0`; no `v0.3.0` tag |
| Status before IR-145 | No staged or tracked unstaged diff; pre-existing untracked `wheelhouse/` only, untouched |
| `git diff --check` | Clean |

ET-088's Work Order commit is `9eae5b1`; its Execution Record/evidence commit is `f24a732`. ET-087, IR-144, ET-086, ET-085/IR-142, and the missing-IR-143 history were freshly inspected for relationship and status only. `wheelhouse/` was neither read, changed, staged, nor committed.

## 3. ET-088 Raw-Evidence Integrity

`evidence/et-088/raw-command-transcript.md` exists with the corresponding diagnostic probe source. It records environment identity, exact pytest source observations, fresh path identities, timestamps, commands, stdout/stderr outcomes, exit codes, post-run access checks, and the relevant owner/DACL observation. Its claims are internally consistent with the committed ET-088 record and with this review's fresh results.

The evidence is sufficient to reconstruct the material chain. It does **not** give this review authority to alter inaccessible paths, ACLs, owners, pytest, Python, product code, tests, dependencies, or configuration. Failed bases remain preserved.

## 4. Independent Source and Behavior Verification

The installed test runtime is Python 3.14.2 and pytest 9.1.1.

1. Installed pytest 9.1.1 source confirms that an explicit `--basetemp` is removed if present and recreated by `basetemp.mkdir(mode=0o700)`.
2. Its `pytest_sessionfinish` calls `cleanup_dead_symlinks(basetemp)` when the base is a directory.
3. `cleanup_dead_symlinks` iterates the base; in this runtime `Path.iterdir()` calls `os.scandir()`.
4. Python's official 3.14 documentation says Windows specifically handles `os.mkdir(..., 0o700)` by granting access only to the current user and administrators; other modes are ignored. This behavior was introduced in Python 3.13. [Python `os.mkdir` documentation](https://docs.python.org/3.14/library/os.html#os.mkdir). The matching pytest implementation is published in the [pytest 9.1.1 source](https://github.com/pytest-dev/pytest/blob/9.1.1/src/_pytest/tmpdir.py).

These are documented component behaviors. They do not, alone, establish an upstream Python or pytest defect.

## 5. Fresh Controls Performed by This Review

All controls used fresh repository-external paths under the review-only visualizations root. No ACL or ownership mutation was made.

| Control | Result |
|---|---|
| Default `Path.mkdir()` then `os.scandir()` | Creation and enumeration succeeded. |
| `Path.mkdir(mode=0o700)` then `os.scandir()` | Creation succeeded; immediate `PermissionError`, `errno=13`, `winerror=5`. |
| pytest 9.1.1 explicit basetemp without a temp-directory fixture | Passed and removed its base; this was correctly identified as non-probative because pytest never initialized the temporary-path factory. |
| pytest 9.1.1 explicit basetemp with a `tmp_path`-using test | The test showed progress, then session finish raised `PermissionError: [WinError 5]` in `cleanup_dead_symlinks -> Path.iterdir -> os.scandir`; pytest exit code was 1 and the base remained non-enumerable. |

The last command was:

```text
.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider tests\test_desktop_app_resource_locator.py::test_explicit_base_path_overrides_detection --basetemp <fresh review external base>
```

The observed traceback precisely matches the installed pytest source. The product assertion result must not be treated as a normal terminal PASS because pytest terminated during session finish.

## 6. Findings

| Area | Independent finding | Disposition |
|---|---|---|
| Pytest explicit-basetemp behavior | Verified. pytest selects `mkdir(mode=0o700)` for the supplied base and later enumerates it at session finish. | Approved |
| Python 3.14 Windows mode behavior | Verified by documentation and direct control: mode `0o700`, unlike default mode, creates a directory that this restricted execution context cannot enumerate. | Approved |
| DACL causal chain | ET-088's protected-DACL/owner evidence is consistent with the direct control and the documented 0o700 behavior. The protected directory drops normally inherited sandbox access, while the restricted execution context subsequently fails enumeration. | Approved with Observation |
| Exact WinError trigger | Verified: `Path.iterdir()` / `os.scandir()` during pytest `cleanup_dead_symlinks`, not a product assertion. | Approved |
| Create-vs-enumerate distinction | Verified: create can succeed while immediate enumeration is denied. | Approved |
| Path specificity | Rejected as root cause. ET-088 reproduced on `C:\tmp` and a neutral external root; this review reproduced on a third neutral external root. | Approved |
| Direct 0o700 control | Causal, not merely correlational: the default-mode sibling enumerated successfully while the fresh 0o700 sibling immediately failed. | Approved |

### Owner, inheritance, and sandbox observation

ET-088's read-only DACL capture reports an owner-associated protected DACL (`D:P`) with only Owner Rights, SYSTEM, and Administrators ACEs. That is consistent with Python's documented Windows behavior and with the missing inherited `CodexSandboxUsers` access described in the raw evidence. This review's current process-group output did not independently expose a `CodexSandboxUsers` line, so it does not claim a complete broker/token implementation model. The decisive fact is behavioral: the actual restricted execution context can create the 0o700 directory but cannot enumerate it immediately.

## 7. Causality and Classification

**Root cause identified — high confidence.** The complete supported chain is:

```text
pytest explicit --basetemp
  -> Python 3.14 mkdir(mode=0o700)
  -> protected Windows access state incompatible with this restricted execution context
  -> pytest session-finish cleanup_dead_symlinks
  -> Path.iterdir / os.scandir
  -> PermissionError (WinError 5)
```

Confidence is high for the documented behavior, the create-versus-enumerate causal control, the exact pytest failure site, and the environment interaction. Confidence is moderate only for the lower-level identity/broker explanation of why this token lacks usable access despite the directory's owner-oriented DACL; that detail is not required to classify the failure or choose a safe next investigation.

This is **not established as a pytest defect or a Python defect**. It is a documented Python 3.14 Windows security-semantic change interacting incompatibly with the restricted Codex test-execution environment. No evidence supports symlink/reparse-point, external process, antivirus, indexer, delayed handle, product, or repository-test causality.

## 8. Product, Test, and Release Boundaries

No product assertion defect is found. No repository test-logic defect is found. The condition belongs to test-runner temporary-directory creation and its execution environment.

ET-086 remains **Stopped — regression environment stop condition triggered**. C2 remains a diagnostic source identity only; it is not a release candidate. RB-4, RB-9, RB-10, and RB-11 remain Standing; REQ-12214 remains `implemented (engineering-complete), release-unverified`; RR-002/RR-003/RR-004 remain historical; RR-005 must not be created. A release-preparation retry is not eligible until a separately authorized mitigation evaluation has a fresh independent disposition.

IR-143 is still physically absent from the repository/history. This is a non-blocking append-only governance reconciliation requirement, not evidence that ET-088's technical finding is wrong, and must not be backfilled as if it occurred historically.

## 9. Remediation Boundary and Recommendation

No ACL mutation is needed or authorized. This review does not authorize `icacls`, ownership changes, inherited-ACL rewrites, pytest/Python patches, product/test/configuration changes, release work, or version selection.

The preferred minimum mitigation is a **separately authorized environment/workflow evaluation**, first testing the same governed command under a qualified execution context that can enumerate the Python-created 0o700 directory. It should compare only fresh external bases, retain raw output and expanded paths, and independently verify a complete regression result. A runtime/version strategy may be evaluated only as a separate controlled option; it must not be adopted by this review.

Further root-cause investigation is not required before that evaluation. The identity/broker detail may be observed during it, but is not a prerequisite for the supported causal finding.

## 10. Ranked Findings

| Rank | Finding | Disposition |
|---|---|---|
| B-1 | Python 3.14 Windows `0o700` behavior, invoked by pytest explicit basetemp, deterministically creates an unenumerable base in this restricted context and causes session-finish WinError 5. | Blocking environment/workflow condition |
| B-2 | A release retry cannot qualify product regression from progress indicators when pytest ends in session-finish failure. | Blocking evidence-quality condition |
| O-1 | The detailed Codex broker/token implementation is not independently observable from this review context. | Non-blocking; do not overstate it |
| O-2 | IR-143 lacks a physical historical artifact. | Non-blocking reconciliation requirement |

## 11. Final Decision

**Approved with Observation.** ET-088's raw evidence is materially intact; its pytest, Python 3.14 Windows mode, DACL, direct-control, and root-cause conclusions are supported. The observation is that the precise sandbox broker/token mechanism is not fully observable here, so the finding must be stated as a documented-components/environment incompatibility, not as an unproven upstream defect or a complete identity-model claim.

## 12. Review Artifact and Exact Recommended Next Work Order

This file is the sole new IR-145 artifact. It makes no ACL, source, product, test, pytest, Python, build, scan, checksum, Release Notes, Declaration, E-chain, RR-005, RB/REQ, tag, push, publication, or release-authorization change.

> **ET-089 — Controlled Test-Runner Environment/Workflow Mitigation Evaluation for Python 3.14 Pytest Explicit-Basetemp WinError 5**

That Work Order must be separately authorized. It must evaluate only non-mutating test-execution environments/workflows, retain contemporaneous raw evidence and fresh external bases, distinguish test results from session-finish results, stop before any ACL mutation or source/version change, and require a new organization-independent review before any release-preparation retry.

## Traceability

ET-088; IR-144; ET-087; ET-086; ET-085; IR-142; IR-143 missing-artifact finding; RB-4; RB-9; RB-10; RB-11; REQ-12214; RR-002; RR-003; RR-004.
