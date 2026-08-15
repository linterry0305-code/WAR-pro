# ET-105 Attempt 4 Git-Baseline Remediation Amendment

## Formal classification

Attempt 4 is `PRE_OBSERVATION_BASELINE_GATE_FAILURE`. It stopped at `git rev-parse --show-toplevel` before ET-105 observation, Python Install Manager execution, outbound network activity, evidence-directory creation, Candidate A action, or Tcl/Tk action.

## Root-cause status

The absence of explicit child `WorkingDirectory` and failure telemetry is **proven** by the Attempt-4 helper source. The proposition that this omission caused Attempt 4 is **unsupported**: no child working-directory, stdout, stderr, exit code, or exception record survived. It is **strongly supported** as a corrective target by the successful deterministic diagnostic. No network/proxy/DNS root-cause conclusion is supported.

## Amendment

The helper now starts every fixed allowlisted Git baseline child from the pre-verified expected canonical repository directory, then compares Git's returned root canonically. It reports complete child-failure telemetry. The diagnostic has both successful and nonzero-exit regressions and remains pre-observation only.

## Governance disposition

This amendment does not reopen or execute ET-105. It recommends organization-independent review of ET-106 before a separately authorized, human-executed Context B Attempt 5. No release or qualification decision is authorized.
