# ET-106 ET-105 Pre-Observation Git-Baseline Corrective Sub-Cycle — Work Order

| Field | Value |
|---|---|
| Date | 2026-08-14 |
| Predecessor | ET-105 Attempt 4, classified `PRE_OBSERVATION_BASELINE_GATE_FAILURE` |
| Status | Completed corrective implementation; Human Context B Attempt 5 not authorized by this record |

## Objective and authority

Correct only the ET-105 helper's pre-observation Git baseline runner. This Work Order authorizes source inspection, static validation, and the separate pre-observation diagnostic. It does not authorize ET-105 observation, Python Install Manager, Tcl/Tk, network activity, configuration mutation, evidence-directory creation, staging, commit, push, tag, or release.

## Required correction

Before any Git child starts, canonicalize and verify the helper's fixed expected repository directory. Set that directory explicitly on every Git `ProcessStartInfo.WorkingDirectory`; then run the fixed allowlisted command vector and compare Git's canonical-derived root to the expected canonical root. On child failure, retain command name, full executable, exact arguments, working directory, exit code, stdout, stderr, exception type, and exception message in the thrown failure telemetry.

## Regression boundary

The diagnostic must prove the successful fixed-vector path and a real nonzero Git child exit from `%SystemRoot%`, without creating ET-105 evidence or invoking any ET-105 observation. It must retain UTF-8 decoding, concurrent stdout/stderr reads, explicit exit code, scalar executable resolution, and state persistence.

## Success criteria

PowerShell parsing succeeds; the diagnostic completes with no outbound request, no observation command, and no evidence directory; the nonzero-exit record includes all required telemetry; both scripts remain UTF-8 with BOM; and `git diff --check` passes.
