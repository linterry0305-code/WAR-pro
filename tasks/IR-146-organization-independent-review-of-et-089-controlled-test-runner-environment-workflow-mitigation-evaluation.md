# IR-146 — Organization-Independent Review of ET-089 Controlled Test-Runner Environment/Workflow Mitigation Evaluation

| Field | Value |
|---|---|
| Review ID | IR-146 |
| Date | 2026-08-12 |
| Reviewed work | ET-089 Work Order, Execution Record, and raw evidence index |
| Decision | **Approved with Observation** |
| Scope | Independent evidence and governance review only; no remediation or release action |

## 1. Independence Gate

| Gate question | Result |
|---|---|
| Authored ET-089 Work Order or Execution Record? | No. |
| Executed Candidate A or Candidate B? | No. |
| Selected their paths or captured their raw output? | No. |
| Participated in ET-089's conclusion or commit? | No. |
| Is there known authoring/execution transcript continuity impairing judgment? | No known continuity. |
| Was an independent judgment made from fresh reconstruction and raw evidence? | Yes. |

**Gate result: Passed.** ET-089's prose was treated as a claim to verify, not as conclusive evidence.

## 2. Repository Baseline

| Check | Observed value |
|---|---|
| Repository / branch | `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill` / `main` |
| HEAD / parent / subject | `d547c91a5358f83f3e2101dac83df2cad4c007d4` / `c1fd5bb58cbdfd46eb630784fd024465e57fa284` / `docs(et-089): evaluate non-destructive pytest temp mitigation` |
| `origin/main` relationship | 116 commits ahead, 0 behind |
| Worktrees | One normal worktree |
| Local tags | `v0.1.0`, `v0.2.0`; no `v0.3.0` tag |
| Status | Pre-existing untracked `wheelhouse/` only; no staged or tracked unstaged diff before IR-146 |
| `git diff --check` | Clean |

`wheelhouse/` was not read, changed, staged, or committed.

## 3. Environment Reconstruction

The current `.venv` reports Python 3.14.2 and pytest 9.1.1. The current process environment reports `TEMP=C:\tmp` and `TMP=C:\tmp`, matching ET-089's baseline. No toolchain or environment setting was changed for this review.

## 4. ET-089 Work Order and Execution Record

Both ET-089 artifacts exist in the committed tree at `d547c91`. The Work Order limits the scope to invocation/environment choices and explicitly prohibits ACL/security-descriptor mutation, pytest/Python changes, site-packages changes, product/test/configuration changes, release work, and GitHub operations. The Execution Record reports Candidate A and Candidate B as rejected, Candidate C as unavailable, and release-preparation retry as ineligible. These boundaries are consistent with the authorized review request.

## 5. Raw Evidence Integrity

The raw evidence index exists at `evidence/et-089/raw-command-transcript.md` and points to the complete external evidence directory:

