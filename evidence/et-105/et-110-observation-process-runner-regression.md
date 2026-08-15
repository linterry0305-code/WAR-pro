# ET-110 Observation-Phase Process-Runner Regression

## Reviewed object

`evidence/et-105/run-native-context-b-local-configuration-observation.ps1`, specifically `Invoke-AllowedProcess`, after the ET-110 correction. This regression holds no replica of the function. `evidence/et-105/et-110-observation-process-runner-regression.ps1` requires a UTF-8 BOM on the shipped helper, locates the existing `# --- ET-109 DEFINITIONS END ---` marker, extracts the definition-only prefix, parses it standalone with `[Management.Automation.Language.Parser]::ParseFile`, and dot-sources it — the same fidelity mechanism `et-109-r1-production-path-execution-authority-and-history-audit-regression.ps1` already uses for the baseline-gate functions. `Invoke-AllowedProcess` is part of that definitions prefix, so this regression exercises the shipped, corrected function verbatim, not a description of it.

## Method

The regression builds the real trusted-executable paths and the real process allowlist via the shipped `Get-TrustedObservationExecutablePaths` and `New-ObservationProcessAllowlist`, then calls the shipped `Invoke-AllowedProcess` for each of ET-105's four allowlisted native, read-only, no-network commands — `netsh winhttp show proxy`, `ipconfig /all`, `ipconfig /displaydns`, `sc query bits` — ten times each, forty calls total, all in a single process so that any host-level termination during the run would itself be visible as a non-zero exit code from the enclosing `powershell.exe` invocation.

The harness itself was run as a separate, disposable `powershell.exe -File` child process (not dot-sourced into an interactive session), so that a host-level crash — the exact failure mode under investigation — would be observable as a child-process exit code without risk to the invoking session.

## Result

| Property | Result |
| --- | --- |
| Shipped main helper byte length | 47,452 |
| Shipped main helper file SHA-256 | `91ED69235E748474B778E181B756E4AD225373682FEC81A83F2363B46D325A0E` |
| Definitions-prefix SHA-256 | `1584200ECB510F7444CDD7B8040546B64D8D8E24C0D59B4C7EC3EAA649CE0FF7` |
| Total calls | 40 (4 commands x 10 iterations) |
| Calls with exit code 0 | 40 / 40 |
| Calls with non-empty stdout | 40 / 40 |
| Host-level terminations observed | 0 / 40 |
| Enclosing child-process exit code | 0 |

Per-command stdout lengths were stable across all ten iterations of each command (`netsh winhttp show proxy` = 62 bytes every run; `ipconfig /displaydns` = 14,357 bytes every run), consistent with deterministic, complete stream capture rather than partial or corrupted reads.

## Contrast with the pre-correction pattern

A standalone, disposable harness outside the repository (not committed, not part of ET-105 evidence) reproduced the pre-correction `Invoke-AllowedProcess` wiring — `add_OutputDataReceived` / `add_ErrorDataReceived` raw scriptblock subscription, `BeginOutputReadLine` / `BeginErrorReadLine`, double `WaitForExit()` — against the same four commands, run as isolated child processes so each trial's host survival could be measured independently. Both a guarded variant (inner `try/catch` around each callback body) and an unguarded variant (byte-for-byte fidelity to the shipped pre-correction callback wiring, no inner `try/catch`, matching what was actually shipped) were tested, 5 iterations each, all 4 commands: **40 / 40 trials terminated the hosting `powershell.exe` process with exit code 2**, and in every trial the per-run telemetry file — written immediately before the risk point — never advanced past its initial `"phase": "start"` record, meaning the termination occurred after process registration and before the function's own `catch` block could run. A parallel 20/20 trials of the corrected `ReadToEndAsync` pattern in that same standalone harness completed cleanly with exit code 0 every time. This is independent, non-repository evidence; it is reported here for context and is not part of the committed regression's own executed bytes.

## Safety flags

`outboundNetworkRequestsIntentionallyIssued = false`; `pythonInstallManagerInvoked = false`; `et105MainObservationHelperInvokedAsAnEntryPoint = false` (only its definitions prefix was dot-sourced); `context-b-* evidenceDirectoryCreated = false`; `systemConfigurationChanged = false`; `formalRepositoryModified = false` by this regression's own execution (the corrected bytes it reads were already staged by the ET-110 correction itself, not written by this script).
