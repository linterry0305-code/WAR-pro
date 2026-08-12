# ET-087 — Controlled Reproduction of the ET-086 Pytest Session-Finish Access-Denial Stop Condition from C2 (Execution Record)

| Field | Value |
|---|---|
| Work Order | `tasks/ET-087-controlled-reproduction-of-et-086-pytest-session-finish-access-denial-work-order.md` |
| Date | 2026-08-12 |
| Diagnostic source | C2 `32375d8c2019523c90621f8af3ff6f685e3d5ef7` (tree `8f00f3eb5a9a57207a1bf80409e45ee5c5a837ef`) |
| Status | **ET-087 Completed — Organization-Independent Review Pending** |

## 1. Fresh preflight

`evidence/et-087/preflight.json` records the pre-execution facts: repository `main` at `d4e52a188793b08da507893916803b425bbede24`, `origin/main` at `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`, C2 exactly `32375d8c2019523c90621f8af3ff6f685e3d5ef7`, Python `3.14.2`, pytest `9.1.1`, one normal worktree, tags only `v0.1.0` and `v0.2.0`, and no tracked drift. `wheelhouse/` remained the pre-existing untracked entry and was not read, modified, staged, or removed.

ET-086 Work Order / Stop Record, ET-085 / IR-142, and the C2 object were freshly read. No repository `tasks/IR-143*` artifact exists; that absence is recorded in preflight and in this Work Order. The active Product Owner authorization, rather than an unverified local IR-143 document, is the authority for ET-087.

A clean detached temporary worktree was created at exact C2 for the four runs, then removed after the runs. No C2 object, source, product, test, pytest configuration, ACL, tag, or remote state was changed.

## 2. Fixed matrix and raw evidence

The pre-committed Work Order defined exactly four fresh repository-external bases: A1/A2 under `C:\tmp`, B1/B2 under the expanded user Temp parent (`C:\Users\林豐穎\AppData\Local`). All four pre-run probe records show a fresh target and successful create/read/write/list/delete probe. Each record contains a safely readable parent ACL/owner/inheritance summary. No ACL or ownership operation occurred.

Each run's exact command, timestamps, exit code, target, post-run filesystem state, and one normal removal attempt are in `evidence/et-087/<run>-post.json`; its pre-run facts are in `<run>-pre.json`. Raw unedited pytest stdout and stderr are separately retained as `<run>-pytest.stdout.txt` and `<run>-pytest.stderr.txt`.

| Run | Class | Exit | Raw summary | Test execution result | Environment/session-finish result |
|---|---|---:|---|---|---|
| A1 | `C:\tmp` | 0 | 565 passed, 7 skipped, 2 warnings | PASS | residual but accessible |
| A2 | `C:\tmp` | 0 | 565 passed, 7 skipped, 2 warnings | PASS | residual but accessible |
| B1 | user Temp | 0 | 565 passed, 7 skipped, 2 warnings | PASS | residual but accessible |
| B2 | user Temp | 0 | 565 passed, 7 skipped, 2 warnings | PASS | residual but accessible |

All four raw stderr files are empty. None of the eight raw output files contains `PermissionError`, `WinError 5`, or a traceback. The only warnings are the two existing `jsonschema.RefResolver` deprecation warnings recorded in the raw stdout.

Every post-run target was enumerable, with 121 retained pytest temporary items, and each single standard `Remove-Item -Recurse -Force` observation succeeded. This removal was performed only after the test process had exited and the post-run evidence had been recorded; no retry, ACL alteration, ownership alteration, or alternative cleanup technique was used.

## 3. Interpretation and classification

1. **ET-086 WinError 5 reproducibility:** not reproduced in 0/4 runs.
2. **Frequency and path pattern:** 0/2 in Path A and 0/2 in Path B; no path pattern is established.
3. **C:\tmp-only finding:** not supported. C:\tmp completed both runs cleanly apart from normal explicit-basetemp retention.
4. **User Temp finding:** not reproduced there either.
5. **Summary versus session-finish:** the classifications are separable. These four runs have normal summaries and no session-finish failure; ET-086's record describes a session-finish failure with no valid summary. Progress markers alone were not used for any classification.
6. **Product defect:** none evidenced.
7. **Test defect:** none evidenced.
8. **Windows ACL attribution:** insufficient evidence. Both classes passed probes, were enumerable after pytest, and were removable without ACL action.
9. **pytest cleanup attribution:** insufficient evidence of a pytest defect. pytest 9.1.1's session-finish dead-symlink cleanup is the code path ET-086 documented, but it does not establish why that earlier directory access was denied. The retained explicit bases in this matrix are normal/accessible residuals, not cleanup failures.
10. **Path-state / intermittent external-process interference:** this remains a possible but unproven explanation. The two clean C:\tmp and two clean user-Temp runs supply no direct evidence identifying an external process or transient path state.
11. **Root-cause Work Order:** none is justified or authorized from this non-reproduction alone. An organization-independent review must first assess whether more narrowly targeted collection is warranted.
12. **ACL remediation:** remains prohibited; no independent evidence warrants it.
13. **ET-086 / C2 governance:** unchanged. ET-086 remains Stopped; C2 remains a diagnostic candidate source identity only, not a regression-approved, build, or release candidate.

## 4. Boundaries and next action

No build, package, scan, checksum, Release Notes, Declaration, E2, RR-005, RB/REQ disposition, tag, push, GitHub Release, publication, or release authorization occurred.

The next minimal lawful governance action is **IR-144 — Organization-Independent Review of ET-087 Controlled Reproduction of the ET-086 Pytest Session-Finish Access-Denial Stop Condition**. It must decide whether these evidence limits warrant a narrower future root-cause Work Order; ET-087 neither creates nor executes one.

## Traceability

ET-085; IR-142; ET-086 Work Order and Stop Record; C2 `32375d8c2019523c90621f8af3ff6f685e3d5ef7`; ET-087 raw evidence under `evidence/et-087/`.