`C:\Users\林豐穎\.codex\visualizations\2026\08\12\019ff459-83b8-7071-91eb-83269fa3021a\et-089-evidence\`

The external directory contains metadata and combined stdout/stderr for baseline, Candidate A, and Candidate B. The metadata records exact commands, environment values where applicable, timestamps, and exit codes. The combined outputs retain the traceback and failing paths. The inaccessible residual directories were preserved rather than force-cleaned, which is appropriate for this evidence class.

**Finding:** Raw evidence is materially intact and auditable. **Disposition: Approved.**

## 6. Expected Regression Baseline

The latest valid comparable repository regression evidence is `572 collected = 565 passed + 7 skipped`, with 2 pre-existing warnings. This is supported by prior valid ET/IR evidence, including ET-087's valid controls. It is the expected regression baseline for the unchanged product/test tree at the ET-089 parent state.

ET-089's `445 passed, 6 skipped, 2 warnings, 121 errors` is not a regression baseline. It is an invalid full-regression result because pytest temporary-path setup failed for 121 tests. This is a documentation clarification, not a technical defect in ET-089's conclusion.

## 7. Candidate A Review

Candidate A is the exact repository-external explicit `--basetemp` strategy. Its metadata records:

```text
.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider --basetemp <fresh external base>
EXIT_CODE=1
```

The output shows test progress reaching 100%, followed by `pytest_sessionfinish` calling `cleanup_dead_symlinks`, then `Path.iterdir`, `os.scandir`, and `PermissionError: [WinError 5]`. The base remained present but inaccessible after the run.

**Finding:** Candidate A reproduces the known failure phase and does not provide a valid terminal pytest summary or clean session finish. It is a negative control, not a mitigation. **Disposition: Approved rejection.**

## 8. Candidate B Review

Candidate B changes only `TEMP` and `TMP` to a fresh repository-external root and does not pass explicit `--basetemp`. The metadata records both variables and exit code 1. The output identifies the actual default pytest root under that external location and shows the failure while `tmp_path` initializes its numbered directory:

```text
445 passed, 6 skipped, 2 warnings, 121 errors
PermissionError: [WinError 5]
```

The relevant operation is pytest's temporary-root enumeration through `os.scandir`, before the affected test body executes. The result is therefore a fixture/setup environment error, not 121 assertion failures.

**Finding:** Candidate B does not remediate the restricted execution interaction; changing location alone is insufficient. **Disposition: Approved rejection.**

## 9. Classification of the 121 Errors

The raw traceback places the errors in pytest fixture setup through `tmp_path`, specifically `TempPathFactory.getbasetemp()` → `make_numbered_dir_with_cleanup()` → `find_prefixed()` → `os.scandir()`. The affected tests do not reach their product assertions or normal test bodies. The evidence does not establish 121 product defects, 121 repository-test defects, or 121 assertion failures.

The count is consistent with an execution-environment failure fan-out: tests that require pytest temporary paths fail during setup, while tests that do not require them can pass. This interpretation is directly supported by the traceback and exact failing paths.

## 10. Product and Test Defect Boundary

No product assertion defect is established. No repository test-logic defect is established. The evidence supports a pytest temporary-directory setup/session-finish incompatibility in the restricted Windows execution context. The 445 passing tests are not sufficient to certify a product regression result because the run exits with 121 setup errors.

## 11. Compatibility with IR-145 Root Cause

Candidate A is fully compatible with IR-145: the explicit base is repository-external, yet pytest still creates or handles a Python 3.14 Windows restricted directory that the current execution context cannot enumerate; the failure appears at session finish.

Candidate B is also compatible with IR-145: changing `TEMP`/`TMP` changes the parent location but leaves pytest's default temporary-directory lifecycle and the same restricted access interaction in place. The failure moves to the new external root and occurs during pytest temp setup.

No new evidence contradicts IR-145's supported chain:

```text
pytest temp lifecycle
  -> Python 3.14 Windows restricted directory semantics
  -> current execution context cannot enumerate the directory
  -> pytest temporary-path setup or session-finish cleanup
  -> PermissionError (WinError 5)
