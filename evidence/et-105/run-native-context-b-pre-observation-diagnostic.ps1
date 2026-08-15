[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [ValidatePattern('^[0-9a-f]{40}$')]
    [string]$ExecutionCommit
)

$ErrorActionPreference = 'Stop'
$expectedRoot = 'C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill'
$executionBindingManifestPath = 'evidence/et-105/execution-binding-manifest.json'
$mainHelperPath = 'evidence/et-105/run-native-context-b-local-configuration-observation.ps1'
$diagnosticHelperPath = 'evidence/et-105/run-native-context-b-pre-observation-diagnostic.ps1'
$allowedGovernanceSuccessorPath = 'tasks/IR-166-organization-independent-review-of-et-108-execution-trust-binding-repair.md'
$expectedLogHash = '432106581BF63116C6535995FB89045865C99BAA944BA6E13F21D9789A56243E'
$getFullPathTelemetry = New-Object System.Collections.Generic.List[object]
$stageTelemetry = New-Object System.Collections.Generic.List[object]

function ConvertTo-EscapedDiagnosticString {
    param([string]$Value)
    return $Value.Replace('\', '\\').Replace("`r", '\r').Replace("`n", '\n').Replace('"', '\"')
}

function Get-DiagnosticStringFacts {
    param([object]$Value)
    $stringValue = [string]$Value
    $invalidCharacters = [IO.Path]::GetInvalidPathChars()
    $dotNetType = '<null>'
    if ($null -ne $Value) { $dotNetType = $Value.GetType().FullName }
    $isArray = $Value -is [array]
    $elementCount = 1
    if ($isArray) { $elementCount = $Value.Count }
    return [pscustomobject]@{
        dotNetType = $dotNetType
        isArray = $isArray
        elementCount = $elementCount
        length = $stringValue.Length
        escapedValue = ConvertTo-EscapedDiagnosticString -Value $stringValue
        hasCR = $stringValue.Contains("`r")
        hasLF = $stringValue.Contains("`n")
        hasQuote = $stringValue.Contains('"')
        hasNul = $stringValue.IndexOf([char]0) -ge 0
        hasWildcard = $stringValue -match '[\*\?]'
        invalidPathCharacters = (@($stringValue.ToCharArray() | Where-Object { $invalidCharacters -contains $_ }) -join '')
    }
}

function Get-DiagnosticExceptionTelemetry {
    param([System.Management.Automation.ErrorRecord]$ErrorRecord)
    return [pscustomobject]@{
        exceptionType = $ErrorRecord.Exception.GetType().FullName
        exceptionMessage = $ErrorRecord.Exception.Message
        fullyQualifiedErrorId = $ErrorRecord.FullyQualifiedErrorId
        invocationMyCommand = [string]$ErrorRecord.InvocationInfo.MyCommand
        invocationScriptName = $ErrorRecord.InvocationInfo.ScriptName
        invocationScriptLineNumber = $ErrorRecord.InvocationInfo.ScriptLineNumber
        invocationOffsetInLine = $ErrorRecord.InvocationInfo.OffsetInLine
        invocationLine = $ErrorRecord.InvocationInfo.Line
        invocationPositionMessage = $ErrorRecord.InvocationInfo.PositionMessage
        scriptStackTrace = $ErrorRecord.ScriptStackTrace
    }
}

function Invoke-DiagnosticGetFullPath {
    param([string]$BoundaryName, [object]$InputValue)
    $facts = Get-DiagnosticStringFacts -Value $InputValue
    $record = [ordered]@{ boundaryName = $BoundaryName; inputFacts = $facts; completed = $false; result = $null; exception = $null }
    $getFullPathTelemetry.Add([pscustomobject]$record)
    if ($InputValue -is [array] -or -not ($InputValue -is [string]) -or [string]::IsNullOrWhiteSpace($InputValue)) { throw 'DIAGNOSTIC_PATH_GATE_FAILED: GetFullPath input is not a non-empty scalar System.String.' }
    try {
        $result = [IO.Path]::GetFullPath($InputValue)
        $getFullPathTelemetry[$getFullPathTelemetry.Count - 1].completed = $true
        $getFullPathTelemetry[$getFullPathTelemetry.Count - 1].result = $result
        return $result
    } catch {
        $getFullPathTelemetry[$getFullPathTelemetry.Count - 1].exception = Get-DiagnosticExceptionTelemetry -ErrorRecord $_
        throw
    }
}

function Invoke-DiagnosticStage {
    param([string]$StageName, [scriptblock]$Action)
    $started = [DateTime]::UtcNow
    try {
        $result = . $Action
        $stageResult = [pscustomobject]@{ stageName = $StageName; startedUtc = $started.ToString('o'); completed = $true; result = $result; exception = $null }
        $stageTelemetry.Add($stageResult)
        return $stageResult
    } catch {
        $stageResult = [pscustomobject]@{ stageName = $StageName; startedUtc = $started.ToString('o'); completed = $false; result = $null; exception = (Get-DiagnosticExceptionTelemetry -ErrorRecord $_) }
        $stageTelemetry.Add($stageResult)
        return $stageResult
    }
}

function New-GitBaselineProcessAllowlist {
    param([string]$GitExecutablePath)
    return @(
        [pscustomobject]@{ Name = 'git rev-parse --show-toplevel'; Executable = $GitExecutablePath; Arguments = @('rev-parse', '--show-toplevel') },
        [pscustomobject]@{ Name = 'git branch --show-current'; Executable = $GitExecutablePath; Arguments = @('branch', '--show-current') },
        [pscustomobject]@{ Name = 'git rev-parse HEAD'; Executable = $GitExecutablePath; Arguments = @('rev-parse', 'HEAD') },
        [pscustomobject]@{ Name = 'git rev-parse HEAD^'; Executable = $GitExecutablePath; Arguments = @('rev-parse', 'HEAD^') },
        [pscustomobject]@{ Name = 'git rev-parse execution commit'; Executable = $GitExecutablePath; Arguments = @('rev-parse', ($ExecutionCommit + '^{commit}')) },
        [pscustomobject]@{ Name = 'git merge-base --is-ancestor execution-commit HEAD'; Executable = $GitExecutablePath; Arguments = @('merge-base', '--is-ancestor', $ExecutionCommit, 'HEAD') },
        [pscustomobject]@{ Name = 'git show execution binding manifest'; Executable = $GitExecutablePath; Arguments = @('show', ($ExecutionCommit + ':' + $executionBindingManifestPath)) },
        [pscustomobject]@{ Name = 'git rev-parse execution main-helper blob'; Executable = $GitExecutablePath; Arguments = @('rev-parse', ($ExecutionCommit + ':' + $mainHelperPath)) },
        [pscustomobject]@{ Name = 'git rev-parse execution diagnostic-helper blob'; Executable = $GitExecutablePath; Arguments = @('rev-parse', ($ExecutionCommit + ':' + $diagnosticHelperPath)) },
        [pscustomobject]@{ Name = 'git hash-object current main-helper'; Executable = $GitExecutablePath; Arguments = @('hash-object', ('--path=' + $mainHelperPath), $mainHelperPath) },
        [pscustomobject]@{ Name = 'git hash-object current diagnostic-helper'; Executable = $GitExecutablePath; Arguments = @('hash-object', ('--path=' + $diagnosticHelperPath), $diagnosticHelperPath) },
        [pscustomobject]@{ Name = 'git diff --name-only execution-commit HEAD'; Executable = $GitExecutablePath; Arguments = @('diff', '--name-only', ($ExecutionCommit + '..HEAD')) },
        [pscustomobject]@{ Name = 'git log -1 --format=%s'; Executable = $GitExecutablePath; Arguments = @('log', '-1', '--format=%s') },
        [pscustomobject]@{ Name = 'git status --short --branch'; Executable = $GitExecutablePath; Arguments = @('status', '--short', '--branch') },
        [pscustomobject]@{ Name = 'git diff --cached --name-status'; Executable = $GitExecutablePath; Arguments = @('diff', '--cached', '--name-status') },
        [pscustomobject]@{ Name = 'git diff --name-status'; Executable = $GitExecutablePath; Arguments = @('diff', '--name-status') },
        [pscustomobject]@{ Name = 'git diff --check'; Executable = $GitExecutablePath; Arguments = @('diff', '--check') }
    )
}

function Invoke-AllowlistedGitBaselineProcess {
    param([object[]]$Allowlist, [string]$Name, [string]$FilePath, [string[]]$Arguments, [string]$WorkingDirectory)
    $matches = @($Allowlist | Where-Object { $_.Name -ceq $Name })
    if ($matches.Count -ne 1) { throw 'BASELINE_GATE_FAILED: Git command is not allowlisted.' }
    $entry = $matches[0]
    if ($entry.Executable -cne $FilePath -or $entry.Arguments.Count -ne $Arguments.Count) { throw 'BASELINE_GATE_FAILED: Git command is not allowlisted.' }
    for ($index = 0; $index -lt $entry.Arguments.Count; $index++) {
        if ($entry.Arguments[$index] -cne $Arguments[$index]) { throw 'BASELINE_GATE_FAILED: Git command is not allowlisted.' }
    }
    if ([string]::IsNullOrWhiteSpace($WorkingDirectory) -or -not (Test-Path -LiteralPath $WorkingDirectory -PathType Container)) { throw 'BASELINE_GATE_FAILED: Git working directory is invalid.' }
    $process = New-Object System.Diagnostics.Process
    $process.StartInfo.FileName = $entry.Executable
    $process.StartInfo.Arguments = [string]::Join(' ', $entry.Arguments)
    $process.StartInfo.WorkingDirectory = $WorkingDirectory
    $process.StartInfo.UseShellExecute = $false
    $process.StartInfo.RedirectStandardOutput = $true
    $process.StartInfo.RedirectStandardError = $true
    $process.StartInfo.StandardOutputEncoding = [Text.Encoding]::UTF8
    $process.StartInfo.StandardErrorEncoding = [Text.Encoding]::UTF8
    $process.StartInfo.CreateNoWindow = $true
    try {
        if (-not $process.Start()) { return [pscustomobject]@{ name = $entry.Name; filePath = $entry.Executable; arguments = $entry.Arguments; workingDirectory = $WorkingDirectory; exitCode = 1; stdout = ''; stderr = 'Git baseline process did not start.'; exceptionType = $null; exceptionMessage = $null } }
        $stdoutTask = $process.StandardOutput.ReadToEndAsync()
        $stderrTask = $process.StandardError.ReadToEndAsync()
        $process.WaitForExit()
        return [pscustomobject]@{ name = $entry.Name; filePath = $entry.Executable; arguments = $entry.Arguments; workingDirectory = $WorkingDirectory; exitCode = $process.ExitCode; stdout = $stdoutTask.GetAwaiter().GetResult(); stderr = $stderrTask.GetAwaiter().GetResult(); exceptionType = $null; exceptionMessage = $null }
    } catch {
        return [pscustomobject]@{ name = $entry.Name; filePath = $entry.Executable; arguments = $entry.Arguments; workingDirectory = $WorkingDirectory; exitCode = 1; stdout = ''; stderr = ''; exceptionType = $_.Exception.GetType().FullName; exceptionMessage = $_.Exception.Message }
    }
}

function Get-AllowlistedGitBaselineStdout {
    param([object[]]$Allowlist, [string]$Name, [string]$GitExecutablePath, [string[]]$Arguments, [string]$WorkingDirectory)
    $result = Invoke-AllowlistedGitBaselineProcess -Allowlist $Allowlist -Name $Name -FilePath $GitExecutablePath -Arguments $Arguments -WorkingDirectory $WorkingDirectory
    if ($result.exitCode -ne 0) { throw ('BASELINE_GATE_FAILED: Git baseline command failed: ' + ($result | ConvertTo-Json -Compress -Depth 4)) }
    return $result.stdout
}

function Emit-DiagnosticEnvelope {
    param([bool]$Completed)
    [pscustomobject]@{
        diagnostic = 'ET-105 pre-observation diagnostic only'
        completed = $Completed
        outboundNetworkRequestsIntentionallyIssued = $false
        evidenceDirectoryCreated = $false
        et105ObservationCommandsExecuted = $false
        stages = $stageTelemetry
        getFullPathBoundaries = $getFullPathTelemetry
    } | ConvertTo-Json -Depth 12
}

$stateProducer = Invoke-DiagnosticStage -StageName 'state-persistence regression producer' -Action {
    [pscustomobject]@{ value = 'diagnostic-state'; valueType = 'System.String' }
}
if (-not $stateProducer.completed) { Emit-DiagnosticEnvelope -Completed $false; exit 1 }
$stateValue = $stateProducer.result.value
$stateConsumer = Invoke-DiagnosticStage -StageName 'state-persistence regression consumer' -Action {
    if ($stateValue -ne 'diagnostic-state' -or -not ($stateValue -is [string])) { throw 'DIAGNOSTIC_STATE_GATE_FAILED: caller-bound stage value did not persist.' }
    [pscustomobject]@{ value = $stateValue; valueType = $stateValue.GetType().FullName }
}
if (-not $stateConsumer.completed) { Emit-DiagnosticEnvelope -Completed $false; exit 1 }

$identityStage = Invoke-DiagnosticStage -StageName 'identity gate' -Action {
    $isNativeWindows = [Environment]::OSVersion.Platform -eq [PlatformID]::Win32NT
    if (-not $isNativeWindows) { throw 'IDENTITY_GATE_FAILED: native Windows is required.' }
    if ($PSVersionTable.PSEdition -ne 'Desktop') { throw 'IDENTITY_GATE_FAILED: Windows PowerShell Desktop is required.' }
    if ($PSVersionTable.PSVersion.Major -ne 5 -or $PSVersionTable.PSVersion.Minor -ne 1) { throw 'IDENTITY_GATE_FAILED: Windows PowerShell 5.1 is required.' }
    $currentIdentity = [Security.Principal.WindowsIdentity]::GetCurrent()
    $principal = New-Object Security.Principal.WindowsPrincipal($currentIdentity)
    if ($principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) { throw 'IDENTITY_GATE_FAILED: elevated administrator token is prohibited.' }
    [pscustomobject]@{ nativeWindows = $isNativeWindows; powershellEdition = $PSVersionTable.PSEdition; powershellVersion = $PSVersionTable.PSVersion.ToString(); elevatedAdministrator = $false }
}
if (-not $identityStage.completed) { Emit-DiagnosticEnvelope -Completed $false; exit 1 }

$canonicalRegressionStage = Invoke-DiagnosticStage -StageName 'canonical path regression' -Action {
    $backslash = Invoke-DiagnosticGetFullPath -BoundaryName 'regression backslash root' -InputValue 'C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill'
    $forward = Invoke-DiagnosticGetFullPath -BoundaryName 'regression forward-slash root' -InputValue 'C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill'
    $different = Invoke-DiagnosticGetFullPath -BoundaryName 'regression different root' -InputValue 'C:\Users\林豐穎\Desktop\選股測試\different-repository'
    if (-not [string]::Equals($backslash, $forward, [StringComparison]::OrdinalIgnoreCase)) { throw 'DIAGNOSTIC_PATH_GATE_FAILED: equivalent root spellings differ.' }
    if ([string]::Equals($backslash, $different, [StringComparison]::OrdinalIgnoreCase)) { throw 'DIAGNOSTIC_PATH_GATE_FAILED: different root paths compare equal.' }
    [pscustomobject]@{ canonicalBackslash = $backslash; canonicalForwardSlash = $forward; canonicalDifferent = $different }
}
if (-not $canonicalRegressionStage.completed) { Emit-DiagnosticEnvelope -Completed $false; exit 1 }
$expectedCanonicalRoot = Invoke-DiagnosticGetFullPath -BoundaryName 'expected repository root bootstrap' -InputValue $expectedRoot
if (-not (Test-Path -LiteralPath $expectedCanonicalRoot -PathType Container)) { Emit-DiagnosticEnvelope -Completed $false; exit 1 }

$trustedExecutablesStage = Invoke-DiagnosticStage -StageName 'trusted System32 executable derivation' -Action {
    if ([string]::IsNullOrWhiteSpace($env:SystemRoot)) { throw 'DIAGNOSTIC_PATH_GATE_FAILED: SystemRoot is unavailable.' }
    $system32Input = Join-Path $env:SystemRoot 'System32'
    $system32 = Invoke-DiagnosticGetFullPath -BoundaryName 'SystemRoot/System32' -InputValue $system32Input
    $paths = [ordered]@{}
    foreach ($name in @('netsh.exe', 'ipconfig.exe', 'sc.exe')) {
        $candidateInput = Join-Path $system32 $name
        $candidate = Invoke-DiagnosticGetFullPath -BoundaryName ('System32 candidate ' + $name) -InputValue $candidateInput
        if (-not (Test-Path -LiteralPath $candidate -PathType Leaf)) { throw 'DIAGNOSTIC_PATH_GATE_FAILED: trusted executable is unavailable.' }
        $paths[$name] = (Get-Item -LiteralPath $candidate -ErrorAction Stop).FullName
    }
    [pscustomobject]$paths
}
if (-not $trustedExecutablesStage.completed) { Emit-DiagnosticEnvelope -Completed $false; exit 1 }
$trustedExecutables = $trustedExecutablesStage.result

$gitResolutionStage = Invoke-DiagnosticStage -StageName 'Git executable candidate enumeration and selected resolution' -Action {
    $candidates = @(Get-Command -Name 'git.exe' -CommandType Application -ErrorAction Stop)
    if ($candidates.Count -eq 0) { throw 'BASELINE_GATE_FAILED: git executable is unavailable.' }
    $selected = $candidates[0]
    $selectedPath = $selected.Path
    $canonicalSelectedPath = Invoke-DiagnosticGetFullPath -BoundaryName 'selected Git executable path' -InputValue $selectedPath
    if (-not (Test-Path -LiteralPath $canonicalSelectedPath -PathType Leaf)) { throw 'BASELINE_GATE_FAILED: git executable is unavailable.' }
    [pscustomobject]@{
        candidateCount = $candidates.Count
        candidates = @($candidates | ForEach-Object { [pscustomobject]@{ objectType = $_.GetType().FullName; pathType = $_.Path.GetType().FullName; path = $_.Path } })
        selectedObjectType = $selected.GetType().FullName
        selectedPathType = $selectedPath.GetType().FullName
        selectedPath = (Get-Item -LiteralPath $canonicalSelectedPath -ErrorAction Stop).FullName
    }
}
if (-not $gitResolutionStage.completed) { Emit-DiagnosticEnvelope -Completed $false; exit 1 }
$gitResolution = $gitResolutionStage.result
$gitBaselineProcessAllowlist = New-GitBaselineProcessAllowlist -GitExecutablePath $gitResolution.SelectedPath

$gitFailureTelemetryRegressionStage = Invoke-DiagnosticStage -StageName 'Git nonzero-exit telemetry regression' -Action {
    $failureWorkingDirectory = Invoke-DiagnosticGetFullPath -BoundaryName 'Git failure regression working directory' -InputValue $env:SystemRoot
    $failureResult = Invoke-AllowlistedGitBaselineProcess -Allowlist $gitBaselineProcessAllowlist -Name 'git rev-parse --show-toplevel' -FilePath $gitResolution.SelectedPath -Arguments @('rev-parse', '--show-toplevel') -WorkingDirectory $failureWorkingDirectory
    if ($failureResult.exitCode -eq 0) { throw 'DIAGNOSTIC_GIT_FAILURE_TELEMETRY_GATE_FAILED: failure regression unexpectedly succeeded.' }
    foreach ($propertyName in @('filePath', 'arguments', 'workingDirectory', 'exitCode', 'stdout', 'stderr', 'exceptionType', 'exceptionMessage')) {
        if ($null -eq $failureResult.PSObject.Properties[$propertyName]) { throw ('DIAGNOSTIC_GIT_FAILURE_TELEMETRY_GATE_FAILED: missing telemetry property: ' + $propertyName) }
    }
    if ($failureResult.workingDirectory -cne $failureWorkingDirectory) { throw 'DIAGNOSTIC_GIT_FAILURE_TELEMETRY_GATE_FAILED: working directory telemetry mismatch.' }
    $failureResult
}
if (-not $gitFailureTelemetryRegressionStage.completed) { Emit-DiagnosticEnvelope -Completed $false; exit 1 }

$gitScalarRegressionStage = Invoke-DiagnosticStage -StageName 'Git scalar invocation regression' -Action {
    $gitExecutablePath = $gitResolution.SelectedPath
    if ($gitExecutablePath -is [array] -or -not ($gitExecutablePath -is [string]) -or [string]::IsNullOrWhiteSpace($gitExecutablePath)) { throw 'DIAGNOSTIC_PATH_GATE_FAILED: selected Git executable path is not a non-empty scalar System.String.' }
    $regressionRoot = (Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git rev-parse --show-toplevel' -GitExecutablePath $gitExecutablePath -Arguments @('rev-parse', '--show-toplevel') -WorkingDirectory $expectedCanonicalRoot).Trim()
    $canonicalRegressionRoot = Invoke-DiagnosticGetFullPath -BoundaryName 'Git scalar invocation regression root' -InputValue $regressionRoot
    $canonicalExpectedRoot = $expectedCanonicalRoot
    if (-not [string]::Equals($canonicalRegressionRoot, $canonicalExpectedRoot, [StringComparison]::OrdinalIgnoreCase)) { throw 'DIAGNOSTIC_PATH_GATE_FAILED: scalar Git invocation returned an unexpected repository root.' }
    [pscustomobject]@{ gitExecutablePath = $gitExecutablePath; gitExecutablePathType = $gitExecutablePath.GetType().FullName; gitDerivedRoot = $regressionRoot; canonicalRoot = $canonicalRegressionRoot }
}
if (-not $gitScalarRegressionStage.completed) { Emit-DiagnosticEnvelope -Completed $false; exit 1 }

$repositoryBaselineStage = Invoke-DiagnosticStage -StageName 'Git repository baseline' -Action {
    $gitExecutablePath = $gitResolution.SelectedPath
    if ($gitExecutablePath -is [array] -or -not ($gitExecutablePath -is [string]) -or [string]::IsNullOrWhiteSpace($gitExecutablePath)) { throw 'BASELINE_GATE_FAILED: selected Git executable path is invalid.' }
    $stageGitDerivedRoot = (Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git rev-parse --show-toplevel' -GitExecutablePath $gitExecutablePath -Arguments @('rev-parse', '--show-toplevel') -WorkingDirectory $expectedCanonicalRoot).Trim()
    $branch = (Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git branch --show-current' -GitExecutablePath $gitExecutablePath -Arguments @('branch', '--show-current') -WorkingDirectory $expectedCanonicalRoot).Trim()
    $head = (Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git rev-parse HEAD' -GitExecutablePath $gitExecutablePath -Arguments @('rev-parse', 'HEAD') -WorkingDirectory $expectedCanonicalRoot).Trim()
    $parent = (Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git rev-parse HEAD^' -GitExecutablePath $gitExecutablePath -Arguments @('rev-parse', 'HEAD^') -WorkingDirectory $expectedCanonicalRoot).Trim()
    $subject = (Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git log -1 --format=%s' -GitExecutablePath $gitExecutablePath -Arguments @('log', '-1', '--format=%s') -WorkingDirectory $expectedCanonicalRoot).Trim()
    $resolvedExecutionCommit = (Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git rev-parse execution commit' -GitExecutablePath $gitExecutablePath -Arguments @('rev-parse', ($ExecutionCommit + '^{commit}')) -WorkingDirectory $expectedCanonicalRoot).Trim()
    if ($resolvedExecutionCommit -ne $ExecutionCommit) { throw 'BASELINE_GATE_FAILED: execution commit is not a full immutable commit identity.' }
    [void](Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git merge-base --is-ancestor execution-commit HEAD' -GitExecutablePath $gitExecutablePath -Arguments @('merge-base', '--is-ancestor', $ExecutionCommit, 'HEAD') -WorkingDirectory $expectedCanonicalRoot)
    $bindingManifest = (Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git show execution binding manifest' -GitExecutablePath $gitExecutablePath -Arguments @('show', ($ExecutionCommit + ':' + $executionBindingManifestPath)) -WorkingDirectory $expectedCanonicalRoot) | ConvertFrom-Json
    if ($bindingManifest.schema -ne 'ET-108-execution-binding/v1' -or $bindingManifest.mainHelperPath -ne $mainHelperPath -or $bindingManifest.diagnosticHelperPath -ne $diagnosticHelperPath -or $bindingManifest.allowedGovernanceSuccessorPath -ne $allowedGovernanceSuccessorPath) { throw 'BASELINE_GATE_FAILED: execution binding manifest is invalid.' }
    $executionMainHelperBlob = (Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git rev-parse execution main-helper blob' -GitExecutablePath $gitExecutablePath -Arguments @('rev-parse', ($ExecutionCommit + ':' + $mainHelperPath)) -WorkingDirectory $expectedCanonicalRoot).Trim()
    $executionDiagnosticHelperBlob = (Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git rev-parse execution diagnostic-helper blob' -GitExecutablePath $gitExecutablePath -Arguments @('rev-parse', ($ExecutionCommit + ':' + $diagnosticHelperPath)) -WorkingDirectory $expectedCanonicalRoot).Trim()
    $currentMainHelperBlob = (Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git hash-object current main-helper' -GitExecutablePath $gitExecutablePath -Arguments @('hash-object', ('--path=' + $mainHelperPath), $mainHelperPath) -WorkingDirectory $expectedCanonicalRoot).Trim()
    $currentDiagnosticHelperBlob = (Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git hash-object current diagnostic-helper' -GitExecutablePath $gitExecutablePath -Arguments @('hash-object', ('--path=' + $diagnosticHelperPath), $diagnosticHelperPath) -WorkingDirectory $expectedCanonicalRoot).Trim()
    $successorPaths = @((Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git diff --name-only execution-commit HEAD' -GitExecutablePath $gitExecutablePath -Arguments @('diff', '--name-only', ($ExecutionCommit + '..HEAD')) -WorkingDirectory $expectedCanonicalRoot).Trim() -split "`r?`n" | Where-Object { $_.Length -gt 0 })
    if ($branch -ne 'main') { throw 'BASELINE_GATE_FAILED: branch mismatch.' }
    if ($executionMainHelperBlob -ne $currentMainHelperBlob -or $executionDiagnosticHelperBlob -ne $currentDiagnosticHelperBlob) { throw 'BASELINE_GATE_FAILED: current helper identity does not match the execution commit.' }
    if ($successorPaths.Count -gt 0 -and (@($successorPaths | Where-Object { $_ -ne $allowedGovernanceSuccessorPath }).Count -gt 0)) { throw 'BASELINE_GATE_FAILED: unauthorized committed drift after the execution commit.' }
    $status = Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git status --short --branch' -GitExecutablePath $gitExecutablePath -Arguments @('status', '--short', '--branch') -WorkingDirectory $expectedCanonicalRoot
    $staged = Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git diff --cached --name-status' -GitExecutablePath $gitExecutablePath -Arguments @('diff', '--cached', '--name-status') -WorkingDirectory $expectedCanonicalRoot
    $unstaged = Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git diff --name-status' -GitExecutablePath $gitExecutablePath -Arguments @('diff', '--name-status') -WorkingDirectory $expectedCanonicalRoot
    [void](Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git diff --check' -GitExecutablePath $gitExecutablePath -Arguments @('diff', '--check') -WorkingDirectory $expectedCanonicalRoot)
    [pscustomobject]@{ gitExecutablePath = $gitExecutablePath; gitExecutablePathType = $gitExecutablePath.GetType().FullName; gitDerivedRoot = $stageGitDerivedRoot; branch = $branch; head = $head; parent = $parent; subject = $subject; executionCommit = $ExecutionCommit; executionCommitIsAncestor = $true; executionMainHelperBlob = $executionMainHelperBlob; executionDiagnosticHelperBlob = $executionDiagnosticHelperBlob; currentMainHelperBlob = $currentMainHelperBlob; currentDiagnosticHelperBlob = $currentDiagnosticHelperBlob; successorPaths = $successorPaths; status = $status; staged = $staged; unstaged = $unstaged; diffCheckExitCode = 0 }
}
if (-not $repositoryBaselineStage.completed) { Emit-DiagnosticEnvelope -Completed $false; exit 1 }
$repositoryBaseline = $repositoryBaselineStage.result
$gitDerivedRoot = $repositoryBaseline.gitDerivedRoot

$canonicalRepositoryStage = Invoke-DiagnosticStage -StageName 'canonical repository comparison' -Action {
    $stageExpectedCanonicalRoot = Invoke-DiagnosticGetFullPath -BoundaryName 'expected repository root' -InputValue $expectedRoot
    $stageGitCanonicalRoot = Invoke-DiagnosticGetFullPath -BoundaryName 'Git-derived repository root' -InputValue $gitDerivedRoot
    if (-not [string]::Equals($stageExpectedCanonicalRoot, $stageGitCanonicalRoot, [StringComparison]::OrdinalIgnoreCase)) { throw 'BASELINE_GATE_FAILED: repository root mismatch.' }
    [pscustomobject]@{ expectedRaw = $expectedRoot; gitDerivedRaw = $gitDerivedRoot; expectedCanonical = $stageExpectedCanonicalRoot; gitDerivedCanonical = $stageGitCanonicalRoot }
}
if (-not $canonicalRepositoryStage.completed) { Emit-DiagnosticEnvelope -Completed $false; exit 1 }
$expectedCanonicalRoot = $canonicalRepositoryStage.result.expectedCanonical
$gitCanonicalRoot = $canonicalRepositoryStage.result.gitDerivedCanonical

$retainedLogStage = Invoke-DiagnosticStage -StageName 'retained Manager-log hash check' -Action {
    $retainedLog = Join-Path $gitCanonicalRoot 'evidence\et-103\python-install-manager-20260813173725-40996.log'
    $actualLogHash = (Get-FileHash -LiteralPath $retainedLog -Algorithm SHA256).Hash
    if ($actualLogHash -ne $expectedLogHash) { throw 'BASELINE_GATE_FAILED: retained Manager log hash mismatch.' }
    [pscustomobject]@{ retainedLog = $retainedLog; actualLogHash = $actualLogHash }
}
if (-not $retainedLogStage.completed) { Emit-DiagnosticEnvelope -Completed $false; exit 1 }

$prospectiveEvidencePathStage = Invoke-DiagnosticStage -StageName 'prospective evidence path collision test' -Action {
    $runId = 'diagnostic-context-b-' + [DateTime]::UtcNow.ToString('yyyyMMdd-HHmmss-fff')
    $stageProspectiveEvidencePath = Join-Path $gitCanonicalRoot ('evidence\et-105\' + $runId)
    [pscustomobject]@{ prospectiveEvidencePath = $stageProspectiveEvidencePath; alreadyExists = (Test-Path -LiteralPath $stageProspectiveEvidencePath) }
}
if (-not $prospectiveEvidencePathStage.completed) { Emit-DiagnosticEnvelope -Completed $false; exit 1 }
$prospectiveEvidencePath = $prospectiveEvidencePathStage.result.prospectiveEvidencePath

Emit-DiagnosticEnvelope -Completed $true
