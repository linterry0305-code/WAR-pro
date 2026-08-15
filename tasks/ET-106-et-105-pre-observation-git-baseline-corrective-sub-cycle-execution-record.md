# ET-106 ET-105 Pre-Observation Git-Baseline Corrective Sub-Cycle — Execution Record

| Field | Result |
|---|---|
| Date | 2026-08-14 |
| Status | Corrective implementation and diagnostic regression complete |
| Human Context B Attempt 5 | Not executed; not authorized by this record |

## Result

The main helper and diagnostic now set an explicit pre-verified canonical repository `WorkingDirectory` on every allowlisted Git child process. Bootstrap trusts the fixed expected path only to select the child context; Git's `rev-parse --show-toplevel` remains independently canonical-compared afterwards. Nonzero or start/exception failures now surface structured JSON telemetry containing the command, executable, arguments, child directory, exit code, stdout, stderr, exception type, and exception message.

## Validation

Windows PowerShell parsing reported zero errors for both scripts. The diagnostic completed successfully under Windows PowerShell Desktop 5.1.26100.9168 as a non-administrator. It created no evidence directory, executed no ET-105 observation, and intentionally issued no outbound request. Its success path resolved `C:\Program Files\Git\cmd\git.exe`, used the expected repository working directory, and canonical-compared Git's forward-slash root successfully. Its failure-path regression used the existing `git rev-parse --show-toplevel` allowlist entry with `C:\WINDOWS` as the explicit child directory; it returned exit `128` and captured Git stderr.

## Integrity

Main helper: `evidence/et-105/run-native-context-b-local-configuration-observation.ps1`; UTF-8 with BOM; byte size `24,954`; SHA-256 `CF5BD66A1780FB58EBEA362D9805993FB8B7D0D53F6AC534BBBBAB6B86593A41`.

Diagnostic: `evidence/et-105/run-native-context-b-pre-observation-diagnostic.ps1`; UTF-8 with BOM; byte size `22,778`; SHA-256 `7EF5C51DCFADBFED4F86E3A872CEFCF12A1DAB67F09E4047A90A3FD4B68965F4`.

## Disposition

ET-105 Attempt 4 remains a pre-observation helper failure and establishes no network, Candidate A, or Tcl/Tk result. The WorkingDirectory mechanism is strongly supported as a corrective control, but its historical causation is not proven because Attempt 4 recorded no child-process telemetry. Organization-independent review is required before authorizing Human Context B Attempt 5. ET-105, Candidate A, Tcl/Tk, blocker discharge, and release readiness remain unqualified.