```

The lower-level broker/token implementation remains unclaimed beyond the observable behavior.

## 12. No-Acceptable-Mitigation Judgment

Within ET-089's authorized non-destructive invocation/environment scope:

1. Candidate A fails deterministically at session finish.
2. Candidate B fails deterministically during temporary-path setup.
3. Candidate C—an already available qualified execution context—was not available.

Therefore **No acceptable mitigation identified** is supported. The decision is not that no mitigation can ever exist; it is that no evaluated, authorized, non-mutating option produced a complete, clean, auditable pytest result in this session.

## 13. ACL and Environment-Remediation Boundary

The review confirms that ACL/security semantics are causally involved, but does not authorize or recommend mutating them. `icacls`, `takeown`, ownership changes, inheritance rewrites, security-descriptor edits, ACL bypasses, pytest/Python patches, and product/test changes remain outside scope.

An environment remediation is still needed before a release-quality regression can be claimed. It must be implemented as a separately authorized validation-environment decision, not inferred from this review.

## 14. Environment Remediation Options

| Option | Review disposition |
|---|---|
| ACL/security-descriptor remediation | Out of scope and prohibited by ET-089; not recommended by this review. |
| Qualified sandbox execution identity/context | Technically relevant; not available in this session; suitable for a separately authorized Candidate C evaluation. |
| Separate release-validation host/context | Technically relevant if it preserves the governed repository and test procedure; requires explicit authorization and provenance capture. |
| Python/pytest version strategy | Not evaluated; requires a separate controlled work order and must not be adopted by implication. |
| Test wrapper/environment-only strategy | Candidate A/B show that location-only changes are insufficient; a wrapper is relevant only if it selects a genuinely qualified execution context without mutating the repository or ACLs. |
| Minimal invasive workaround | No acceptable option was demonstrated; do not document a workaround as selected. |

## 15. Release-Preparation Eligibility

ET-089 does not qualify a fresh release-preparation retry. A complete regression result has not been obtained, Candidate C has not been independently evaluated, and the current environment still produces invalid setup/session-finish results. No evidence permits treating the 445 passing tests as release validation.

**Disposition: Release-preparation retry not eligible.**

## 16. C2 / ET-086 Status

ET-086 remains **Stopped — regression environment stop condition triggered**. C2 remains a diagnostic source identity only and is not a release candidate. IR-146 does not retroactively complete or reopen ET-086.

## 17. IR-143 Missing Artifact

IR-143 remains physically absent and is still a non-blocking append-only governance reconciliation item. This review does not recreate it retroactively and does not treat its absence as evidence against ET-089's technical result.

## 18. RB / REQ / RR Impact

RB-4, RB-9, RB-10, and RB-11 remain Standing. REQ-12214 remains `implemented (engineering-complete), release-unverified`. RR-002, RR-003, and RR-004 remain historical. RR-005 must not be created. ET-089 and IR-146 do not discharge, narrow, waive, or reinterpret any Release Blocker or Requirement.

## 19. Ranked Findings

| Rank | Finding | Disposition |
|---|---|---|
| B-1 | No tested non-destructive location strategy produced a clean complete pytest result. | Blocking environment/workflow condition |
| B-2 | The 121 errors are pytest temp/setup environment errors, not established product/test assertion failures. | Approved finding |
| B-3 | A release retry cannot use progress markers or partial pass counts as regression evidence. | Blocking evidence-quality condition |
| O-1 | ET-089's use of “baseline” should be clarified: 445/6/2/121 is an invalid environment run; expected valid baseline is 565/7/2, 572 collected. | Non-blocking documentation observation |
| O-2 | The precise sandbox broker/token mechanism remains only partially observable. | Non-blocking observation |
| O-3 | IR-143 remains physically absent. | Non-blocking reconciliation item |

## 20. Final Decision

**Approved with Observation.** ET-089's raw evidence, Candidate A rejection, Candidate B rejection, 121-error classification, compatibility with IR-145, no-acceptable-mitigation judgment, and release-preparation block are independently supported. The only correction required is interpretive wording: `445 passed, 6 skipped, 2 warnings, 121 errors` must not be called the expected regression baseline; it is an invalid environment-affected run. The expected valid baseline is 572 collected / 565 passed / 7 skipped / 2 warnings.

## 21. Review Artifact and Recommended Next Work Order

This file is the sole new IR-146 artifact. It makes no ACL, source, product, test, pytest, Python, build, scan, checksum, Release Notes, Declaration, RR-005, RB/REQ disposition, tag, push, publication, or release-authorization change.

Recommended next Work Order:

> **ET-090 — Qualified Execution-Context Evaluation for Python 3.14 / Pytest Temporary-Directory Compatibility**

ET-090 should evaluate Candidate C only: a pre-existing, authorized execution identity/context that can create and enumerate Python-created restricted directories, followed by the governed full regression command. It must capture identity/context provenance, fresh external paths, exact commands, complete counts, session-finish status, and post-run accessibility. It must stop before ACL mutation, toolchain changes, product/test changes, or release-preparation actions, and require a new organization-independent review before any release retry.

## Traceability

ET-089; ET-088; IR-145; ET-087; IR-144; ET-085; IR-142; ET-086; IR-143 missing-artifact finding; IR-137; RR-004; ADR-0012 D12; RCR-007; REQ-12214; RB-4; RB-9; RB-10; RB-11.
