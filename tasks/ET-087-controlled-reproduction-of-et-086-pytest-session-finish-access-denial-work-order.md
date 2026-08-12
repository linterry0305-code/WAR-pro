# ET-087 — Controlled Reproduction of the ET-086 Pytest Session-Finish Access-Denial Stop Condition from C2 (Work Order)

| Field | Value |
|---|---|
| Date | 2026-08-12 |
| Authorization | Product Owner authorization recorded in the active task on 2026-08-12 |
| Diagnostic source identity | C2 `32375d8c2019523c90621f8af3ff6f685e3d5ef7` |
| Scope | Controlled environment reproduction and classification only |

## Objective

Determine whether ET-086's session-finish `PermissionError: [WinError 5] Access is denied` can be reproduced from exact C2, while retaining complete raw stdout/stderr and filesystem evidence for every fixed run.

`IR-143` is cited by the authorization as the preceding independent-review conclusion, but no committed `tasks/IR-143*` artifact exists at authorization preflight. This Work Order relies on the Product Owner's explicit authorization and does not treat the absent local artifact as a released governance record.

## Fixed test matrix

The matrix is fixed before execution. Every row uses a newly created, unique, repository-external `--basetemp`; no base may be reused or rerun.

| Run | Path class | Base parent | Required action after a session-finish access denial |
|---|---|---|---|
| A1 | A | `C:\tmp` | Preserve raw output and filesystem facts; continue to A2, B1, and B2 unless a product assertion, collection, or test error occurs. |
| A2 | A | `C:\tmp` | Same. |
| B1 | B | expanded user Temp directory | Same. |
| B2 | B | expanded user Temp directory | Same. |

Each command is exactly root pytest from a detached worktree at C2, with the repository virtual environment interpreter, `-q`, `-p no:cacheprovider`, and its row's explicit `--basetemp`. Complete combined stdout/stderr, start/end timestamps, exit code, and pre/post filesystem facts are retained under `evidence/et-087/`.

## Required classification

For each row, record independently:

1. **Test execution result:** PASS, assertion failure, collection/test error, or no valid summary.
2. **Environment/session-finish result:** clean, access denied, cleanup failure, residual but accessible, or other.

Progress output is never evidence of passed/skipped totals. A session-finish exception without a normal summary is classified as **no valid summary**.

## Stop conditions and boundaries

If a product assertion failure, collection error, or test error occurs, preserve the evidence and stop further pytest execution. A `PermissionError`/`WinError 5` is preserved and classified; the remaining pre-authorized matrix rows continue. No same-basetemp retry is permitted.

No ACL or ownership change, `icacls`, `takeown`, cleanup workaround, pytest/product/test/config/version/dependency change, build, package, scan, checksum, Release Notes, Declaration, E2, RR-005, RB/REQ disposition, tag, push, GitHub Release, publication, or release authorization is authorized. C2 remains only a diagnostic candidate source identity and must not be amended, rewritten, tagged, or promoted.

## Completion

The Execution Record may state only **ET-087 Completed — Organization-Independent Review Pending**. It must preserve ET-086's stopped status and C2's diagnostic-only governance classification, and recommend but neither create nor execute any later Work Order.

## Traceability

ET-085; IR-142; ET-086; C2 `32375d8c2019523c90621f8af3ff6f685e3d5ef7`; Stop Record `108ef429a7c893600637772e6c3c78a83eb6731c`.
