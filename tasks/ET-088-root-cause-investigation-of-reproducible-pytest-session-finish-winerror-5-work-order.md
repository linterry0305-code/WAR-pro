# ET-088 — Root-Cause Investigation of Reproducible Pytest Session-Finish WinError 5 on Windows (Work Order)

| Field | Value |
|---|---|
| Date | 2026-08-12 |
| Authorized baseline | `main` at `7b89462c61d1ca78db3735922b8b4915b87dcf8b` |
| Authorization basis | IR-144 rejected a clean/non-reproduction conclusion after two valid `C:\tmp` reproductions. |
| Scope | Diagnostic-only root-cause isolation with raw evidence capture. |

## Objective

Identify, or boundedly classify, the reproducible pytest session-finish `PermissionError: [WinError 5]` without changing the environment or product. Investigate `C:\tmp` plus two fresh repository-external controls and preserve the distinction between test outcome and session-finish/filesystem outcome.

## Authorized evidence acquisition

- Fresh repository, Git, Windows, Python 3.14, pytest 9.1.1, and `wheelhouse/` reconstruction.
- New unique basetemp paths only; create/read/write/list/delete preflights.
- Controlled pytest executions subject to the stopping discipline in this document.
- Read-only directory metadata, owner, DACL, inheritance, integrity, effective-access, reparse-point, symlink, process, and handle evidence where available.
- Read-only inspection of installed pytest source and diagnostic-only instrumentation outside repository product/tests, with all commands and output retained under `evidence/et-088/`.

## Prohibited actions

This Work Order does not authorize ACL remediation or mutation (`icacls /grant`, `icacls /reset`, `takeown`, ownership transfer, inherited-ACL rewrite, or security-descriptor mutation); pytest patching; product/test/configuration/dependency/version changes; antivirus disabling; release-preparation retry; build; ZIP; scan; checksum release evidence; Release Notes; Declaration; E-chain; RR-005; RB/REQ disposition; tag; push; publication; GitHub Release; or release authorization.

## Reproduction discipline

Use fresh unique paths. Path A is `C:\tmp`; Path B is `%LOCALAPPDATA%\Temp` only if the expanded path is distinct from A; Path C must be a separately derived neutral external root. Record preflight first. A failed preflight is evidence, but no pytest execution from that path may be represented as a valid control. Stop repeated pytest executions once a path's result is sufficiently determined; do not run for volume.

## Stop conditions

Stop and report the required next authorization if investigation would require ACL or ownership mutation, product/test change, pytest patch, antivirus disablement, or release build. Preserve inaccessible paths and record the denial rather than bypassing it.

## Completion criteria

Create an append-only Execution Record with hypotheses, matrix, exact commands, raw-evidence references, observations, eliminated and remaining causes, confidence, stop decisions, blockers, and a recommended next Work Order. End as **Completed — Organization-Independent Review Pending** even if the root cause remains unresolved. Commit only Work Order, Execution Record, and ET-088 evidence; do not push.

## Traceability

IR-144; ET-087 commit identities; ET-086; ET-085; IR-142; IR-137; RB-4; RB-9; RB-10; RB-11; REQ-12214; RR-002; RR-003; RR-004.
