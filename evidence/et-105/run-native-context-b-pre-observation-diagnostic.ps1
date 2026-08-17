[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
$expectedRoot = 'C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill'
$governanceAnchorCommit = '684c47614731dd5d3e6c210de10af7370b3abe76'
$executionAuthorityCertificatePath = 'evidence/et-105/execution-authority-certificate-et-113.json'
$mainHelperPath = 'evidence/et-105/run-native-context-b-local-configuration-observation.ps1'
$diagnosticHelperPath = 'evidence/et-105/run-native-context-b-pre-observation-diagnostic.ps1'
$successorPolicyTemplates = @(
    [pscustomobject]@{ ordinal = 1; paths = @('tasks/IR-172-organization-independent-review-of-et-113-canonical-verdict-gate-remediation.md'); status = 'A'; mode = '100644'; requiredVerdict = 'Approved|Approved with Observation' },
    [pscustomobject]@{ ordinal = 2; paths = @('tasks/ET-105-attempt-6-evidence-reconciliation.md', 'evidence/et-105/context-b-20260815-125528-959/context.json', 'evidence/et-105/context-b-20260815-125528-959/external-command-scope.json', 'evidence/et-105/context-b-20260815-125528-959/final-classification.json', 'evidence/et-105/context-b-20260815-125528-959/local-observations.json', 'evidence/et-105/context-b-20260815-125528-959/repository-baseline.json'); status = 'A'; mode = '100644'; requiredVerdict = $null },
    [pscustomobject]@{ ordinal = 3; paths = @('tasks/IR-173-organization-independent-review-of-et-105-attempt-6-evidence-reconciliation.md'); status = 'A'; mode = '100644'; requiredVerdict = $null }
)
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

function Assert-FullCommitHexId {
    param([object]$Value, [string]$Context)
    if ($null -eq $Value -or -not ($Value -is [string]) -or ($Value -notmatch '^[0-9a-f]{40}$')) { throw ('BASELINE_GATE_FAILED: ' + $Context + ' is not a full 40-hex Git object identity.') }
}

function Assert-ScalarProcessAllowlist {
    param([object[]]$Allowlist, [int]$ExpectedCount, [string]$Context)
    if ($null -eq $Allowlist) { throw ('BASELINE_GATE_FAILED: ' + $Context + ' is null.') }
    if ($Allowlist.Count -ne $ExpectedCount) { throw ('BASELINE_GATE_FAILED: ' + $Context + ' has ' + $Allowlist.Count + ' entries where ' + $ExpectedCount + ' are required.') }
    foreach ($entry in $Allowlist) {
        if ($null -eq $entry) { throw ('BASELINE_GATE_FAILED: ' + $Context + ' contains a null entry.') }
        if ($entry -is [array]) { throw ('BASELINE_GATE_FAILED: ' + $Context + ' contains a nested array entry.') }
        if ($entry.GetType().FullName -cne 'System.Management.Automation.PSCustomObject') { throw ('BASELINE_GATE_FAILED: ' + $Context + ' contains an entry that is not a scalar command record.') }
        if (-not ($entry.Name -is [string]) -or [string]::IsNullOrWhiteSpace($entry.Name)) { throw ('BASELINE_GATE_FAILED: ' + $Context + ' contains an entry whose Name is not a non-empty scalar string.') }
        if (-not ($entry.Executable -is [string]) -or [string]::IsNullOrWhiteSpace($entry.Executable)) { throw ('BASELINE_GATE_FAILED: ' + $Context + ' contains an entry whose Executable is not a non-empty scalar string.') }
        if (-not ($entry.Arguments -is [array]) -or $entry.Arguments.Count -lt 1) { throw ('BASELINE_GATE_FAILED: ' + $Context + ' contains an entry whose argument vector is not a non-empty array.') }
        foreach ($argument in $entry.Arguments) {
            if (-not ($argument -is [string]) -or $argument.Length -lt 1) { throw ('BASELINE_GATE_FAILED: ' + $Context + ' contains an entry with a non-scalar or empty argument.') }
        }
    }
}

function New-GitBaselineProcessAllowlist {
    param([string]$GitExecutablePath)
    return @(
        [pscustomobject]@{ Name = 'git rev-parse --show-toplevel'; Executable = $GitExecutablePath; Arguments = @('rev-parse', '--show-toplevel') },
        [pscustomobject]@{ Name = 'git branch --show-current'; Executable = $GitExecutablePath; Arguments = @('branch', '--show-current') },
        [pscustomobject]@{ Name = 'git rev-parse HEAD'; Executable = $GitExecutablePath; Arguments = @('rev-parse', 'HEAD') },
        [pscustomobject]@{ Name = 'git rev-parse HEAD^'; Executable = $GitExecutablePath; Arguments = @('rev-parse', 'HEAD^') },
        [pscustomobject]@{ Name = 'git rev-parse governance anchor commit'; Executable = $GitExecutablePath; Arguments = @('rev-parse', ($governanceAnchorCommit + '^{commit}')) },
        [pscustomobject]@{ Name = 'git merge-base --is-ancestor governance-anchor HEAD'; Executable = $GitExecutablePath; Arguments = @('merge-base', '--is-ancestor', $governanceAnchorCommit, 'HEAD') },
        [pscustomobject]@{ Name = 'git rev-list --ancestry-path governance-anchor..HEAD'; Executable = $GitExecutablePath; Arguments = @('rev-list', '--first-parent', '--ancestry-path', '--reverse', ($governanceAnchorCommit + '..HEAD')) },
        [pscustomobject]@{ Name = 'git rev-list certificate-path introduction'; Executable = $GitExecutablePath; Arguments = @('rev-list', '--first-parent', '--reverse', 'HEAD', '--', $executionAuthorityCertificatePath) },
        [pscustomobject]@{ Name = 'git hash-object current main-helper'; Executable = $GitExecutablePath; Arguments = @('hash-object', ('--path=' + $mainHelperPath), $mainHelperPath) },
        [pscustomobject]@{ Name = 'git hash-object current diagnostic-helper'; Executable = $GitExecutablePath; Arguments = @('hash-object', ('--path=' + $diagnosticHelperPath), $diagnosticHelperPath) },
        [pscustomobject]@{ Name = 'git log -1 --format=%s'; Executable = $GitExecutablePath; Arguments = @('log', '-1', '--format=%s') },
        [pscustomobject]@{ Name = 'git status --short --branch'; Executable = $GitExecutablePath; Arguments = @('status', '--short', '--branch') },
        [pscustomobject]@{ Name = 'git diff --cached --name-status'; Executable = $GitExecutablePath; Arguments = @('diff', '--cached', '--name-status') },
        [pscustomobject]@{ Name = 'git diff --name-status'; Executable = $GitExecutablePath; Arguments = @('diff', '--name-status') },
        [pscustomobject]@{ Name = 'git diff --check'; Executable = $GitExecutablePath; Arguments = @('diff', '--check') }
    )
}

function New-GitExecutionAnchorProcessAllowlist {
    param([string]$GitExecutablePath, [string]$AnchorCommit)
    Assert-FullCommitHexId -Value $AnchorCommit -Context 'execution anchor allowlist commit'
    return @(
        [pscustomobject]@{ Name = 'git rev-list --parents execution-anchor'; Executable = $GitExecutablePath; Arguments = @('rev-list', '--no-walk', '--parents', $AnchorCommit) },
        [pscustomobject]@{ Name = 'git show execution authority certificate'; Executable = $GitExecutablePath; Arguments = @('show', ($AnchorCommit + ':' + $executionAuthorityCertificatePath)) },
        [pscustomobject]@{ Name = 'git rev-parse execution certificate blob'; Executable = $GitExecutablePath; Arguments = @('rev-parse', ($AnchorCommit + ':' + $executionAuthorityCertificatePath)) },
        [pscustomobject]@{ Name = 'git rev-parse execution main-helper blob'; Executable = $GitExecutablePath; Arguments = @('rev-parse', ($AnchorCommit + ':' + $mainHelperPath)) },
        [pscustomobject]@{ Name = 'git rev-parse execution diagnostic-helper blob'; Executable = $GitExecutablePath; Arguments = @('rev-parse', ($AnchorCommit + ':' + $diagnosticHelperPath)) },
        [pscustomobject]@{ Name = 'git rev-list --first-parent execution-anchor..HEAD'; Executable = $GitExecutablePath; Arguments = @('rev-list', '--first-parent', '--reverse', ($AnchorCommit + '..HEAD')) },
        [pscustomobject]@{ Name = 'git rev-list --all-reachable execution-anchor..HEAD'; Executable = $GitExecutablePath; Arguments = @('rev-list', ($AnchorCommit + '..HEAD')) }
    )
}

function New-GitCommitAuditProcessAllowlist {
    param([string]$GitExecutablePath, [string[]]$Commits)
    $entries = New-Object System.Collections.Generic.List[object]
    foreach ($commit in $Commits) {
        Assert-FullCommitHexId -Value $commit -Context 'successor audit allowlist commit'
        $entries.Add([pscustomobject]@{ Name = ('git rev-list --parents ' + $commit); Executable = $GitExecutablePath; Arguments = @('rev-list', '--no-walk', '--parents', $commit) })
        $entries.Add([pscustomobject]@{ Name = ('git diff-tree ' + $commit); Executable = $GitExecutablePath; Arguments = @('diff-tree', '-r', '--no-renames', '--no-commit-id', $commit) })
    }
    return ,@($entries.ToArray())
}

function New-GitCommitAuditAllowlist {
    param([object[]]$RangeAllowlist, [string]$GitExecutablePath, [string[]]$Commits)
    $commitAuditEntries = New-GitCommitAuditProcessAllowlist -GitExecutablePath $GitExecutablePath -Commits $Commits
    $combined = New-Object System.Collections.Generic.List[object]
    foreach ($rangeEntry in $RangeAllowlist) { $combined.Add($rangeEntry) }
    foreach ($auditEntry in $commitAuditEntries) { $combined.Add($auditEntry) }
    $allowlist = [object[]]$combined.ToArray()
    Assert-ScalarProcessAllowlist -Allowlist $allowlist -ExpectedCount ($RangeAllowlist.Count + (2 * $Commits.Count)) -Context 'per-commit audit allowlist'
    return ,$allowlist
}

function Split-GitStdoutLines {
    param([string]$Value)
    return ,@($Value -split "`r?`n" | ForEach-Object { $_.Trim() } | Where-Object { $_.Length -gt 0 })
}

function Get-GitCommitParents {
    param([object[]]$Allowlist, [string]$Name, [string]$GitExecutablePath, [string]$Commit, [string]$WorkingDirectory)
    $parentLine = (Get-AllowlistedGitBaselineStdout -Allowlist $Allowlist -Name $Name -GitExecutablePath $GitExecutablePath -Arguments @('rev-list', '--no-walk', '--parents', $Commit) -WorkingDirectory $WorkingDirectory).Trim()
    $tokens = @($parentLine -split '\s+' | Where-Object { $_.Length -gt 0 })
    if ($tokens.Count -lt 1 -or $tokens[0] -cne $Commit) { throw 'BASELINE_GATE_FAILED: commit parent record is inconsistent.' }
    if ($tokens.Count -eq 1) { return ,@() }
    return ,@($tokens[1..($tokens.Count - 1)] | Where-Object { $_.Length -gt 0 })
}

function Get-CanonicalSuccessorPolicyVerdict {
    param([string]$ReviewContent)
    $pattern = '\A<!-- successor-policy-canonical-verdict/v1\r?\ndocument-type: organization-independent-review\r?\nverdict: (?<verdict>Approved|Approved with Observation|Rejected|STOP)\r?\n-->(?:\r?\n|\z)'
    $headerMarkers = [regex]::Matches($ReviewContent, '(?m)^<!-- successor-policy-canonical-verdict/v1\r?$')
    if ($headerMarkers.Count -ne 1) { throw 'BASELINE_GATE_FAILED: canonical predecessor review verdict header is duplicated or non-canonical.' }
    $match = [regex]::Match($ReviewContent, $pattern)
    if (-not $match.Success) { throw 'BASELINE_GATE_FAILED: canonical predecessor review verdict header is absent, malformed, duplicated, or non-canonical.' }
    return $match.Groups['verdict'].Value
}

function Assert-CompleteCommitRangeAudit {
    param(
        [object[]]$RangeAllowlist,
        [string]$GitExecutablePath,
        [string]$WorkingDirectory,
        [string]$AnchorCommit,
        [string]$HeadCommit,
        [object[]]$SuccessorTemplates
    )
    Assert-FullCommitHexId -Value $AnchorCommit -Context 'audited execution anchor'
    Assert-FullCommitHexId -Value $HeadCommit -Context 'audited HEAD'
    $firstParentRange = Split-GitStdoutLines -Value (Get-AllowlistedGitBaselineStdout -Allowlist $RangeAllowlist -Name 'git rev-list --first-parent execution-anchor..HEAD' -GitExecutablePath $GitExecutablePath -Arguments @('rev-list', '--first-parent', '--reverse', ($AnchorCommit + '..HEAD')) -WorkingDirectory $WorkingDirectory)
    $allReachableRange = Split-GitStdoutLines -Value (Get-AllowlistedGitBaselineStdout -Allowlist $RangeAllowlist -Name 'git rev-list --all-reachable execution-anchor..HEAD' -GitExecutablePath $GitExecutablePath -Arguments @('rev-list', ($AnchorCommit + '..HEAD')) -WorkingDirectory $WorkingDirectory)
    if ($firstParentRange.Count -ne $allReachableRange.Count) { throw 'BASELINE_GATE_FAILED: successor range contains history outside the first-parent chain.' }
    $sortedFirstParent = @($firstParentRange | Sort-Object)
    $sortedAllReachable = @($allReachableRange | Sort-Object)
    for ($index = 0; $index -lt $sortedFirstParent.Count; $index++) {
        if ($sortedFirstParent[$index] -cne $sortedAllReachable[$index]) { throw 'BASELINE_GATE_FAILED: successor range contains history outside the first-parent chain.' }
    }
    if ($firstParentRange.Count -gt 0 -and $firstParentRange[$firstParentRange.Count - 1] -cne $HeadCommit) { throw 'BASELINE_GATE_FAILED: successor range does not terminate at HEAD.' }
    if ($firstParentRange.Count -eq 0 -and $AnchorCommit -cne $HeadCommit) { throw 'BASELINE_GATE_FAILED: empty successor range does not terminate at HEAD.' }
    $auditAllowlist = New-GitCommitAuditAllowlist -RangeAllowlist $RangeAllowlist -GitExecutablePath $GitExecutablePath -Commits $firstParentRange
    $auditedTransitions = New-Object System.Collections.Generic.List[object]
    $expectedParent = $AnchorCommit
    for ($ordinalIndex = 0; $ordinalIndex -lt $firstParentRange.Count; $ordinalIndex++) {
        $commit = $firstParentRange[$ordinalIndex]
        if ($ordinalIndex -ge $SuccessorTemplates.Count) { throw 'BASELINE_GATE_FAILED: successor commit count exceeds the authorized maximum.' }
        $template = $SuccessorTemplates[$ordinalIndex]
        if ($template.ordinal -ne ($ordinalIndex + 1) -or @($template.paths).Count -lt 1 -or $template.status -cne 'A' -or $template.mode -cne '100644') { throw 'BASELINE_GATE_FAILED: successor policy template is invalid.' }
        $expectedPaths = @($template.paths)
        Assert-FullCommitHexId -Value $commit -Context 'audited successor commit'
        $parents = Get-GitCommitParents -Allowlist $auditAllowlist -Name ('git rev-list --parents ' + $commit) -GitExecutablePath $GitExecutablePath -Commit $commit -WorkingDirectory $WorkingDirectory
        if ($parents.Count -ne 1) { throw 'BASELINE_GATE_FAILED: successor commit is a merge or root commit.' }
        if ($parents[0] -cne $expectedParent) { throw 'BASELINE_GATE_FAILED: successor parent chain is discontinuous.' }
        $rawTransitions = Split-GitStdoutLines -Value (Get-AllowlistedGitBaselineStdout -Allowlist $auditAllowlist -Name ('git diff-tree ' + $commit) -GitExecutablePath $GitExecutablePath -Arguments @('diff-tree', '-r', '--no-renames', '--no-commit-id', $commit) -WorkingDirectory $WorkingDirectory)
        if ($rawTransitions.Count -ne $expectedPaths.Count) { throw 'BASELINE_GATE_FAILED: successor commit changes an unauthorized number of tracked paths.' }
        $actualPaths = New-Object System.Collections.Generic.List[string]
        foreach ($rawTransition in $rawTransitions) {
            $transitionMatch = [regex]::Match($rawTransition, '^:(?<sourceMode>[0-7]{6}) (?<destinationMode>[0-7]{6}) (?<sourceObject>[0-9a-f]+) (?<destinationObject>[0-9a-f]+) (?<status>[A-Z])\t(?<path>.+)$')
            if (-not $transitionMatch.Success) { throw 'BASELINE_GATE_FAILED: successor tree transition is not parsable.' }
            $transitionPath = $transitionMatch.Groups['path'].Value
            if ($transitionMatch.Groups['status'].Value -cne $template.status -or $transitionMatch.Groups['sourceMode'].Value -cne '000000' -or $transitionMatch.Groups['destinationMode'].Value -cne $template.mode) { throw 'BASELINE_GATE_FAILED: successor tree transition has an unauthorized status or file mode.' }
            if (@($expectedPaths | Where-Object { $_ -ceq $transitionPath }).Count -ne 1 -or $actualPaths.Contains($transitionPath)) { throw 'BASELINE_GATE_FAILED: successor commit changes an unauthorized path.' }
            $actualPaths.Add($transitionPath)
            $auditedTransitions.Add([pscustomobject]@{ ordinal = $template.ordinal; commit = $commit; parent = $parents[0]; status = $template.status; destinationMode = $template.mode; path = $transitionPath })
        }
        foreach ($expectedPath in $expectedPaths) { if (-not $actualPaths.Contains($expectedPath)) { throw 'BASELINE_GATE_FAILED: successor commit is missing an authorized path.' } }
        if (-not [string]::IsNullOrWhiteSpace([string]$template.requiredVerdict)) {
            $reviewPath = $expectedPaths[0]
            $verdictArguments = @('show', ($commit + ':' + $reviewPath))
            $verdictAllowlist = @($auditAllowlist) + @([pscustomobject]@{ name = 'git show review verdict'; executable = $GitExecutablePath; arguments = $verdictArguments })
            $reviewContent = Get-AllowlistedGitBaselineStdout -Allowlist $verdictAllowlist -Name 'git show review verdict' -GitExecutablePath $GitExecutablePath -Arguments $verdictArguments -WorkingDirectory $WorkingDirectory
            $canonicalVerdict = Get-CanonicalSuccessorPolicyVerdict -ReviewContent $reviewContent
            if ($canonicalVerdict -notmatch ('^(' + $template.requiredVerdict + ')$')) { throw 'BASELINE_GATE_FAILED: required predecessor review verdict is absent, ambiguous, or unacceptable.' }
        }
        $expectedParent = $commit
    }
    if ($firstParentRange.Count -gt $SuccessorTemplates.Count) { throw 'BASELINE_GATE_FAILED: successor commit count exceeds the authorized maximum.' }
    return [pscustomobject]@{
        anchorCommit = $AnchorCommit
        headCommit = $HeadCommit
        successorCommits = @($firstParentRange)
        successorCommitCount = $firstParentRange.Count
        allReachableCommitCount = $allReachableRange.Count
        maxSuccessorCommits = $SuccessorTemplates.Count
        successorTemplates = @($SuccessorTemplates)
        auditedTransitions = @($auditedTransitions.ToArray())
        auditedTransitionCount = $auditedTransitions.Count
        auditAllowlistEntryCount = $auditAllowlist.Count
    }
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

# --- ET-109 DEFINITIONS END --- everything above this marker is definition-only and is
# --- dot-sourced verbatim by the regression harness so that regressions exercise the
# --- shipped allowlist, Git runner and per-commit audit rather than a replica.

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
    # >>> ET-109 BASELINE GATE SEQUENCE BEGIN
    $stageGitDerivedRoot = (Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git rev-parse --show-toplevel' -GitExecutablePath $gitExecutablePath -Arguments @('rev-parse', '--show-toplevel') -WorkingDirectory $expectedCanonicalRoot).Trim()
    $branch = (Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git branch --show-current' -GitExecutablePath $gitExecutablePath -Arguments @('branch', '--show-current') -WorkingDirectory $expectedCanonicalRoot).Trim()
    $head = (Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git rev-parse HEAD' -GitExecutablePath $gitExecutablePath -Arguments @('rev-parse', 'HEAD') -WorkingDirectory $expectedCanonicalRoot).Trim()
    $parent = (Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git rev-parse HEAD^' -GitExecutablePath $gitExecutablePath -Arguments @('rev-parse', 'HEAD^') -WorkingDirectory $expectedCanonicalRoot).Trim()
    $subject = (Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git log -1 --format=%s' -GitExecutablePath $gitExecutablePath -Arguments @('log', '-1', '--format=%s') -WorkingDirectory $expectedCanonicalRoot).Trim()
    if ($branch -ne 'main') { throw 'BASELINE_GATE_FAILED: branch mismatch.' }
    Assert-FullCommitHexId -Value $head -Context 'current HEAD'
    $resolvedGovernanceAnchor = (Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git rev-parse governance anchor commit' -GitExecutablePath $gitExecutablePath -Arguments @('rev-parse', ($governanceAnchorCommit + '^{commit}')) -WorkingDirectory $expectedCanonicalRoot).Trim()
    if ($resolvedGovernanceAnchor -cne $governanceAnchorCommit) { throw 'BASELINE_GATE_FAILED: governance anchor is not a full immutable commit identity.' }
    [void](Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git merge-base --is-ancestor governance-anchor HEAD' -GitExecutablePath $gitExecutablePath -Arguments @('merge-base', '--is-ancestor', $governanceAnchorCommit, 'HEAD') -WorkingDirectory $expectedCanonicalRoot)
    $ancestryPathCommits = Split-GitStdoutLines -Value (Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git rev-list --ancestry-path governance-anchor..HEAD' -GitExecutablePath $gitExecutablePath -Arguments @('rev-list', '--first-parent', '--ancestry-path', '--reverse', ($governanceAnchorCommit + '..HEAD')) -WorkingDirectory $expectedCanonicalRoot)
    if ($ancestryPathCommits.Count -lt 1) { throw 'BASELINE_GATE_FAILED: no execution anchor commit exists after the governance anchor.' }
    $derivedAnchorByAncestry = $ancestryPathCommits[0]
    Assert-FullCommitHexId -Value $derivedAnchorByAncestry -Context 'ancestry-derived execution anchor'
    $certificateHistoryCommits = Split-GitStdoutLines -Value (Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git rev-list certificate-path introduction' -GitExecutablePath $gitExecutablePath -Arguments @('rev-list', '--first-parent', '--reverse', 'HEAD', '--', $executionAuthorityCertificatePath) -WorkingDirectory $expectedCanonicalRoot)
    if ($certificateHistoryCommits.Count -lt 1) { throw 'BASELINE_GATE_FAILED: the execution authority certificate path has no committed history.' }
    $derivedAnchorByCertificate = $certificateHistoryCommits[0]
    Assert-FullCommitHexId -Value $derivedAnchorByCertificate -Context 'certificate-derived execution anchor'
    if ($derivedAnchorByAncestry -cne $derivedAnchorByCertificate) { throw 'BASELINE_GATE_FAILED: independent execution anchor derivations disagree.' }
    if ($certificateHistoryCommits.Count -ne 1) { throw 'BASELINE_GATE_FAILED: the execution authority certificate path was changed after the execution anchor.' }
    $executionAnchorCommit = $derivedAnchorByAncestry
    $anchorProcessAllowlist = @(@($gitBaselineProcessAllowlist) + @(New-GitExecutionAnchorProcessAllowlist -GitExecutablePath $gitExecutablePath -AnchorCommit $executionAnchorCommit))
    $executionAnchorParents = Get-GitCommitParents -Allowlist $anchorProcessAllowlist -Name 'git rev-list --parents execution-anchor' -GitExecutablePath $gitExecutablePath -Commit $executionAnchorCommit -WorkingDirectory $expectedCanonicalRoot
    if ($executionAnchorParents.Count -ne 1) { throw 'BASELINE_GATE_FAILED: the execution anchor is a merge or root commit.' }
    if ($executionAnchorParents[0] -cne $governanceAnchorCommit) { throw 'BASELINE_GATE_FAILED: the execution anchor is not the immediate successor of the governance anchor.' }
    $authorityCertificate = (Get-AllowlistedGitBaselineStdout -Allowlist $anchorProcessAllowlist -Name 'git show execution authority certificate' -GitExecutablePath $gitExecutablePath -Arguments @('show', ($executionAnchorCommit + ':' + $executionAuthorityCertificatePath)) -WorkingDirectory $expectedCanonicalRoot) | ConvertFrom-Json
if ($authorityCertificate.schema -cne 'ET-113-successor-policy/v1') { throw 'BASELINE_GATE_FAILED: execution authority certificate schema is invalid.' }
    if ($authorityCertificate.governanceAnchorCommit -cne $governanceAnchorCommit) { throw 'BASELINE_GATE_FAILED: execution authority certificate names a different governance anchor.' }
    if ($authorityCertificate.certificatePath -cne $executionAuthorityCertificatePath -or $authorityCertificate.mainHelperPath -cne $mainHelperPath -or $authorityCertificate.diagnosticHelperPath -cne $diagnosticHelperPath) { throw 'BASELINE_GATE_FAILED: execution authority certificate binds different paths.' }
    if ($authorityCertificate.mergeCommitsAllowed -ne $false) { throw 'BASELINE_GATE_FAILED: execution authority certificate declares an unauthorized successor policy.' }
    if ((@($authorityCertificate.successorTemplates) | ConvertTo-Json -Compress -Depth 5) -cne ($successorPolicyTemplates | ConvertTo-Json -Compress -Depth 5)) { throw 'BASELINE_GATE_FAILED: execution authority certificate declares an unauthorized ordinal successor policy.' }
    Assert-FullCommitHexId -Value $authorityCertificate.mainHelperBlob -Context 'certificate main-helper blob'
    Assert-FullCommitHexId -Value $authorityCertificate.diagnosticHelperBlob -Context 'certificate diagnostic-helper blob'
    $executionCertificateBlob = (Get-AllowlistedGitBaselineStdout -Allowlist $anchorProcessAllowlist -Name 'git rev-parse execution certificate blob' -GitExecutablePath $gitExecutablePath -Arguments @('rev-parse', ($executionAnchorCommit + ':' + $executionAuthorityCertificatePath)) -WorkingDirectory $expectedCanonicalRoot).Trim()
    $executionMainHelperBlob = (Get-AllowlistedGitBaselineStdout -Allowlist $anchorProcessAllowlist -Name 'git rev-parse execution main-helper blob' -GitExecutablePath $gitExecutablePath -Arguments @('rev-parse', ($executionAnchorCommit + ':' + $mainHelperPath)) -WorkingDirectory $expectedCanonicalRoot).Trim()
    $executionDiagnosticHelperBlob = (Get-AllowlistedGitBaselineStdout -Allowlist $anchorProcessAllowlist -Name 'git rev-parse execution diagnostic-helper blob' -GitExecutablePath $gitExecutablePath -Arguments @('rev-parse', ($executionAnchorCommit + ':' + $diagnosticHelperPath)) -WorkingDirectory $expectedCanonicalRoot).Trim()
    if ($executionMainHelperBlob -cne $authorityCertificate.mainHelperBlob -or $executionDiagnosticHelperBlob -cne $authorityCertificate.diagnosticHelperBlob) { throw 'BASELINE_GATE_FAILED: execution anchor helper blobs do not match the authority certificate.' }
    $currentMainHelperBlob = (Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git hash-object current main-helper' -GitExecutablePath $gitExecutablePath -Arguments @('hash-object', ('--path=' + $mainHelperPath), $mainHelperPath) -WorkingDirectory $expectedCanonicalRoot).Trim()
    $currentDiagnosticHelperBlob = (Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git hash-object current diagnostic-helper' -GitExecutablePath $gitExecutablePath -Arguments @('hash-object', ('--path=' + $diagnosticHelperPath), $diagnosticHelperPath) -WorkingDirectory $expectedCanonicalRoot).Trim()
    if ($executionMainHelperBlob -cne $currentMainHelperBlob -or $executionDiagnosticHelperBlob -cne $currentDiagnosticHelperBlob) { throw 'BASELINE_GATE_FAILED: current executing helper identity does not match the authorized execution anchor.' }
    $commitRangeAudit = Assert-CompleteCommitRangeAudit -RangeAllowlist $anchorProcessAllowlist -GitExecutablePath $gitExecutablePath -WorkingDirectory $expectedCanonicalRoot -AnchorCommit $executionAnchorCommit -HeadCommit $head -SuccessorTemplates $successorPolicyTemplates
    $status = Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git status --short --branch' -GitExecutablePath $gitExecutablePath -Arguments @('status', '--short', '--branch') -WorkingDirectory $expectedCanonicalRoot
    $staged = Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git diff --cached --name-status' -GitExecutablePath $gitExecutablePath -Arguments @('diff', '--cached', '--name-status') -WorkingDirectory $expectedCanonicalRoot
    $unstaged = Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git diff --name-status' -GitExecutablePath $gitExecutablePath -Arguments @('diff', '--name-status') -WorkingDirectory $expectedCanonicalRoot
    [void](Get-AllowlistedGitBaselineStdout -Allowlist $gitBaselineProcessAllowlist -Name 'git diff --check' -GitExecutablePath $gitExecutablePath -Arguments @('diff', '--check') -WorkingDirectory $expectedCanonicalRoot)
    if ($staged.Trim().Length -ne 0 -or $unstaged.Trim().Length -ne 0) { throw 'BASELINE_GATE_FAILED: tracked drift present.' }
    # <<< ET-109 BASELINE GATE SEQUENCE END
    [pscustomobject]@{ gitExecutablePath = $gitExecutablePath; gitExecutablePathType = $gitExecutablePath.GetType().FullName; gitDerivedRoot = $stageGitDerivedRoot; branch = $branch; head = $head; parent = $parent; subject = $subject; governanceAnchorCommit = $governanceAnchorCommit; executionAnchorCommit = $executionAnchorCommit; executionAnchorDerivedByAncestry = $derivedAnchorByAncestry; executionAnchorDerivedByCertificate = $derivedAnchorByCertificate; executionAnchorParent = $executionAnchorParents[0]; executionCertificateBlob = $executionCertificateBlob; executionAuthorityCertificate = $authorityCertificate; executionMainHelperBlob = $executionMainHelperBlob; executionDiagnosticHelperBlob = $executionDiagnosticHelperBlob; currentMainHelperBlob = $currentMainHelperBlob; currentDiagnosticHelperBlob = $currentDiagnosticHelperBlob; commitRangeAudit = $commitRangeAudit; status = $status; staged = $staged; unstaged = $unstaged; diffCheckExitCode = 0 }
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
