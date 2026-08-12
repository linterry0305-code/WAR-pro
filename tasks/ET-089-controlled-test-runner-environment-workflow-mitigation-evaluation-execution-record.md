# ET-089 — Controlled Test-Runner Environment/Workflow Mitigation Evaluation (Execution Record)

| Field | Value |
|---|---|
| Work Order | `tasks/ET-089-controlled-test-runner-environment-workflow-mitigation-evaluation-work-order.md` |
| Date | 2026-08-12 |
| Status | **Completed — No acceptable mitigation identified; Organization-Independent Review Pending** |
| Runtime | Python 3.14.2; pytest 9.1.1; Windows restricted execution context |
| Repository | `main`, HEAD `c1fd5bb`; pre-existing untracked `wheelhouse/` untouched |

## 1. Authorization and boundaries

This execution evaluated only invocation/environment choices. No ACL, owner, inheritance, pytest, Python, site-packages, product, test, configuration, dependency, packaging, release, tag, push, or publication change was made. The inaccessible fresh directories were preserved; no cleanup workaround was attempted.

## 2. Raw evidence

Complete command output is retained outside the repository at:

`C:\Users\林豐穎\.codex\visualizations\2026\08\12\019ff459-83b8-7071-91eb-83269fa3021a\et-089-evidence\`

Subdirectories are `baseline`, `candidate-a`, and `candidate-b`. Each contains `metadata.txt` and `combined.txt`. Candidate A's explicit basetemp and Candidate B's default pytest root contain inaccessible residual directories; this is part of the evidence and was not mutated.

## 3. Controlled validation matrix

| Run | Invocation/environment | Result | Temp/session-finish disposition |
|---|---|---|---|
| Baseline | `.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider` with `TEMP/TMP=C:\tmp` | `445 passed, 6 skipped, 2 warnings, 121 errors`; exit 1 | `tmp_path` setup failed while enumerating `C:\tmp\pytest-of-林豐穎`; `WinError 5` |
| Candidate A | Same command with fresh external `--basetemp` | Test progress reached 100%; no valid terminal summary; exit 1 | pytest session finish failed in `cleanup_dead_symlinks -> Path.iterdir -> os.scandir`; explicit base remained inaccessible |
| Candidate B | Fresh external `TEMP/TMP`, no explicit `--basetemp` | `445 passed, 6 skipped, 2 warnings, 121 errors`; exit 1 | default pytest root under the external temp root was still inaccessible during `tmp_path` setup; `WinError 5` |

The `445 passed` count is not a product regression baseline. In both full runs, the errors are environment/setup failures tied to pytest temporary-directory access.

## 4. Candidate assessment

### Candidate A — Rejected

Repository-external placement does not avoid Python 3.14's Windows `mkdir(mode=0o700)` behavior. The explicit base is created, tests make progress, and pytest then cannot enumerate the base during session finish. It fails criteria for clean session finish, complete summary, and reproducible release evidence.

### Candidate B — Rejected

Changing only `TEMP`/`TMP` changes the root location but does not change the restricted execution interaction with pytest's default temporary-directory lifecycle. The fresh external root reaches the same `WinError 5` during `tmp_path` setup. It fails complete regression, clean session finish, and trustworthy summary criteria.

### Candidate C — Not executable here

No alternate execution identity/context with access to Python-created mode-0700 directories was available without expanding scope or changing the environment. This remains the only materially distinct next investigation, requiring separate authorization and independent review.

## 5. Root-cause disposition

IR-145's finding remains supported: the failure is an execution-environment incompatibility involving Python 3.14 Windows restricted-DACL semantics and pytest 9.1.1 temporary-directory lifecycle. It is not evidence of a product assertion defect or repository test-logic defect. The two attempted location strategies do not remediate the cause.

## 6. Stop decision and release boundary

**Stop.** The evaluated candidates are not acceptable, and further progress would require an alternate execution context or a prohibited toolchain/environment change. No ACL mutation, pytest/Python change, product/test change, or release-preparation retry is authorized by this record.

Release-preparation retry is **not eligible**. RB-4, RB-9, RB-10, and RB-11 remain Standing; REQ-12214 remains `implemented (engineering-complete), release-unverified`; RR-005 must not be created. IR-143 remains a separate non-blocking append-only reconciliation item.

## 7. Final decision

**No acceptable mitigation identified.** Candidate A and Candidate B are both reproducible failures. Confidence is high that changing only the temp location is insufficient; confidence is not claimed for an untested alternate execution identity. A future Work Order may evaluate Candidate C in a separately authorized, non-mutating context and must preserve the same raw-evidence and session-finish criteria.

## 8. Git integrity

The pre-existing untracked `wheelhouse/` directory was not read, altered, staged, or committed. No release files, tags, remote refs, or publication state were changed. Final status and whitespace checks are recorded after this record is written.

## Traceability

ET-088; IR-145; ET-087; IR-144; ET-086; ET-085; IR-142; IR-137; RR-004; ADR-0012 D12; RCR-007; REQ-12214; RB-4; RB-9; RB-10; RB-11.
