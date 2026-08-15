# ET-105 Human Context B Pre-Observation Diagnostic — Static Safety Review

## Reviewed object

`evidence/et-105/run-native-context-b-pre-observation-diagnostic.ps1`. This is a separate console-only diagnostic, not the ET-105 execution helper and not an ET-105 execution record.

## Scope and stop boundary

The diagnostic performs only identity verification; canonical root regression; trusted System32 path derivation; `Get-Command git.exe` candidate enumeration and selected executable resolution; Git baseline inspection; canonical expected/Git-root comparison; retained Manager-log hash verification; and prospective evidence-path construction with a read-only collision test. Each stage is separately wrapped and emits structured success or full exception telemetry. It stops after the first failed stage.

The script contains no `New-Item`, `Set-Content`, file write, ET-105 `context-b-*` directory creation, or ET-105 observation invocation. It has no `netsh`, `ipconfig`, `sc`, BITS service, Appx, Registry/Internet Settings, proxy-environment, hosts, or Manager-config observation. It prints a JSON diagnostic object to the console only.

## GetFullPath instrumentation

Every `GetFullPath` boundary goes through `Invoke-DiagnosticGetFullPath`. Before calling .NET, the wrapper adds a telemetry record containing boundary name plus immediate raw escaped input, .NET type, array status/count, length, CR/LF/quote/NUL/wildcard/invalid-character facts. It then records a completed result or, if thrown, exception telemetry including `FullyQualifiedErrorId`, invocation location fields, and stack trace on that same record. `Emit-DiagnosticEnvelope` is used by every early-failure exit and successful completion; both console JSON envelopes include both `stages` and `getFullPathBoundaries`. The wrapper refuses an array, non-string, or empty input before calling .NET.

## No-network and no-mutation review

The only external process is the selected local `git.exe` for explicitly allowed repository baseline commands. The diagnostic contains no DNS, HTTP, TLS, TCP, BITS, WinHTTP, payload, Python Manager, Python, or endpoint command. It does not mutate Registry, PATH, proxy, DNS, hosts, services, filesystem, Git state, or evidence. It requires native Windows, Windows PowerShell Desktop 5.1, and a normal non-Administrator token before Git execution.

## Compatibility

The script uses Windows PowerShell 5.1-compatible syntax and .NET APIs. Its stage scriptblocks are fixed in the diagnostic source; the script accepts no caller-provided action or command parameters.

Human Context B diagnostic run #3 showed that Windows PowerShell 5.1 rejected diagnostic-only property-expression calls such as `& $gitResolution.selectedPath ...` with `BadExpression`. The Git baseline stage pre-binds `$gitExecutablePath = $gitResolution.SelectedPath` and asserts a non-empty scalar string.

Human Context B diagnostic run #5 proved that Git's raw repository-root stdout bytes are UTF-8 while the affected Windows PowerShell native-command capture decoded them as CP950. All diagnostic Git baseline reads now use the selected resolved full path plus a fixed exact-vector baseline allowlist. `UseShellExecute` is false; stdout/stderr are redirected concurrently with `ReadToEndAsync`; both readers are explicitly UTF-8; and each result carries its exit code. This avoids PowerShell native-command text conversion. The UTF-8 stderr selection is a deterministic policy consistent with the observed Git UTF-8 text stream; the allowed test command emitted an empty stderr stream. No Git command beyond the fixed existing baseline list is available.

Human Context B diagnostic run #4 exposed a separate diagnostic-only state-plumbing defect: dot-sourcing a stage action inside `Invoke-DiagnosticStage` executes assignments in that function's local scope, not in script scope. Stage telemetry returned Git resolution successfully, but script-scope `$gitResolution` remained null for the following stage. `Invoke-DiagnosticStage` now returns an explicit `{ completed, result, exception }` object; each caller checks `completed` and explicitly assigns any cross-stage state from `result`. The script contains a fixed producer/consumer regression that proves caller-bound `System.String` state is read by the next stage without function-scope mutation.

## Source encoding binding

Windows PowerShell 5.1 requires an explicit BOM for deterministic parsing of this script's Chinese repository-path literals. The diagnostic remains **UTF-8 with BOM** (`EF-BB-BF`); after the ET-106 WorkingDirectory and full-child-telemetry correction, its byte length is `22,778` and SHA-256 is `7EF5C51DCFADBFED4F86E3A872CEFCF12A1DAB67F09E4047A90A3FD4B68965F4`. The earlier `20,228`-byte / `EA28607B3EAA1CE6F9B37A11E1FEFB987CE3EEC479C13FBCF6CFB82548C87132` metadata described a predecessor diagnostic version and is superseded here, not silently retained. Before the encoding repair it was valid UTF-8 without a BOM; on this host's ACP 950, the UTF-8 bytes for Chinese path segments decode as mojibake containing `?`, consistent with the Human Context B diagnostic telemetry. This source-encoding discovery localizes the diagnostic regression failure to pre-.NET source parsing, but does not itself prove the exact main-helper Attempt-3 call site.
